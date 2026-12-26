from __future__ import annotations

import ast
import csv
import io
import json
import logging
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import tomli

from ...invention.converter import BFUNC_FILE_NAME, TEMPLATE_XML_FILE_NAME
from ...invention.converter.convert_bfuncs import convert_bfuncs
from ...invention.converter.convert_structure import convert_structure
from ...invention.inventor import (
    BFUNC_IMPLEMENTATION_FILE_NAME,
    INTENT_AND_SEMANTICS_FILE_NAME,
    STRUCTURE_AND_SIGNATURES_FILE_NAME,
)
from ...invention.inventor.responses import Template
from .llm_usage import timing_summary
from .templates import SymbolInstantiations


LOGGER = logging.getLogger(__name__)
CONTEXT_SCHEMA_FILE_NAME = "context_schema.toml"


@dataclass(frozen=True)
class PromptData:
    header: list[str]
    rows: list[list[str]]

    def render_csv(self, row_limit: int) -> str:
        if row_limit <= 0:
            raise ValueError("row_limit must be positive")
        selected_rows = self.select_rows(row_limit)
        output = io.StringIO()
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(self.header)
        writer.writerows(selected_rows)
        return output.getvalue().rstrip("\n")

    def select_rows(self, row_limit: int) -> list[list[str]]:
        if row_limit >= len(self.rows):
            return self.rows
        return self.rows[:row_limit]


def load_prompt_data(data_file: Path) -> PromptData:
    with open(data_file, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header is None:
            raise ValueError(f"Data file is empty: {data_file}")
        rows = [row for row in reader if row]
    if not rows:
        raise ValueError(f"Data file contains no records: {data_file}")
    return PromptData(header=header, rows=rows)


def load_context_definitions(input_dir: Path) -> dict[str, Any]:
    path = input_dir / CONTEXT_SCHEMA_FILE_NAME
    with open(path, "rb") as f:
        return tomli.load(f)["context_definitions"]


def load_few_shots(input_dir: Path) -> list[dict[str, Any]]:
    few_shots_dir = input_dir / "few-shots"
    if not few_shots_dir.exists():
        LOGGER.warning("Few-shot directory does not exist: %s", few_shots_dir)
        return []

    few_shots: list[dict[str, Any]] = []
    for shot_dir in sorted(few_shots_dir.iterdir()):
        if not shot_dir.is_dir():
            continue
        intent_file = shot_dir / INTENT_AND_SEMANTICS_FILE_NAME
        structure_file = shot_dir / STRUCTURE_AND_SIGNATURES_FILE_NAME
        bfunc_file = shot_dir / BFUNC_IMPLEMENTATION_FILE_NAME
        if not intent_file.exists() or not structure_file.exists() or not bfunc_file.exists():
            LOGGER.warning("Skipping incomplete few-shot directory: %s", shot_dir)
            continue
        few_shots.append(
            {
                "intent_and_semantics": json.loads(intent_file.read_text(encoding="utf-8")),
                "structure_and_signatures": json.loads(structure_file.read_text(encoding="utf-8")),
                "bfunc_implementations": json.loads(bfunc_file.read_text(encoding="utf-8")),
            }
        )
    return few_shots


@dataclass
class GenerationResult:
    symbolic_template: Template
    concrete_template: Template
    instantiations: SymbolInstantiations
    data_rows_provided: int
    llm_attempts: int
    generation_seconds: float
    token_usage: dict[str, Any]
    request_history: list[dict[str, Any]]


def repo_relative_path(path: Path) -> str:
    root = Path.cwd().resolve()
    resolved = path.resolve()
    try:
        return str(resolved.relative_to(root))
    except ValueError as exc:
        raise ValueError(f"Path must be within the repository: {path}") from exc


def prepare_output(output_dir: Path) -> Path:
    generated = output_dir / "generated"
    if generated.exists() and any(generated.iterdir()):
        raise FileExistsError(f"Generated output directory must be empty: {generated}")
    for name in ("raw", "xml", "py"):
        (generated / name).mkdir(parents=True, exist_ok=True)
    return generated


def save_constraint(
    input_dir: Path,
    output_dir: Path,
    constraint_id: int,
    result: GenerationResult,
    model_settings: dict[str, str],
) -> dict[str, Any]:
    generation = {
        "model_settings": model_settings,
        "data_rows_provided": result.data_rows_provided,
        "llm_attempts": result.llm_attempts,
        "generation_seconds": result.generation_seconds,
        **timing_summary(result.request_history, result.generation_seconds),
        "token_usage": result.token_usage,
        "requests": result.request_history,
    }
    payload = {
        "constraint_id": constraint_id,
        "generation": generation,
        "symbolic_constraint": result.symbolic_template.model_dump(),
        "instantiations": result.instantiations.model_dump(),
        "constraint": result.concrete_template.model_dump(),
    }
    raw_path = output_dir / "raw" / f"constraint_{constraint_id}.json"
    raw_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    record = {
        "constraint_id": constraint_id,
        "status": "generated",
        "raw_file": str(raw_path.relative_to(output_dir)),
        **generation,
    }
    try:
        convert_template(result.concrete_template, input_dir, output_dir, constraint_id)
        record["status"] = "converted"
        record["files"] = {
            "xml": f"constraint_{constraint_id}.xml",
            "py": f"bfuncs_{constraint_id}.py",
        }
    except Exception as exc:
        record["conversion_error"] = str(exc)
        LOGGER.exception("Conversion failed for LLM constraint %s", constraint_id)
    return record


def write_report(output_dir: Path, report: dict[str, Any]) -> None:
    report_path = output_dir / "analysis_report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def convert_template(template: Template, input_dir: Path, output_dir: Path, constraint_id: int) -> None:
    staging_dir = output_dir / ".staging" / f"constraint_{constraint_id}"
    staging_root = staging_dir.parent
    staging_dir.mkdir(parents=True, exist_ok=False)
    try:
        convert_structure(template.semantics, template.structure, staging_dir)
        convert_bfuncs(
            [bfunc.model_dump() for bfunc in template.bfuncs],
            input_dir / CONTEXT_SCHEMA_FILE_NAME,
            staging_dir,
        )
        shutil.move(staging_dir / TEMPLATE_XML_FILE_NAME, output_dir / "xml" / f"constraint_{constraint_id}.xml")
        bfunc_output_path = output_dir / "py" / f"bfuncs_{constraint_id}.py"
        shutil.move(staging_dir / BFUNC_FILE_NAME, bfunc_output_path)
        ensure_python_runtime_helpers(bfunc_output_path)
    finally:
        shutil.rmtree(staging_dir, ignore_errors=True)
        try:
            staging_root.rmdir()
        except OSError:
            pass


def ensure_python_runtime_helpers(bfuncs_path: Path) -> None:
    content = bfuncs_path.read_text(encoding="utf-8")
    if "implies(" not in content and "def implies" not in content:
        return

    class ImpliesTransformer(ast.NodeTransformer):
        def visit_Module(self, node: ast.Module) -> ast.Module:
            node.body = [
                item
                for item in node.body
                if not (isinstance(item, ast.FunctionDef) and item.name == "implies")
            ]
            return self.generic_visit(node)

        def visit_Call(self, node: ast.Call) -> ast.AST:
            node = self.generic_visit(node)
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "implies"
                and len(node.args) == 2
                and not node.keywords
            ):
                return ast.BoolOp(
                    op=ast.Or(),
                    values=[
                        ast.UnaryOp(op=ast.Not(), operand=node.args[0]),
                        node.args[1],
                    ],
                )
            return node

    tree = ast.parse(content)
    tree = ImpliesTransformer().visit(tree)
    ast.fix_missing_locations(tree)
    bfuncs_path.write_text(ast.unparse(tree) + "\n", encoding="utf-8")

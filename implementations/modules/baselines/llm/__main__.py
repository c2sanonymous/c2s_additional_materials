from __future__ import annotations

import argparse
import logging
from pathlib import Path

from ...utils import INPUT_DIR
from .generator import generate_constraints


def project_root() -> Path:
    module_dir = Path(__file__).resolve().parent
    return next(parent for parent in [module_dir, *module_dir.parents] if (parent / "modules").is_dir())


def resolve_path(path: Path, root: Path) -> Path:
    return path if path.is_absolute() else root / path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Synthesize and instantiate constraints with LLM-Direct.")
    parser.add_argument("--scenario", required=True, help="Scenario name, e.g. taxi.")
    parser.add_argument("--context-sequence", required=True, type=Path, help="CSV file containing the context sequence, e.g. inputs/taxi/5000.csv.")
    parser.add_argument("--num-attempts", required=True, type=int, help="Number of constraint synthesis attempts.")
    parser.add_argument("--output-dir", required=True, type=Path, help="Output directory, e.g. constraints/taxi_LLMDirect_deepseek_v4_1_flash_1.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    root = project_root()
    input_dir = INPUT_DIR / args.scenario
    if not input_dir.is_dir():
        raise FileNotFoundError(f"Scenario input directory does not exist: {input_dir}")
    context_sequence = resolve_path(args.context_sequence, root)
    if not context_sequence.is_file():
        raise FileNotFoundError(f"Context sequence file does not exist: {context_sequence}")
    if args.num_attempts <= 0:
        raise ValueError("--num-attempts must be positive")
    report = generate_constraints(
        input_dir=input_dir,
        context_sequence=context_sequence,
        num_attempts=args.num_attempts,
        output_dir=resolve_path(args.output_dir, root),
    )
    logging.info(
        "LLM-Direct finished (attempts=%s, converted=%s).",
        report["requested_runs"], report["successful_constraints"],
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

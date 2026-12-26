from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
QUALITY = ROOT / "results" / "RQ1" / "effectiveness_quality"
RATINGS = QUALITY / "rating_results"
CONSTRAINT_MAPPING = ROOT / "design_and_setup/RQ1/effectiveness_quality/deduplicated_constraints/mapping.json"
RUNS = (1, 2, 3)
ATTEMPTS_PER_RUN = 50
METHODS = (
    ("AR+", "taxi_AR+_{run}"),
    ("C2S (DS-3.2)", "taxi_C2S_deepseek_v3_2_{run}"),
    ("C2S (DS-4.1)", "taxi_C2S_deepseek_v4_1_flash_{run}"),
    ("C2S (GPT)", "taxi_C2S_gpt_5_6_terra_{run}"),
    ("C2S (Claude)", "taxi_C2S_claude_sonnet_5_{run}"),
    ("LLM-Direct (DS-4.1)", "taxi_LLMDirect_deepseek_v4_1_flash_{run}"),
    ("LLM-Direct (GPT)", "taxi_LLMDirect_gpt_5_6_terra_{run}"),
    ("LLM-Direct (Claude)", "taxi_LLMDirect_claude_sonnet_5_{run}"),
)


def read_report(path: Path) -> dict:
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def constraint_ids(directory: Path) -> set[int]:
    xml_dir = directory / "xml"
    py_dir = directory / "py"
    if not xml_dir.is_dir() or not py_dir.is_dir():
        raise FileNotFoundError(f"Missing XML or Python constraint directory in {directory}")
    xml_ids = {int(p.stem.removeprefix("constraint_")) for p in xml_dir.glob("constraint_*.xml")}
    py_ids = {int(p.stem.removeprefix("bfuncs_")) for p in py_dir.glob("bfuncs_*.py")}
    if xml_ids != py_ids:
        raise ValueError(f"Constraint XML and predicate implementations disagree in {directory}")
    return xml_ids


def read_ratings(path: Path, allowed: str) -> dict[str, str]:
    ratings = {}
    allowed_grades = set(allowed)
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = line.strip().split("|", 3)
        if len(cells) < 2 or not cells[1].strip().startswith("constraint_"):
            continue
        if len(cells) != 4:
            raise ValueError(f"Malformed rating in {path}: {line}")
        uid, grade = (cell.strip() for cell in cells[1:3])
        if not re.fullmatch(r"constraint_u[1-9]\d*", uid) or grade not in allowed_grades:
            raise ValueError(f"Invalid constraint ID or rating in {path}: {line}")
        if uid in ratings:
            raise ValueError(f"Duplicate rating for {uid} in {path}")
        ratings[uid] = grade
    return ratings


def final_ratings() -> dict[str, str]:
    ratings = {}
    for group in range(1, 5):
        group_ratings = read_ratings(RATINGS / f"group{group}" / "rating_form_final.md", "ABCX")
        overlap = ratings.keys() & group_ratings.keys()
        if overlap:
            raise ValueError(f"Constraints rated by multiple groups: {sorted(overlap)}")
        ratings.update(group_ratings)

    decisions = read_ratings(RATINGS / "rating_form_X.md", "ABC")
    pending = {uid for uid, grade in ratings.items() if grade == "X"}
    if decisions.keys() != pending:
        raise ValueError(f"Author decisions differ from group X ratings: {sorted(pending ^ decisions.keys())}")
    ratings.update(decisions)
    return ratings


def quality_counts() -> dict[str, Counter[str]]:
    ratings = final_ratings()
    mapping = json.loads(CONSTRAINT_MAPPING.read_text(encoding="utf-8"))
    if mapping.keys() != ratings.keys():
        raise ValueError(f"Mismatch between mapping and ratings: {sorted(mapping.keys() ^ ratings.keys())}")

    # Map each final rating back to all original constraints that share its deduplicated ID.
    by_source = {}
    for uid, sources in mapping.items():
        if not isinstance(sources, list) or not sources:
            raise ValueError(f"No original constraints mapped to {uid}")
        for source in sources:
            if source in by_source:
                raise ValueError(f"Original constraint mapped more than once: {source}")
            by_source[source] = ratings[uid]

    counts = {}
    for label, pattern in METHODS:
        totals = Counter()
        for run in RUNS:
            directory = pattern.format(run=run)
            for index in constraint_ids(ROOT / "constraints" / directory):
                source = f"{directory}/constraint_{index}"
                if source not in by_source:
                    raise ValueError(f"Missing rating for extracted constraint: {source}")
                totals[by_source.pop(source)] += 1
        counts[label] = totals
    if by_source:
        raise ValueError(f"Mapped sources absent from extracted constraints: {sorted(by_source)}")
    return counts


def template_times(directory: Path) -> dict[str, float]:
    return {
        template.name: read_report(template / "statistics.json")["total_time"]
        for template in sorted(directory.glob("template_*"))
        if template.is_dir()
    }


def synthesis_seconds(directory: Path) -> float:
    if directory.name.startswith("taxi_AR+_"):
        report = read_report(directory / "analysis_report.json")
        return report["all_runs_time_stats"]["total_time_from_logs"]

    if directory.name.startswith("taxi_LLMDirect_"):
        report = read_report(directory / "generated" / "analysis_report.json")
        attempts = report["constraints"]
        if len(attempts) != report["requested_runs"]:
            raise ValueError(f"Missing generation attempts in {directory}")
        return sum(attempt["generation_seconds"] for attempt in attempts)

    # The C2S extraction report records instantiation time and identifies the
    # matching batch of templates in both invention stages.
    metadata = read_report(directory / "mapping.json")["metadata"]
    batch = Path(metadata["source_dir"]).relative_to("outputs/instantiation")
    if len(batch.parts) != 2 or ".." in batch.parts:
        raise ValueError(f"Invalid production batch in {directory}: {batch}")
    invention = ROOT / "outputs" / "invention"
    inventor = template_times(invention / "inventor" / batch)
    converter = template_times(invention / "converter" / batch)
    if (len(converter) != metadata["total_templates"] or not converter.keys() <= inventor.keys()
            or not inventor or len(inventor) > ATTEMPTS_PER_RUN):
        raise ValueError(f"Inconsistent template statistics for {batch}")
    return sum(inventor.values()) + sum(converter.values()) + metadata["total_time_seconds"]


def efficiency_table() -> list[dict]:
    counts = quality_counts()
    rows = []
    for label, pattern in METHODS:
        seconds = sum(synthesis_seconds(ROOT / "constraints" / pattern.format(run=run)) for run in RUNS)
        hours = seconds / 3600
        aligned = sum(counts[label].values())
        level_a = counts[label]["A"]
        # Divide pooled hours by pooled counts, including runs with no A ratings.
        rows.append({
            "approach": label,
            "total_synthesis_time_hours": round(hours / len(RUNS), 2),
            "time_per_context_aligned_constraint_hours": round(hours / aligned, 2) if aligned else None,
            "time_per_level_a_constraint_hours": round(hours / level_a, 2) if level_a else None,
        })
    return rows


def main() -> None:
    rows = efficiency_table()
    output = ROOT / "results" / "RQ1" / "efficiency" / "efficiency.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        staged = Path(temp) / output.name
        staged.write_text(json.dumps(rows, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        staged.replace(output)
    print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()

import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
MODELS = ("deepseek_v3_2", "deepseek_v4_1_flash")
RUNS = (1, 2, 3)
VARIANTS = {
    "C2S_0000": "Base",
    "C2S_1000": "SC-only",
    "C2S_0100": "UV-only",
    "C2S_0010": "PD-only",
    "C2S_0001": "PE-only",
    "C2S_1111": "Full",
}


def read_check(directory: Path, check: str, run: int) -> dict:
    path = directory / "constraint_check" / check / f"run_{run}.json"
    report = json.loads(path.read_text(encoding="utf-8"))
    if report.keys() != VARIANTS.keys():
        raise ValueError(f"Unexpected variant coverage in {path}")
    return report


def constraint_counts(distinct: dict, unit: dict, sensitivity: dict) -> dict[str, int]:
    representatives = set(distinct["distinct_constraint_ids"])
    unit_valid = set(unit["unit_valid_constraint_ids"])
    groups = sensitivity["constraint_ids"]
    free = set(groups["free_of_insensitive_predicates"])
    if groups["undetermined"]:
        raise ValueError(f"Unresolved predicate checks for constraint IDs {groups['undetermined']}")

    # Each distinct ID represents one group. Add the other members back only
    # to verify that the three reports cover the same original constraints.
    distinct_ids = list(distinct["distinct_constraint_ids"])
    for group in distinct["duplicate_constraint_groups"]:
        if not group or group[0] not in representatives:
            raise ValueError(f"Missing distinct representative for duplicate group {group}")
        distinct_ids.extend(group[1:])
    unit_ids = unit["unit_valid_constraint_ids"] + unit["unit_invalid_constraint_ids"]
    sensitivity_ids = groups["free_of_insensitive_predicates"] + groups["contains_insensitive_predicates"]
    total = distinct["total_constraints"]
    if (total != unit["total_constraints"] or total != sensitivity["total_constraints"]
            or any(len(ids) != total for ids in (distinct_ids, unit_ids, sensitivity_ids))
            or len(set(distinct_ids)) != total or not set(distinct_ids) == set(unit_ids) == set(sensitivity_ids)):
        raise ValueError("The three checks cover different constraints or contain repeated IDs")
    if (len(representatives) != distinct["distinct_constraints"] or len(unit_valid) != unit["unit_valid_constraints"]
            or len(free) != sensitivity["constraints_free_of_insensitive_predicates"]):
        raise ValueError("A reported count differs from the number of passing constraint IDs")

    return {
        "total_constraints": total,
        "distinct_constraints": len(representatives),
        "unit_valid_constraints": len(unit_valid),
        "constraints_free_of_insensitive_predicates": len(free),
        "qualified_constraints": len(representatives & unit_valid & free),
    }


def quantity_table(directory: Path) -> list[dict]:
    totals = {config: Counter() for config in VARIANTS}
    for run in RUNS:
        distinct = read_check(directory, "distinct", run)
        unit = read_check(directory, "unit_valid", run)
        sensitivity = read_check(directory, "free_of_insensitive_predicate", run)
        for config in VARIANTS:
            try:
                totals[config].update(constraint_counts(distinct[config], unit[config], sensitivity[config]))
            except ValueError as error:
                raise ValueError(f"{directory.name}, run {run}, {config}: {error}") from error

    rows = []
    for config, variant in VARIANTS.items():
        averages = {key: round(count / len(RUNS), 1) for key, count in totals[config].items()}
        rows.append({"variant": variant, **averages})
    return rows


def main() -> None:
    for model in MODELS:
        directory = ROOT / "results/RQ2/quantity" / model
        rows = quantity_table(directory)
        output = directory / "quantity.json"
        with TemporaryDirectory(dir=directory) as tmp:
            draft = Path(tmp) / output.name
            draft.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
            draft.replace(output)
        print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()

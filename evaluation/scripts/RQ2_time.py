import json
from math import isfinite
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
MODELS = ("deepseek_v3_2", "deepseek_v4_1_flash")
RUNS = (1, 2, 3)
# Configuration, table label, and selection checks charged to this variant.
VARIANTS = (
    ("0000", "Base", ()),
    ("1000", "SC-only", ("sc_check",)),
    ("0100", "UV-only", ("uv_check",)),
    ("0010", "PD-only", ()),
    ("0001", "PE-only", ()),
    ("1111", "Full", ("sc_check", "uv_check")),
)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def duration(record: dict, field: str, path: Path) -> float:
    value = record[field]
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError(f"Invalid {field} in {path}: {value}")
    return value


def synthesis_seconds(group: str, config: str) -> float:
    mapping = ROOT / "constraints" / group / f"C2S_{config}" / "mapping.json"
    metadata = read_json(mapping)["metadata"]
    batch = Path(metadata["source_dir"]).relative_to("outputs/instantiation")
    count = metadata["total_templates"]
    if (batch.parent != Path(group) or metadata["config"] != config
            or count <= 0 or not batch.name.endswith(f"_{config}_{count}")):
        raise ValueError(f"Inconsistent template batch in {mapping}: {batch}")

    seconds = duration(metadata, "total_time_seconds", mapping)
    # Each variant's batch includes the generation times of its inherited templates.
    for stage in ("inventor", "converter"):
        directory = ROOT / "outputs/invention" / stage / batch
        for template_id in range(1, count + 1):
            path = directory / f"template_{template_id}" / "statistics.json"
            seconds += duration(read_json(path), "total_time", path)
    return seconds


def time_table(model: str) -> list[dict]:
    selection = ROOT / "design_and_setup/RQ2" / model / "template_selection"
    totals = {variant: 0.0 for _, variant, _ in VARIANTS}
    for run in RUNS:
        check_seconds = {}
        for check in ("sc_check", "uv_check"):
            path = selection / check / f"run_{run}.json"
            check_seconds[check] = duration(read_json(path), "check_seconds", path)
        group = f"taxi_ablation_{model}_{run}"
        for config, variant, checks in VARIANTS:
            totals[variant] += synthesis_seconds(group, config) + sum(check_seconds[c] for c in checks)

    hours = {variant: round(seconds / len(RUNS) / 3600, 2) for variant, seconds in totals.items()}
    rows = []
    for variant, value in hours.items():
        change = None if variant == "Base" else round((value / hours["Base"] - 1) * 100, 1)
        rows.append({"variant": variant, "synthesis_time_hours": value, "synthesis_time_change_percent": change})
    return rows


def main() -> None:
    for model in MODELS:
        rows = time_table(model)
        output = ROOT / "results/RQ2/time" / model / "time.json"
        output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=output.parent) as tmp:
            draft = Path(tmp) / output.name
            draft.write_text(json.dumps(rows, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            draft.replace(output)
        print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()

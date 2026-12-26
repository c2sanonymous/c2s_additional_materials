import json
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[2]
MODELS = ("deepseek_v3_2", "deepseek_v4_1_flash")
CONFIGS = ("0000", "1000", "0100", "0010", "0001", "1111")


def check_constraints(directory: Path) -> dict:
    mapping = json.loads((directory / "mapping.json").read_text(encoding="utf-8"))
    records = sorted(
        (entry for entry in mapping["constraints"] if entry["extracted"]),
        key=lambda entry: entry["constraint_id"],
    )
    ids = [entry["constraint_id"] for entry in records]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Repeated constraint ID in {directory / 'mapping.json'}")

    for kind, prefix in (("xml", "constraint"), ("py", "bfuncs")):
        folder = directory / kind
        expected = {f"{prefix}_{constraint_id}.{kind}" for constraint_id in ids}
        files = {p.name for p in folder.iterdir() if p.is_file() and p.suffix == f".{kind}"}
        if files != expected:
            raise ValueError(f"Constraint files differ from the mapping in {folder}: {sorted(files ^ expected)}")

    groups: dict[tuple[bytes, bytes], list[int]] = {}
    for entry in records:
        constraint_id = entry["constraint_id"]
        xml = directory / "xml" / f"constraint_{constraint_id}.xml"
        py = directory / "py" / f"bfuncs_{constraint_id}.py"
        if entry["files"] != {"xml": xml.name, "py": py.name}:
            raise ValueError(f"Incorrect file mapping for constraint {constraint_id} in {directory}")
        contents = (xml.read_bytes(), py.read_bytes())
        groups.setdefault(contents, []).append(constraint_id)

    return {
        "total_constraints": len(records),
        "distinct_constraints": len(groups),
        "distinct_constraint_ids": [group[0] for group in groups.values()],
        "duplicate_constraint_groups": [group for group in groups.values() if len(group) > 1],
    }


def main() -> None:
    for model in MODELS:
        destination = ROOT / "results/RQ2/quantity" / model / "constraint_check/distinct"
        destination.mkdir(parents=True, exist_ok=True)
        for run in (1, 2, 3):
            source = ROOT / "constraints" / f"taxi_ablation_{model}_{run}"
            report = {}
            for config in CONFIGS:
                variant = f"C2S_{config}"
                report[variant] = check_constraints(source / variant)

            path = destination / f"run_{run}.json"
            with TemporaryDirectory(dir=destination) as tmp:
                draft = Path(tmp) / path.name
                draft.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
                draft.replace(path)
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()

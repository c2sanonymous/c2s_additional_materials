import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path
from statistics import mean, stdev
from tempfile import TemporaryDirectory

from sklearn.metrics import average_precision_score


ROOT = Path(__file__).resolve().parents[2]
CONSTRAINTS = ROOT / "constraints"
SEQUENCES = ROOT / "design_and_setup/RQ3/perturbed_sequences"
CHECKS = ROOT / "outputs/check"
RESULTS = ROOT / "results/RQ3/AUPRC"
BINDING = re.compile(r"\(([^,]+),(\d+)\)")
FIELD = re.compile(r"""var_bindings\s*\[\s*['"]v\d+['"]\s*\]\s*\[\s*['"]([^'"]+)['"]\s*\]""")


def write_report(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as tmp:
        draft = Path(tmp) / path.name
        draft.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        draft.replace(path)


def sequence_scores(group, sequence):
    directory = SEQUENCES / sequence
    with (directory / "perturbed.csv").open(encoding="utf-8", newline="") as stream:
        ids = sorted({int(row["id"]) for row in csv.DictReader(stream)})
    records = json.loads((directory / "perturbed.json").read_text(encoding="utf-8"))
    positives = {int(record["id"]) for record in records}

    flags = {}
    violations = Counter()
    incs = CHECKS / group / sequence.parent / (sequence.name + "_perturb") / "incs.csv"
    with incs.open(encoding="utf-8", newline="") as stream:
        for row in csv.reader(stream):
            if len(row) < 2:
                continue
            name = row[0].strip()
            bindings = {var.strip(): int(value) for var, value in BINDING.findall(row[1])}
            if name and bindings:
                if name not in flags:
                    flags[name] = Counter()
                flags[name].update(bindings.values())
                violations[name] += 1

    def metrics(counts, perturbed_ids, violation_count):
        labels = [context_id in perturbed_ids for context_id in ids]
        scores = [counts.get(context_id, 0) for context_id in ids]
        return {
            "incs": violation_count,
            "AUPRC": float(average_precision_score(labels, scores)),
            "perturbed_record_count": len(perturbed_ids),
            "suspicious_count": len(counts),
        }

    per_constraint = {}
    combined = Counter()
    for name in sorted(flags):
        match = re.fullmatch(r"constraint_(\d+)", name)
        if match is None:
            raise ValueError(f"Unexpected constraint name {name!r} in {incs}")
        py = CONSTRAINTS / group / "py" / f"bfuncs_{match[1]}.py"
        fields = set(FIELD.findall(py.read_text(encoding="utf-8")))
        relevant = {int(record["id"]) for record in records if record["field"] in fields}
        per_constraint[name] = metrics(flags[name], relevant, violations[name])
        combined.update(flags[name])

    total = sum(violations.values())
    return {
        "metadata": {
            "scenario": "taxi",
            "constraint_dir": (Path("constraints") / group).as_posix(),
            "check_dir": (Path("outputs/check") / group).as_posix(),
            "perturbation_data_name": sequence.as_posix(),
            "perturbed_data_incs_count": total,
            "uses_perturbed_data_incs_directly": True,
        },
        "overall_results": {"involved_constraint_count": len(flags), **metrics(combined, positives, total)},
        "per_constraint_results": per_constraint,
    }


def format_sequence(report):
    # The JSON stores six decimal places of precision for each AP score.
    def rounded(row):
        return {**row, "AUPRC": round(row["AUPRC"], 6)}

    return {
        "metadata": report["metadata"],
        "overall_results": rounded(report["overall_results"]),
        "per_constraint_results": {key: rounded(row) for key, row in report["per_constraint_results"].items()},
    }


def summarize(rows):
    summary = {}
    for key in rows[0]:
        values = [float(row[key]) for row in rows]
        summary[key] = {"mean": round(mean(values), 6), "std": round(stdev(values), 6) if len(values) > 1 else 0.0}
    return summary


def proportion_report(group, proportion, reports):
    # CSS uses the unrounded scores from all sequences in the batch.
    overall = {"total_samples": len(reports), **summarize([r["overall_results"] for r in reports])}
    by_sequence = [r["per_constraint_results"] for r in reports]
    per_constraint = {}
    for name in sorted(set().union(*(row.keys() for row in by_sequence))):
        # Summarize a constraint only over sequences with recorded violations.
        observed = [row[name] for row in by_sequence if name in row]
        per_constraint[name] = {
            **summarize(observed), "occurrence/total_samples": f"{len(observed)}/{len(reports)}",
        }
    return {
        "metadata": {
            "scenario": "taxi",
            "constraint_dir": (Path("constraints") / group).as_posix(),
            "check_dir": (Path("outputs/check") / group).as_posix(),
            "perturbation_data_prefix": proportion,
        },
        "overall_average_results": overall,
        "per_constraint_averages": per_constraint,
    }


def constraint_sets(selected):
    if selected:
        directories = [(ROOT / selected).resolve()]
    else:
        directories = sorted(path.parent for path in CONSTRAINTS.glob("taxi_*/**/xml")
                             if "generated" not in path.relative_to(CONSTRAINTS).parts)
    if not directories:
        raise FileNotFoundError(f"No constraint sets in {CONSTRAINTS}")
    for directory in directories:
        group = directory.resolve().relative_to(CONSTRAINTS.resolve())
        if not (directory / "xml").is_dir() or not (directory / "py").is_dir() or not (CHECKS / group).is_dir():
            raise ValueError(f"Expected a constraint set with corresponding checker results: {directory}")
        yield group


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--constraint-dir", type=Path, help="One taxi constraint set under constraints/ (default: all taxi sets).")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--perturb-prob", help="One proportion directory under perturbed_sequences/ (default: all).")
    selection.add_argument("--perturb-file", type=Path, help="One <proportion>/<sequence>/perturbed.csv under perturbed_sequences/.")
    parser.add_argument("--output-dir", type=Path, default=RESULTS, help="Root directory for the generated reports.")
    args = parser.parse_args()
    if args.perturb_file:
        if (args.perturb_file.name != "perturbed.csv" or len(args.perturb_file.parts) != 3
                or ".." in args.perturb_file.parts or args.perturb_file.is_absolute()):
            parser.error("--perturb-file must be <proportion>/<sequence>/perturbed.csv")
        sequence = args.perturb_file.parent
        batches = {sequence.parent.name: [sequence]}
    else:
        if args.perturb_prob and (Path(args.perturb_prob).name != args.perturb_prob or args.perturb_prob in {".", ".."}):
            parser.error("--perturb-prob must be a proportion directory name")
        rates = [SEQUENCES / args.perturb_prob] if args.perturb_prob else sorted(SEQUENCES.glob("5000_pp_*"))
        batches = {p.name: sorted(child.relative_to(SEQUENCES) for child in p.iterdir() if child.is_dir()) for p in rates}
        if not batches or not all(batches.values()):
            parser.error("No perturbed sequences found for the requested proportions")

    for group in constraint_sets(args.constraint_dir):
        target = args.output_dir / group
        for rate, sequences in batches.items():
            reports = [sequence_scores(group, sequence) for sequence in sequences]
            batch_reports = {sequence: format_sequence(report) for sequence, report in zip(sequences, reports, strict=True)}
            if not args.perturb_file:
                batch_reports[Path(rate) / "average"] = proportion_report(group, rate, reports)
            for relative, data in batch_reports.items():
                write_report(target / relative / "results.json", data)
            print(f"{group}/{rate}: {len(sequences)} sequence(s)")


if __name__ == "__main__":
    main()

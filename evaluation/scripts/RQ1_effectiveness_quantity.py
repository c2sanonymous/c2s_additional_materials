from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple


ROOT = Path(__file__).resolve().parents[1]
CONSTRAINTS = ROOT / "constraints"
OUTPUT_DIR = ROOT / "results" / "RQ1" / "effectiveness_quantity"
RUNS = (1, 2, 3)
ATTEMPTS_PER_RUN = 50  # The RQ1 experimental budget, shown by the dashed line.
METHODS = (
    ("AR+", "taxi_AR+_{run}", "#6c757d"),
    ("C2S\n(DS-3.2)", "taxi_C2S_deepseek_v3_2_{run}", "#2d70ad"),
    ("C2S\n(DS-4.1)", "taxi_C2S_deepseek_v4_1_flash_{run}", "#388cc7"),
    ("C2S\n(GPT)", "taxi_C2S_gpt_5_6_terra_{run}", "#78b6de"),
    ("C2S\n(Claude)", "taxi_C2S_claude_sonnet_5_{run}", "#c2e1f3"),
    ("LLM-Direct\n(DS-4.1)", "taxi_LLMDirect_deepseek_v4_1_flash_{run}", "#e85050"),
    ("LLM-Direct\n(GPT)", "taxi_LLMDirect_gpt_5_6_terra_{run}", "#ff5858"),
    ("LLM-Direct\n(Claude)", "taxi_LLMDirect_claude_sonnet_5_{run}", "#ff9393"),
)


class Quantity(NamedTuple):
    label: str
    color: str
    synthesized: float
    context_aligned: float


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


def run_counts(directory: Path) -> tuple[int, int]:
    aligned = constraint_ids(directory)
    if directory.name.startswith("taxi_LLMDirect_"):
        # LLM-Direct retains all generated constraints and the subset passing the check.
        generated = constraint_ids(directory / "generated")
        report = read_report(directory / "generated" / "analysis_report.json")
        checked = read_report(directory / "check_summary.json")
        records = checked["constraints"]
        checked_ids = {item["constraint_id"] for item in records}
        passed_ids = {item["constraint_id"] for item in records if item["satisfies_all_data"]}
        if (len(generated) != report["successful_constraints"] or len(records) != len(generated)
                or checked_ids != generated or passed_ids != aligned
                or set(checked["constraints_satisfying_all_data"]) != aligned):
            raise ValueError(f"Generation or context-alignment counts disagree in {directory}")
        return len(generated), len(aligned)

    # AR+ and C2S emit context-aligned constraints directly.
    if directory.name.startswith("taxi_AR+_"):
        total = read_report(directory / "analysis_report.json")["successful_constraints"]
    else:
        total = read_report(directory / "mapping.json")["metadata"]["total_extracted_constraints"]
    if total != len(aligned):
        raise ValueError(f"Reported total differs from extracted constraints in {directory}")
    return total, len(aligned)


def average_quantities() -> list[Quantity]:
    rows = []
    for label, directory, color in METHODS:
        counts = [run_counts(CONSTRAINTS / directory.format(run=run)) for run in RUNS]
        total = sum(synthesized for synthesized, _ in counts) / len(counts)
        aligned = sum(aligned for _, aligned in counts) / len(counts)
        rows.append(Quantity(label, color, total, aligned))
    return rows


def plot(rows: list[Quantity]) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import to_rgb
    from matplotlib.lines import Line2D
    from matplotlib.offsetbox import AnnotationBbox, TextArea, VPacker
    from matplotlib.patches import Patch

    plt.rcParams["hatch.linewidth"] = 0.6
    dpi = 300
    pdf_width = 1072.378125 / 72
    fig, ax = plt.subplots(figsize=(4472 / dpi, max(6.8, len(rows) * 0.88 + 0.7)))
    positions = [index * 0.82 for index in range(len(rows))]
    bar_height = 0.52
    maximum = 0.0

    for index, row in enumerate(rows):
        aligned = row.context_aligned
        not_aligned = row.synthesized - aligned
        color = row.color
        red, green, blue = to_rgb(color)
        border_color = tuple(channel * 0.8 for channel in (red, green, blue))
        cross_fill = (0.9 + 0.1 * red, 0.9 + 0.1 * green, 0.9 + 0.1 * blue)
        y = positions[index]

        ax.barh(y, aligned, height=bar_height, color=color, edgecolor=border_color, linewidth=0.4)
        if not_aligned:
            # Draw the outline separately so the hatch keeps its original color.
            ax.barh(y, not_aligned, left=aligned, height=bar_height, color=cross_fill,
                    edgecolor=color, hatch="xx", linewidth=0)
            ax.barh(y, not_aligned, left=aligned, height=bar_height, facecolor="none",
                    edgecolor=border_color, linewidth=0.4)
        if aligned:
            ax.text(aligned / 2, y, f"{aligned:.1f}", ha="center", va="center",
                    fontsize=20, color="black", fontweight="bold")
        if not_aligned:
            ax.text(aligned + not_aligned / 2, y, f"{not_aligned:.1f}",
                    ha="center", va="center", fontsize=20, fontweight="bold", color="black")
        maximum = max(maximum, row.synthesized)

    ax.set_yticks(positions, labels=[])
    ax.tick_params(axis="y", length=0)
    label_style = {"fontsize": 18, "fontweight": "bold"}
    for y, row in zip(positions, rows):
        display_label = row.label.replace("C2S", "C\N{SUPERSCRIPT TWO}S")
        lines = [TextArea(line, textprops=label_style)
                 for line in display_label.splitlines()]
        label = VPacker(children=lines, align="center", pad=0, sep=1)
        ax.add_artist(AnnotationBbox(
            label, (0, y), xycoords=ax.get_yaxis_transform(),
            xybox=(-6, 0), boxcoords="offset points", box_alignment=(1, 0.5),
            frameon=False, pad=0,
        ))
    ax.invert_yaxis()
    ax.set_ylim(positions[-1] + 0.52, -1.0)
    ax.set_xlim(0, max(maximum, ATTEMPTS_PER_RUN) + 3)
    ax.set_xlabel("(#) Constraints", fontsize=22, fontweight="bold")
    ax.tick_params(axis="x", labelsize=18)
    plt.setp(ax.get_xticklabels(), fontweight="bold")
    ax.grid(axis="x", alpha=0.2)
    ax.set_axisbelow(True)
    ax.axvline(ATTEMPTS_PER_RUN, color="#555555", linestyle="--", linewidth=1.8, zorder=3)
    ax.legend(handles=[
        Patch(facecolor="#252525", edgecolor="#252525", label="Context-aligned"),
        Patch(facecolor="white", edgecolor="#252525", hatch="xx", label="Not context-aligned"),
        Line2D([0], [0], color="#555555", linestyle="--", linewidth=1.8,
               label=f"{ATTEMPTS_PER_RUN} attempts"),
    ], loc="upper center", bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2,
       ncol=3, prop={"size": 19, "weight": "bold"},
       frameon=True, facecolor="white", edgecolor="#D0D0D0", framealpha=0.95,
       fancybox=False, borderpad=0.35)
    fig.tight_layout(pad=0.75)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT_DIR) as temporary:
        pdf = Path(temporary) / "quantity.pdf"
        try:
            fig.set_figwidth(pdf_width)
            fig.savefig(pdf, dpi=dpi, metadata={"CreationDate": None})
        finally:
            plt.close(fig)
        output = OUTPUT_DIR / pdf.name
        pdf.replace(output)
        print(output.relative_to(ROOT))


if __name__ == "__main__":
    plot(average_quantities())

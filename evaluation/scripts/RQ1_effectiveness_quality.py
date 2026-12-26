from __future__ import annotations

from collections import Counter
from decimal import Decimal
from math import ceil
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re

ROOT = Path(__file__).resolve().parents[1]
RUNS = (1, 2, 3)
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
QUALITY = ROOT / "results" / "RQ1" / "effectiveness_quality"
RATINGS = QUALITY / "rating_results"
CONSTRAINT_MAPPING = ROOT / "design_and_setup/RQ1/effectiveness_quality/deduplicated_constraints/mapping.json"
LEVELS = (("A", ""), ("B", "//"), ("C", "\\\\"))
LEVEL_TINTS = {"A": 0.0, "B": 0.55, "C": 0.85}
HATCH_COLORS = {"AR+": "#505860", "C2S": "#356b92", "LLM-Direct": "#a64046"}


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
    for label, pattern, _ in METHODS:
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


def level_color(color: str, level: str) -> tuple[float, float, float]:
    from matplotlib.colors import to_rgb

    return tuple(channel + (1 - channel) * LEVEL_TINTS[level] for channel in to_rgb(color))


def plot(counts: dict[str, Counter[str]]) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import to_rgb
    from matplotlib.font_manager import FontProperties
    from matplotlib.patches import Patch, Rectangle
    from matplotlib.textpath import TextPath

    dpi = 300
    with plt.rc_context({
        "font.family": "sans-serif", "hatch.linewidth": 0.8,
        "text.color": "black", "axes.labelcolor": "black",
        "xtick.color": "black", "ytick.color": "black",
    }):
        fig, ax = plt.subplots(figsize=(4472 / dpi, max(6.8, len(METHODS) + 0.9)))
        positions = [index * 1.15 for index in range(len(METHODS))]
        label_rows = []
        for (label, _, color), y in zip(METHODS, positions):
            ratings = counts[label]
            total = sum(ratings.values())
            hatch_color = HATCH_COLORS[label.splitlines()[0]]
            border_color = tuple(channel * 0.8 for channel in to_rgb(color))
            left = 0
            row_labels = []
            for level, hatch in LEVELS:
                value = ratings[level]
                if not value:
                    continue
                fill = level_color(color, level)
                ax.barh(y, value, left=left, height=0.58, facecolor=fill,
                        edgecolor=hatch_color, hatch=hatch, linewidth=0)
                ax.barh(y, value, left=left, height=0.58, facecolor="none",
                        edgecolor=border_color, linewidth=0.4)
                percentage = Decimal(100 * value) / total
                row_labels.append((left + value / 2, value, f"{value} ({percentage:.1f}%)", fill, hatch))
                left += value
            label_rows.append((y, color, hatch_color, row_labels))

        labels = [label.replace("C2S", "C\N{SUPERSCRIPT TWO}S") for label, _, _ in METHODS]
        ax.set_yticks(positions, labels, fontsize=18, fontweight="bold")
        for tick in ax.get_yticklabels():
            tick.set_multialignment("center")
        ax.tick_params(axis="y", length=0, pad=6)
        ax.invert_yaxis()
        ax.set_ylim(positions[-1] + 0.94, -1.12)
        scale = len(RUNS)
        tick_step = 5 * scale
        maximum_count = max(sum(row.values()) for row in counts.values())
        axis_end = max(45 * scale, ceil(maximum_count / tick_step) * tick_step)
        ax.set_xlim(0, axis_end)
        ax.set_xticks(range(0, axis_end + 1, tick_step))
        ax.set_xlabel("(#) Constraints", fontsize=22, fontweight="bold")
        ax.tick_params(axis="x", labelsize=18)
        plt.setp(ax.get_xticklabels(), fontweight="bold")
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)
        ax.legend(
            handles=[Patch(facecolor=level_color("#252525", level), edgecolor="#252525",
                           hatch=hatch, label=f"Level {level}") for level, hatch in LEVELS],
            loc="upper center", bbox_to_anchor=(0.5, 1.0), ncol=len(LEVELS),
            prop={"size": 19, "weight": "bold"}, handleheight=1.2,
            frameon=True, facecolor="white", edgecolor="#D0D0D0", framealpha=0.95,
            fancybox=False, borderpad=0.35, borderaxespad=0.2,
        )
        fig.tight_layout(pad=0.75)
        # Fit labels at one fixed font size. Only labels that do not fit inside
        # their segments are placed below, with spacing based on rendered width.
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        label_font = FontProperties(size=20, weight="bold")
        pixels_per_unit = ax.bbox.width / (ax.get_xlim()[1] - ax.get_xlim()[0])
        pixels_per_row_unit = ax.bbox.height / abs(ax.get_ylim()[1] - ax.get_ylim()[0])
        swatch_pixels = renderer.points_to_pixels(11)
        swatch_width = swatch_pixels / pixels_per_unit
        swatch_height = swatch_pixels / pixels_per_row_unit
        # Center the swatch on the visible digits.
        swatch_lift = renderer.points_to_pixels(1.5) / pixels_per_row_unit
        text_offset = swatch_width + renderer.points_to_pixels(3) / pixels_per_unit
        for y, color, hatch_color, row_labels in label_rows:
            placed = []
            right = 0.0
            for center, value, label, fill, hatch in row_labels:
                width = renderer.get_text_width_height_descent(label, label_font, False)[0]
                if value * pixels_per_unit >= width + 10:
                    # Center the visible glyphs, including the percentage and parentheses.
                    ink = TextPath((0, 0), label, prop=label_font).get_extents()
                    ax.annotate(
                        label, (center, y), xytext=(-ink.x0 - ink.width / 2, -ink.y0 - ink.height / 2),
                        textcoords="offset points", ha="left", va="baseline",
                        fontproperties=label_font, color="black",
                    )
                    continue
                half_width = (text_offset + width / pixels_per_unit) / 2
                label_x = max(center, right + 0.65 * scale + half_width)
                placed.append([center, label, fill, hatch, label_x, half_width])
                right = label_x + half_width
            # Keep all labels inside the plotting area without changing their size.
            right_limit = ax.get_xlim()[1] - 0.45 * scale
            for item in reversed(placed):
                half_width = item[-1]
                item[-2] = min(item[-2], right_limit - half_width)
                right_limit = item[-2] - half_width - 0.65 * scale
            for center, label, fill, hatch, label_x, half_width in placed:
                left = label_x - half_width
                label_y = y + 0.61
                ax.add_patch(Rectangle(
                    (left, label_y - swatch_lift - swatch_height / 2), swatch_width, swatch_height,
                    facecolor=fill, edgecolor=hatch_color if hatch else color,
                    hatch=hatch * 2, linewidth=0.7,
                ))
                ax.text(
                    left + text_offset, label_y, label, ha="left", va="center",
                    fontproperties=label_font, color="black",
                )
                swatch_x = left + swatch_width / 2
                # Route long diagonal leaders above neighboring labels.
                leader_y = label_y - renderer.points_to_pixels(13) / pixels_per_row_unit
                ax.plot(
                    [center, swatch_x, swatch_x],
                    [y + 0.29, leader_y, label_y - swatch_lift - swatch_height / 2],
                    color=tuple(channel * 0.65 for channel in to_rgb(color)),
                    linewidth=1.4,
                )

        with TemporaryDirectory(dir=QUALITY) as temp:
            pdf = Path(temp) / "quality.pdf"
            try:
                fig.set_figwidth(1072.378125 / 72)
                fig.savefig(pdf, dpi=dpi, metadata={"CreationDate": None})
            finally:
                plt.close(fig)
            output = QUALITY / pdf.name
            pdf.replace(output)
            print(output.relative_to(ROOT))


if __name__ == "__main__":
    plot(quality_counts())

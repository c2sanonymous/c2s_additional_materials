import json
from decimal import Decimal
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

import matplotlib

matplotlib.use("Agg")
import matplotlib.lines as mlines
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.legend_handler import HandlerTuple
from matplotlib.offsetbox import AnnotationBbox, DrawingArea, TextArea, VPacker
from matplotlib.path import Path as MarkerPath


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results/RQ3"
RATES = (("5000_pp_0.01", "1%"), ("5000_pp_0.05", "5%"), ("5000_pp_0.1", "10%"))
RUNS = (1, 2, 3)
METHODS = {
    "AR+": "taxi_AR+_{run}",
    "C2S (DS-3.2)": "taxi_C2S_deepseek_v3_2_{run}",
    "C2S (DS-4.1)": "taxi_C2S_deepseek_v4_1_flash_{run}",
    "C2S (GPT)": "taxi_C2S_gpt_5_6_terra_{run}",
    "C2S (Claude)": "taxi_C2S_claude_sonnet_5_{run}",
    "LLM-Direct (DS-4.1)": "taxi_LLMDirect_deepseek_v4_1_flash_{run}",
    "LLM-Direct (GPT)": "taxi_LLMDirect_gpt_5_6_terra_{run}",
    "LLM-Direct (Claude)": "taxi_LLMDirect_claude_sonnet_5_{run}",
}
VARIANTS = {
    "Base": "C2S_0000", "SC-only": "C2S_1000", "UV-only": "C2S_0100",
    "PD-only": "C2S_0010", "PE-only": "C2S_0001", "Full": "C2S_1111",
}
MODELS = ("deepseek_v3_2", "deepseek_v4_1_flash")
RANGE_COLOR = "#6B6B6B"


def read_scores(set_pattern):
    scores = {}
    for directory, proportion in RATES:
        runs = []
        for run in RUNS:
            group = set_pattern.format(run=run)
            path = RESULTS / "AUPRC" / group / directory / "average/results.json"
            report = json.loads(path.read_text(encoding="utf-8"))
            meta = report["metadata"]
            overall = report["overall_average_results"]
            value = overall["AUPRC"]["mean"]
            if (meta["constraint_dir"] != f"constraints/{group}"
                    or meta["perturbation_data_prefix"] != directory
                    or overall["total_samples"] != 5 or not 0 <= value <= 1):
                raise ValueError(f"Unexpected constraint set, proportion, sequence count, or CSS in {path}")
            runs.append(value)
        scores[proportion] = runs
    return scores


def range_width_table(scores):
    table = {}
    for method, proportions in scores.items():
        row = {}
        for proportion, runs in proportions.items():
            # The paper computes each width from the two endpoints shown to three decimals.
            low = Decimal(f"{min(runs):.3f}")
            high = Decimal(f"{max(runs):.3f}")
            row[proportion] = float(high - low)
        table[method] = row
    return table


def ablation_table():
    table = {}
    for model in MODELS:
        rows = {}
        for variant, config in VARIANTS.items():
            runs = read_scores(f"taxi_ablation_{model}_{{run}}/{config}")
            row = {}
            for proportion, values in runs.items():
                score = Decimal(f"{mean(values):.3f}")
                cell = {"average_css": float(score)}
                if variant != "Base":
                    base = Decimal(str(rows["Base"][proportion]["average_css"]))
                    change = (score / base - 1) * 100 if base else None
                    cell["change_from_base_percent"] = float(round(change, 1)) if change is not None else None
                row[proportion] = cell
            rows[variant] = row
        table[model] = rows
    return table


def bar_styles():
    # Palette and hatch patterns used in the paper's constraint sensitivity figure.
    styles = {"AR+": ({"facecolor": "#6c757d", "edgecolor": "#505860", "linewidth": 1.0},)}
    for family, ds32, ds41, claude, ink in (
        ("C2S", "#2d70ad", "#388cc7", "#c2e1f3", "#356b92"),
        ("LLM-Direct", None, "#e85050", "#ff9393", "#a64046"),
    ):
        for model, color, tint, hatch in (
            ("DS-3.2", ds32, 0, ""), ("DS-4.1", ds41, .55, "////"),
            ("GPT", claude, .55, "--"), ("Claude", claude, .85, "\\" * 4),
        ):
            if color is not None:
                fill = tuple(channel + (1 - channel) * tint for channel in to_rgb(color))
                styles[f"{family} ({model})"] = (
                    {"facecolor": fill, "edgecolor": ink, "hatch": hatch, "linewidth": 0},
                    {"facecolor": "none", "edgecolor": ink, "linewidth": .80},
                )
    return styles


def add_legend(ax, styles):
    rows = sorted(METHODS, key=lambda name: not name.startswith("C2S"))
    columns = len(rows) // 2
    order = [label for i in range(columns) for label in rows[i::columns]]
    handles = [tuple(mpatches.Patch(**layer) for layer in styles[label]) for label in order]
    labels = [label.replace("C2S", "C\N{SUPERSCRIPT TWO}S") for label in order]
    mean_key = mlines.Line2D([], [], linestyle="none", marker="o", markersize=3.2,
                             markerfacecolor="white", markeredgecolor=RANGE_COLOR, markeredgewidth=.8)
    range_marker = MarkerPath(
        [(-.3, .5), (.3, .5), (0, .5), (0, -.5), (-.3, -.5), (.3, -.5)],
        [MarkerPath.MOVETO, MarkerPath.LINETO] * 3,
    )
    range_key = mlines.Line2D([], [], linestyle="none", marker=range_marker, markersize=8,
                              markerfacecolor="none", markeredgecolor=RANGE_COLOR, markeredgewidth=.9)
    ax.legend(handles=[*handles, mean_key, range_key],
              labels=[*labels, "Average CSS", "Range of CSS across three runs"],
              handler_map={tuple: HandlerTuple(ndivide=1)},
              ncols=columns + 1, loc="upper center", bbox_to_anchor=(.5, .975),
              fontsize=9.2, handlelength=1.35, handleheight=1.3, handletextpad=.32,
              columnspacing=.85, labelspacing=.19, borderpad=.40, borderaxespad=0,
              frameon=True, fancybox=False, facecolor="white", edgecolor="#707070", framealpha=1)


def plot_approaches(scores, output):
    styles = bar_styles()
    bar_width = .71
    bar_step = 1.10
    centers = np.arange(len(RATES)) * (len(METHODS) * bar_step + 1.3)
    offsets = (np.arange(len(METHODS)) - (len(METHODS) - 1) / 2) * bar_step
    with plt.rc_context({"font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
                         "font.size": 8, "hatch.linewidth": 0.6}):
        fig, ax = plt.subplots(figsize=(9.5, 3.315))
        fig.subplots_adjust(left=.0834, right=.98, bottom=.49 / fig.get_figheight(), top=.97)
        for left, right in zip(centers, centers[1:]):
            ax.axvline((left + right) / 2, color="#ABABAB", linewidth=.6, zorder=1)
        for center, (_, proportion) in zip(centers, RATES):
            for offset, method in zip(offsets, METHODS):
                runs = scores[method][proportion]
                avg, low, high = mean(runs), min(runs), max(runs)
                x = center + offset
                bar_left = x - .33
                range_x = x + .52
                for layer in styles[method]:
                    ax.bar(bar_left, avg, width=bar_width, align="edge", zorder=3, **layer)
                ax.vlines(range_x, low, high, color=RANGE_COLOR, linewidth=.9, zorder=4)
                ax.hlines([low, high], range_x - .04, range_x + .04, color=RANGE_COLOR, linewidth=.9, zorder=4)
                ax.scatter(range_x, avg, s=9, facecolors="white", edgecolors=RANGE_COLOR, linewidths=.8, zorder=5)
                ax.annotate(f"{avg:.3f}", (bar_left + bar_width / 2, avg), xytext=(-0.6, 2.5),
                            textcoords="offset points", ha="center", va="bottom", fontsize=8.5,
                            fontweight="bold", zorder=6)

        ax.set_xticks(centers, [label for _, label in RATES], fontweight="bold")
        ax.set_xlim(centers[0] + offsets[0] - .7, centers[-1] + offsets[-1] + .8)
        ax.set_ylim(0, 1)
        ax.set_xlabel(r"$P_p$ (Expected perturbation proportion)", fontsize=11.5, fontweight="bold")
        axes_box = ax.get_position()
        label_center = (.5 + 5 / (72 * fig.get_figheight()) - axes_box.y0) / axes_box.height
        label_size = 11.5
        css_label = ax.set_ylabel("CSS (Constraint sensitivity score)", fontsize=label_size,
                                  fontweight="bold", labelpad=15, y=label_center)
        hint = TextArea("(Higher is better)", textprops=dict(rotation=90, fontsize=label_size,
                                                            fontweight="bold", color="0.3"))
        arrow_length = .75 * label_size
        arrow_width = .55 * label_size
        arrow = DrawingArea(arrow_length, arrow_width)
        arrow.add_artist(mpatches.FancyArrow(
            arrow_length, arrow_width / 2, -arrow_length, 0, width=.18 * label_size,
            head_width=arrow_width, head_length=.325 * label_size, length_includes_head=True,
            linewidth=0, color="0.3"))
        hint_line = VPacker(children=[hint, arrow], align="center", pad=0, sep=2)
        ax.add_artist(AnnotationBbox(hint_line, (1, .5), xycoords=css_label, xybox=(2, 0),
                                     boxcoords="offset points", box_alignment=(0, .5), pad=0, frameon=False))
        ax.tick_params(axis="both", length=2.5, pad=3, labelsize=10.5)
        ax.grid(True, axis="y", alpha=.15, linestyle="--", color="black")
        ax.set_axisbelow(True)
        add_legend(ax, styles)
        fig.savefig(output, dpi=300)
        plt.close(fig)


def main():
    scores = {method: read_scores(pattern) for method, pattern in METHODS.items()}
    table = ablation_table()
    with TemporaryDirectory(dir=RESULTS) as tmp:
        figure = Path(tmp) / "constraint_sensitivity.pdf"
        data = Path(tmp) / "constraint_sensitivity_ablation.json"
        widths = Path(tmp) / "css_range_width.json"
        plot_approaches(scores, figure)
        data.write_text(json.dumps(table, indent=2) + "\n", encoding="utf-8")
        widths.write_text(json.dumps(range_width_table(scores), indent=2) + "\n", encoding="utf-8")
        for path in (figure, data, widths):
            output = RESULTS / path.name
            path.replace(output)
            print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()

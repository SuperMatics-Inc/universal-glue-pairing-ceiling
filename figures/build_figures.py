# SPDX-License-Identifier: Apache-2.0
"""Generate the schematic and exact-coefficient comparison used in the paper.

The coefficient data are taken from Theorems 1, 2, and 3 of main.tex.
The PDF and PNG outputs are licensed under CC-BY-4.0; see ../LICENSE.
"""
from pathlib import Path
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parent
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
PURPLE = "#CC79A7"
INK = "#20252B"
MUTED = "#56616B"
PALE = "#F4F7F9"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 12,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.facecolor": "white",
})


def route_figure() -> None:
    fig, ax = plt.subplots(figsize=(9.0, 3.25), constrained_layout=True)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.set_title("Which ceiling applies?", color=INK, pad=8)

    boxes = [
        (0.025, BLUE, "Retarded glue", "positive spectral\nmoment"),
        (0.275, ORANGE, "Normal equation", "matched input or\nfolded dominance"),
        (0.525, GREEN, "Branch conditions", "scalar, centered,\ncausal, or general"),
        (0.775, PURPLE, "Ceiling", "coefficient times\nthe moment scale"),
    ]
    y, width, height = 0.34, 0.20, 0.47
    for x, color, heading, body in boxes:
        patch = FancyBboxPatch(
            (x, y), width, height,
            boxstyle="round,pad=0.014,rounding_size=0.025",
            linewidth=1.4, edgecolor=color, facecolor=PALE,
        )
        ax.add_patch(patch)
        ax.text(x + width / 2, y + height * 0.70, heading,
                ha="center", va="center", weight="bold", color=INK)
        ax.text(x + width / 2, y + height * 0.34, body,
                ha="center", va="center", color=INK, linespacing=1.35)

    for x0, x1 in ((0.228, 0.270), (0.478, 0.520), (0.728, 0.770)):
        ax.add_patch(FancyArrowPatch(
            (x0, 0.575), (x1, 0.575), arrowstyle="-|>",
            mutation_scale=12, linewidth=1.2, color=MUTED,
        ))
    ax.text(
        0.5, 0.12,
        "A sharp bound for relaxed weights need not be sharp on a physical branch.",
        ha="center", va="center", color=MUTED, fontsize=8.5,
    )
    fig.savefig(OUT / "ceiling-route.pdf", bbox_inches="tight")
    fig.savefig(OUT / "ceiling-route.png", dpi=145, bbox_inches="tight")
    plt.close(fig)


def coefficient_figure() -> None:
    # The scalar theorem reports C_infinity to 10 decimal places. U and the
    # coupled-channel coefficient are evaluated from their exact formulas.
    scalar = 0.1827262478
    centered = math.sqrt(6466219 / 3576050) / (2 * math.pi)
    coupled = 1 / (math.pi * math.sqrt(2))
    values = [scalar, centered, coupled]
    labels = [
        r"Scalar matched branch, scale $\sqrt{N_{\max}J}$",
        r"Finite centered or causal class, scale $\sqrt{\rho}$",
        r"Coupled norm envelope, scale $\sqrt{\rho}$",
    ]
    colors = [BLUE, GREEN, ORANGE]

    fig, ax = plt.subplots(figsize=(8.25, 3.35), constrained_layout=True)
    y = [2, 1, 0]
    ax.barh(y, values, height=0.56, color=colors, edgecolor="white", linewidth=0.8)
    ax.set_yticks(y, labels)
    ax.set_xlim(0, 0.258)
    ax.set_xlabel("Dimensionless coefficient multiplying the stated theorem scale")
    ax.set_title("The theorem coefficients use different branch hypotheses", color=INK, pad=9)
    ax.grid(axis="x", color="#DCE3E8", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#AAB4BC")
    ax.tick_params(axis="y", length=0, pad=8, colors=INK)
    ax.tick_params(axis="x", colors=MUTED)
    formula_labels = [
        r"$C_\infty$",
        r"$U\simeq0.2140147$",
        r"$1/(\pi\sqrt{2})\simeq0.2250791$",
    ]
    for yi, value, formula, color in zip(y, values, formula_labels, colors):
        label_color = "white" if color != ORANGE else INK
        ax.text(value - 0.004, yi, formula, va="center", ha="right",
                color=label_color, fontsize=8.5, weight="bold")
    ax.set_xticks([0, 0.05, 0.10, 0.15, 0.20, 0.25])
    fig.savefig(OUT / "coefficient-comparison.pdf", bbox_inches="tight")
    fig.savefig(OUT / "coefficient-comparison.png", dpi=155, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    route_figure()
    coefficient_figure()

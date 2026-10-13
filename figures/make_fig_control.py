# -*- coding: utf-8 -*-
"""fig_control: the five-arm gate control of Sec.4.8 and what it returned.

(a) the arms of Algorithm 1, (b) the time-series decomposition, (c) the tabular
differences. All numbers are taken from Sec.4.8 of the paper; nothing is fitted
here. Figure text is English throughout.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.dirname(os.path.abspath(__file__))

BLUE = "#2b6cb0"
RED = "#c0392b"
GREY = "#8a8f98"
DARK = "#2d3138"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.linewidth": 0.8,
    "mathtext.fontset": "dejavusans",
})

fig = plt.figure(figsize=(9.4, 3.75))
gs = fig.add_gridspec(1, 3, width_ratios=[1.42, 0.82, 0.86],
                      wspace=0.42, left=0.012, right=0.985,
                      top=0.90, bottom=0.10)

# ----------------------------------------------------------------- (a) design
ax = fig.add_subplot(gs[0, 0])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.set_title("(a) Five arms, one respect at a time", fontsize=10, pad=6)


def box(a, x, y, w, h, text, fc, ec, fs=8.4, weight="normal", tc=DARK):
    a.add_patch(FancyBboxPatch((x, y), w, h,
                               boxstyle="round,pad=0.006,rounding_size=0.02",
                               linewidth=1.0, facecolor=fc, edgecolor=ec,
                               zorder=2))
    a.text(x + w / 2, y + h / 2, text, ha="center", va="center",
           fontsize=fs, color=tc, zorder=3, weight=weight)


def arrow(a, x0, y0, x1, y1, color=GREY, lw=1.0):
    a.add_patch(FancyArrowPatch((x0, y0), (x1, y1), color=color,
                                arrowstyle="-|>", mutation_scale=8,
                                linewidth=lw,
                                connectionstyle="arc3,rad=0.0", zorder=1))


AX, AW, AH = 0.355, 0.415, 0.108        # arm boxes
SX, SW, SH = 0.010, 0.285, 0.108        # source boxes

arms = [                                 # y, label, facecolor, edgecolor
    (0.845, "1  SiLU  $\\sigma(x)$, frozen", "#f2f3f5", GREY),
    (0.660, "2  frozen at $\\theta_0$", "#dce8f5", BLUE),
    (0.475, "3  trained from $\\theta_0$", "#f7dcd8", RED),
    (0.290, "4  frozen at $\\theta_{rnd}$", "#f2f3f5", GREY),
    (0.105, "5  frozen at $\\theta_s$", "#ffffff", GREY),
]
for y, lab, fc, ec in arms:
    bold = "bold" if lab.startswith(("2", "3")) else "normal"
    box(ax, AX, y, AW, AH, lab, fc, ec, weight=bold)

box(ax, SX, 0.5675, SW, SH, "Search$(D,B)\\rightarrow\\theta_0$",
    "#eef4fb", BLUE, fs=7.9)
box(ax, SX, 0.290, SW, SH, "random $\\rightarrow\\theta_{rnd}$", "#f7f8f9", GREY)
box(ax, SX, 0.105, SW, SH, "Search per split $\\rightarrow\\theta_s$",
    "#f7f8f9", GREY, fs=7.8)

# one shared shape feeds arms 2 and 3
arrow(ax, SX + SW, 0.6215, AX, 0.714, BLUE, 1.3)
arrow(ax, SX + SW, 0.6215, AX, 0.529, RED, 1.3)
arrow(ax, SX + SW, 0.344, AX, 0.344)
arrow(ax, SX + SW, 0.159, AX, 0.159)
ax.text(SX + SW / 2, 0.700, "one shared\nsearched shape", ha="center",
        va="bottom", fontsize=7.6, color=BLUE, style="italic")

# brackets on the right
BX = AX + AW + 0.028


def bracket(a, x, y0, y1, text, color, weight="normal"):
    a.plot([x, x + 0.020, x + 0.020, x], [y0, y0, y1, y1],
           color=color, linewidth=1.1, clip_on=False)
    a.text(x + 0.030, (y0 + y1) / 2, text, ha="left", va="center",
           fontsize=8.6, color=color, weight=weight)


bracket(ax, BX, 0.899, 0.714, "$\\Delta_{init}$", GREY)
bracket(ax, BX, 0.714, 0.529, "$\\Delta_{learn}$", RED, "bold")

# ------------------------------------------------- (b) time-series waterfall
ax = fig.add_subplot(gs[0, 1])
ax.set_title("(b) 6 UCR, phase gate, 1D-CNN", fontsize=10, pad=6)
ax.axhline(0, color=DARK, linewidth=0.9)

ax.bar(0, 0.59, bottom=0.0, width=0.62, color=BLUE, edgecolor=BLUE, zorder=3)
ax.bar(1, 0.03, bottom=0.59, width=0.62, color=RED, edgecolor=RED, zorder=3)
ax.plot([-0.45, 1.42], [0.62, 0.62], color=DARK, linewidth=0.9, ls="--",
        zorder=4)
ax.text(1.46, 0.62, "total\n$+0.62$", ha="left", va="center", fontsize=7.8,
        color=DARK)
ax.plot([-0.45, 1.42], [0.15, 0.15], color=GREY, linewidth=1.0, ls=":",
        zorder=4)
ax.text(1.46, 0.15, "random\nfrozen\n$+0.15$", ha="left", va="center",
        fontsize=7.4, color=GREY)

ax.text(0, 0.30, "$+0.59$", ha="center", va="center", fontsize=9.5,
        color="white", weight="bold", zorder=5)
ax.text(1, 0.655, "$+0.03$\n$p=0.69$", ha="center", va="bottom", fontsize=8.4,
        color=RED, weight="bold")

ax.set_xticks([0, 1])
ax.set_xticklabels(["initial\nshape", "learning"], fontsize=8.6)
ax.set_xlim(-0.55, 2.25)
ax.set_ylim(0, 0.85)
ax.set_ylabel("accuracy over SiLU (points)", fontsize=8.6)
ax.tick_params(labelsize=8)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)

# ------------------------------------------------------ (c) tabular contrasts
ax = fig.add_subplot(gs[0, 2])
ax.set_title("(c) 49 OpenML, poly gate, MLP", fontsize=10, pad=6)

ax.axvspan(-0.3, 0.3, color="#e8eaed", zorder=0)
ax.text(0.0, 1.44, "$\\pm0.3$ equivalence bound", ha="center", va="top",
        fontsize=7.4, color=GREY)
ax.axvline(0, color=DARK, linewidth=0.9, zorder=2)

ax.barh(1, -0.015, height=0.34, color=RED, edgecolor=RED, zorder=3)
ax.barh(0, 0.316, height=0.34, color=BLUE, edgecolor=BLUE, zorder=3)

ax.text(-0.05, 1.0, "$-0.015$", ha="right", va="center", fontsize=8.4,
        color=RED, weight="bold")
ax.text(-0.05, 0.76, "$p=0.114$", ha="right", va="center", fontsize=7.4,
        color=GREY)
ax.text(0.35, 0.0, "$+0.316$", ha="left", va="center", fontsize=8.4,
        color=BLUE, weight="bold")
ax.text(0.35, -0.24, "$p_{Holm}=0.019$", ha="left", va="center", fontsize=7.4,
        color=GREY)

ax.set_yticks([1, 0])
ax.set_yticklabels(["learning\n(3 $-$ 2)", "initial shape\n(3 $-$ 4)"],
                   fontsize=8.4)
ax.set_ylim(-0.62, 1.58)
ax.set_xlim(-0.48, 0.86)
ax.set_xlabel("accuracy difference (points)", fontsize=8.6)
ax.tick_params(labelsize=8)
ax.tick_params(axis="y", length=0)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT, "fig_control." + ext), dpi=200,
                bbox_inches="tight")
print("wrote fig_control.pdf / .png")

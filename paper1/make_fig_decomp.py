# -*- coding: utf-8 -*-
"""Fig. 1 of paper 1: what a usual comparison measures, and how the trained-versus-frozen control
splits it (Eq. 1).  Schematic only, no data.  Style of fig_control.pdf (DejaVu Serif, navy/red).

    python make_fig_decomp.py        ->  fig_decomp.pdf
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY, FILL, DARK, RED, GREY = "#2c475f", "#eef2f6", "#d5dee7", "#b1452d", "#6b7b8b"
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 7.5, "mathtext.fontset": "dejavuserif"})

fig = plt.figure(figsize=(3.45, 2.12))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 10)
ax.set_ylim(0.15, 6.6)
ax.axis("off")


def box(x, y, w, h, text, fill=FILL, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.18",
                                fc=fill, ec=NAVY, lw=0.8))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=7.2,
            fontweight="bold" if bold else "normal", linespacing=1.25)


def arrow(x0, x1, y, color, label, lw=1.0):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>", mutation_scale=8,
                                 color=color, lw=lw, shrinkA=1, shrinkB=1))
    ax.text((x0 + x1) / 2, y + 0.28, label, ha="center", va="bottom", fontsize=8, color=color)


# (a) usual comparison
ax.text(0.15, 6.35, "(a) Usual comparison", ha="left", va="center", fontsize=8)
box(0.15, 4.55, 2.75, 1.15, "fixed activation\n(e.g. SiLU)")
box(6.45, 4.55, 3.4, 1.15, "learnable activation\n(trained)", fill=DARK)
arrow(2.95, 6.4, 5.12, NAVY, r"$\Delta_{\mathrm{total}}$")
ax.text(4.68, 4.62, "initial shape and learning\nchange together", ha="center", va="center",
        fontsize=6.5, color=GREY, style="italic", linespacing=1.2)

# (b) trained-versus-frozen control
ax.text(0.15, 3.85, "(b) Trained-versus-frozen control", ha="left", va="center", fontsize=8)
box(0.15, 2.05, 2.55, 1.15, "fixed\nreference")
box(3.72, 2.05, 2.55, 1.15, r"frozen at $\theta_0$" + "\n(no gradient)")
box(7.30, 2.05, 2.55, 1.15, r"trained from $\theta_0$", fill=DARK)
arrow(2.75, 3.67, 2.62, NAVY, r"$\Delta_{\mathrm{init}}$")
arrow(6.32, 7.25, 2.62, RED, r"$\Delta_{\mathrm{learn}}$", lw=1.3)
# bracket under the two matched arms
yb = 1.78
ax.plot([3.85, 3.85, 9.72, 9.72], [yb + 0.12, yb, yb, yb + 0.12], color=RED, lw=0.8)
ax.text(6.78, yb - 0.3, r"identical $\theta_0$, weights, optimizer, split, seed",
        ha="center", va="center", fontsize=6.5, color=RED)
ax.text(5.0, 0.68, r"$\Delta_{\mathrm{total}}=\Delta_{\mathrm{init}}+\Delta_{\mathrm{learn}}$",
        ha="center", va="center", fontsize=8.5, color=NAVY)

fig.savefig(os.path.join(HERE, "fig_decomp.pdf"))
print("wrote fig_decomp.pdf")

"""Framework overview figure (feedback 11.1).

The pipeline the feedback asks for:

    pre-activation x  ->  learnable pre-gate h(x;theta)  ->  bounded gate
    g = sigma(h)  ->  output f = x g

with the two basis choices shown as branches feeding h, so that a reader sees
at once that the polynomial and phase gates are two instantiations of one
parameterization rather than two unrelated activations.

Panel (b) shows the two realized gates so the abstract pipeline is grounded
in the curves it produces.
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = sys.argv[1] if len(sys.argv) > 1 else "fig0_framework"

BLUE, GREY, RED, GREEN = "#1f77b4", "0.45", "#d62728", "#2ca02c"
BOXFC, BOXEC = "#f4f6f9", "0.55"

fig = plt.figure(figsize=(8.6, 4.5))
gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0], hspace=0.42, wspace=0.28)

# ---------------------------------------------------------------- (a) pipeline
ax = fig.add_subplot(gs[0, :])
ax.set_xlim(0, 100); ax.set_ylim(0, 34); ax.axis("off")
ax.set_title(r"(a) One parameterization: $f(x;\theta)=x\,g(x;\theta)$, "
             r"$g=\sigma(h(x;\theta))$", fontsize=10, pad=6)


def box(cx, cy, w, h, text, fc=BOXFC, ec=BOXEC, fs=8.5, bold=False):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle="round,pad=0.6,rounding_size=1.2",
                                fc=fc, ec=ec, lw=1.1, zorder=2))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=3,
            fontweight="bold" if bold else "normal")


def arrow(x0, y0, x1, y1, color="0.35", ls="-"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), lw=1.2, color=color,
                                 ls=ls, arrowstyle="-|>", mutation_scale=11,
                                 shrinkA=1, shrinkB=1, zorder=1))


ROW = 22.5
box(9,  ROW, 15, 8.5, "Pre-activation\n$x$")
box(33, ROW, 19, 8.5, "Learnable pre-gate\n$h(x;\\theta)$", fc="#eaf2fb", bold=True)
box(59, ROW, 18, 8.5, "Bounded gate\n$g=\\sigma(h)\\in(0,1)$")
box(85, ROW, 17, 8.5, "Output\n$f=x\\,g$")
for x0, x1 in [(17, 23.5), (43, 49.5), (68.5, 76.5)]:
    arrow(x0, ROW, x1, ROW)

# the two basis branches feed the pre-gate
box(20, 6.5, 26, 8.0, r"Polynomial basis:  $h=ax+bx^{3}$", fc="#eaf2fb", fs=8)
box(56, 6.5, 30, 8.0, r"Phase basis:  $h=x+a\sin(bx)$", fc="#fdecec", fs=8)
arrow(20, 10.8, 29, 18.0, color=BLUE)
arrow(56, 10.8, 37, 18.0, color=RED)
ax.text(90.5, 6.5, "SiLU is an exact\nmember of both",
        ha="center", va="center", fontsize=7.5, color="0.30", style="italic")
ax.add_patch(FancyBboxPatch((78.5, 2.2), 24, 8.6,
                            boxstyle="round,pad=0.5,rounding_size=1.2",
                            fc="none", ec="0.75", lw=0.9, ls=(0, (3, 2))))

# ------------------------------------------------------- (b),(c) realized gates
sigmoid = lambda z: 1.0 / (1.0 + np.exp(-z))
x = np.linspace(-6, 6, 2000)
gs_ = sigmoid(x)
gp = sigmoid(2.0 * x + 0.05 * x ** 3)
gf = sigmoid(x + 0.6 * np.sin(3.0 * x))

axb = fig.add_subplot(gs[1, 0])
axb.plot(x, gs_, color=GREY, lw=1.9, ls="--", label=r"SiLU  $\sigma(x)$")
axb.plot(x, gp, color=BLUE, lw=1.9, label=r"Polynomial")
axb.plot(x, gf, color=RED, lw=1.9, label=r"Phase-adaptive")
axb.set_title(r"(b) Gate $g(x)$", fontsize=9.5)
axb.set_ylabel(r"$g(x)$"); axb.set_ylim(-0.05, 1.42)
axb.set_yticks([0.0, 0.5, 1.0])

axc = fig.add_subplot(gs[1, 1])
axc.plot(x, x * gs_, color=GREY, lw=1.9, ls="--", label=r"SiLU")
axc.plot(x, x * gp, color=BLUE, lw=1.9, label=r"Polynomial")
axc.plot(x, x * gf, color=RED, lw=1.9, label=r"Phase-adaptive")
axc.set_title(r"(c) Activation $f(x)=x\,g(x)$", fontsize=9.5)
axc.set_ylabel(r"$f(x)$"); axc.set_ylim(-1.4, 8.6)
axc.set_yticks([0, 4, 8])

for a in (axb, axc):
    a.axhline(0.0, color="k", lw=0.7); a.axvline(0.0, color="k", lw=0.7)
    a.set_xlabel(r"$x$"); a.set_xlim(-6, 6)
    a.legend(loc="upper left", frameon=True, framealpha=1.0, edgecolor="0.85",
             borderpad=0.35, handlelength=1.5, fontsize=7)

fig.savefig(OUT + ".pdf", bbox_inches="tight")
fig.savefig(OUT + ".png", dpi=150, bbox_inches="tight")
print("saved", OUT + ".pdf", OUT + ".png")

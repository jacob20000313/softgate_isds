"""Regenerate fig1_gate_curves (gate and activation of the two proposed gates).

Change vs. the original asset: panel (b) is titled with the unified notation
f(x) = x g(x) instead of y = x g(x) (Section 3.1). The representative
parameter values below are now stated in the caption so the figure is
reproducible.

Representative settings:
    polynomial gate    (a, b) = (2.0, 0.05)   steeper opening, faster saturation
    phase-adaptive     (a, b) = (0.6, 3.0)    same middle setting shown in fig3
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else "fig1_gate_curves"

sigmoid = lambda z: 1.0 / (1.0 + np.exp(-z))
g_silu = lambda x: sigmoid(x)
g_poly = lambda x, a, b: sigmoid(a * x + b * x ** 3)
g_phase = lambda x, a, b: sigmoid(x + a * np.sin(b * x))

A_POLY, B_POLY = 2.0, 0.05
A_PHASE, B_PHASE = 0.6, 3.0

x = np.linspace(-6, 6, 2000)
BLUE, GREY, RED = "#1f77b4", "0.5", "#d62728"

gs, gp, gf = g_silu(x), g_poly(x, A_POLY, B_POLY), g_phase(x, A_PHASE, B_PHASE)

fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.4))

# (a) the gate itself
ax = axes[0]
ax.plot(x, gs, color=GREY, lw=2, ls="--", label=r"SiLU gate $\sigma(x)$")
ax.plot(x, gp, color=BLUE, lw=2, label=r"Polynomial gate $\sigma(ax+bx^{3})$")
ax.plot(x, gf, color=RED, lw=2, label=r"Phase-adaptive gate")
ax.set_title(r"(a) Gate $g(x)$")
ax.set_ylabel(r"$g(x)$")
ax.set_ylim(-0.05, 1.55)
ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])

# (b) the resulting activation
ax = axes[1]
ax.plot(x, x * gs, color=GREY, lw=2, ls="--", label=r"SiLU")
ax.plot(x, x * gp, color=BLUE, lw=2, label=r"Polynomial soft gate")
ax.plot(x, x * gf, color=RED, lw=2, label=r"Phase-adaptive soft gate")
ax.set_title(r"(b) Activation $f(x) = x\,g(x)$")
ax.set_ylabel(r"$f(x)$")
ax.set_ylim(-1.4, 8.6)
ax.set_yticks([0, 2, 4, 6])

for ax in axes:
    ax.axhline(0.0, color="k", lw=0.8)
    ax.axvline(0.0, color="k", lw=0.8)
    ax.set_xlabel(r"$x$")
    ax.set_xlim(-6, 6)
    ax.legend(loc="upper left", frameon=True, framealpha=1.0,
              edgecolor="0.8", borderpad=0.4, handlelength=1.8, fontsize=8)

fig.tight_layout()
fig.savefig(OUT + ".pdf", bbox_inches="tight")
fig.savefig(OUT + ".png", dpi=150, bbox_inches="tight")
print("saved", OUT + ".pdf", OUT + ".png")

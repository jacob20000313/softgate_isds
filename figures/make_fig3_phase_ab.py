"""Regenerate fig3_phase_ab (phase-adaptive gate parameter roles).

Change vs. the original asset: the y-axis label is g_phase(x) instead of
G_phase(x), following the notation unified in Section 3.1 (f = activation
output, g = gate, h = pre-gate). Panel layout, parameter values, colours and
axis ranges are otherwise unchanged; y-axis headroom matches fig2 so the
legend sits in empty space.
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else "fig3_phase_ab"

sigmoid = lambda z: 1.0 / (1.0 + np.exp(-z))
g_phase = lambda x, a, b: sigmoid(x + a * np.sin(b * x))

x = np.linspace(-6, 6, 2000)
BLUE, GREEN, GREY, RED = "#1f77b4", "#2ca02c", "0.5", "#d62728"

fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.4))

# (a) amplitude a at fixed frequency b = 3
ax = axes[0]
ax.plot(x, g_phase(x, 0.0, 3.0), color=GREY, lw=2, ls="--", label=r"$a=0$ (SiLU)")
ax.plot(x, g_phase(x, 0.3, 3.0), color=BLUE, lw=2, label=r"$a=0.3$")
ax.plot(x, g_phase(x, 0.6, 3.0), color=GREEN, lw=2, label=r"$a=0.6$")
ax.plot(x, g_phase(x, 1.0, 3.0), color=RED, lw=2, label=r"$a=1.0$")
ax.set_title(r"(a) Amplitude $a$  ($b=3$)")

# (b) frequency b at fixed amplitude a = 0.6
ax = axes[1]
ax.plot(x, g_phase(x, 0.0, 1.0), color=GREY, lw=2, ls="--", label=r"$a=0$ (SiLU)")
ax.plot(x, g_phase(x, 0.6, 1.0), color=BLUE, lw=2, label=r"$b=1$")
ax.plot(x, g_phase(x, 0.6, 2.0), color=GREEN, lw=2, label=r"$b=2$")
ax.plot(x, g_phase(x, 0.6, 4.0), color=RED, lw=2, label=r"$b=4$")
ax.set_title(r"(b) Frequency $b$  ($a=0.6$)")

for ax in axes:
    ax.axhline(0.0, color="k", lw=0.8)
    ax.axvline(0.0, color="k", lw=0.8)
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$g_{\mathrm{phase}}(x)$")
    ax.set_xlim(-6, 6)
    ax.set_ylim(-0.05, 1.50)          # headroom reserved for the legend
    ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.legend(loc="upper left", frameon=True, framealpha=1.0,
              edgecolor="0.8", borderpad=0.4, handlelength=1.8, fontsize=9)

fig.tight_layout()
fig.savefig(OUT + ".pdf", bbox_inches="tight")
fig.savefig(OUT + ".png", dpi=150, bbox_inches="tight")
print("saved", OUT + ".pdf", OUT + ".png")

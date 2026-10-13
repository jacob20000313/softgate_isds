"""Regenerate fig2_poly_ab (polynomial gate parameter roles).

Feedback 11.2 asks for three additions:
  * mark the region where b < 0 produces tail suppression,
  * mark the SiLU point (a, b) = (1, 0) explicitly,
  * show the resulting activation curve, not only the gate.

Panels (a) and (b) keep the original gate views with the SiLU reference now
labelled at its parameter value; panel (c) is new and shows f(x) = x g(x) for
b < 0, b = 0 and b > 0, with the suppressed tail shaded. The turning point of
the non-monotone case is at |x| = sqrt(a / (3|b|)) (Proposition 4), which for
a = 1, b = -0.1 is |x| ~ 1.83; beyond it the gate closes again and the
activation is pulled back toward zero.
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else "fig2_poly_ab"

sigmoid = lambda z: 1.0 / (1.0 + np.exp(-z))
G = lambda x, a, b: sigmoid(a * x + b * x ** 3)

x = np.linspace(-5, 5, 1600)
BLUE, GREY, RED = "#1f77b4", "0.5", "#d62728"

fig, axes = plt.subplots(1, 3, figsize=(12.4, 3.5))

# ---------------------------------------------------------------- (a) opening
ax = axes[0]
ax.plot(x, G(x, 0.5, 0.0), color=BLUE, lw=2, label=r"$a=0.5$")
ax.plot(x, G(x, 1.0, 0.0), color=GREY, lw=2, ls="--",
        label=r"$a=1,\,b=0$ (SiLU)")
ax.plot(x, G(x, 2.0, 0.0), color=RED, lw=2, label=r"$a=2.0$")
ax.set_title(r"(a) Opening speed $a$  ($b=0$)")
ax.set_ylabel(r"$g_{\mathrm{poly}}(x)$")

# --------------------------------------------------------------- (b) curvature
ax = axes[1]
ax.plot(x, G(x, 1.0, -0.1), color=BLUE, lw=2, label=r"$b=-0.1$ (tail suppression)")
ax.plot(x, G(x, 1.0, 0.0), color=GREY, lw=2, ls="--",
        label=r"$a=1,\,b=0$ (SiLU)")
ax.plot(x, G(x, 1.0, 0.1), color=RED, lw=2, label=r"$b=+0.1$")
ax.set_title(r"(b) Tail curvature $b$  ($a=1$)")
ax.set_ylabel(r"$g_{\mathrm{poly}}(x)$")

# shade where the b<0 gate has turned back down: |x| > sqrt(a/(3|b|))
xt = np.sqrt(1.0 / (3 * 0.1))
for lo, hi in [(xt, 5.0), (-5.0, -xt)]:
    ax.axvspan(lo, hi, color=BLUE, alpha=0.09, zorder=0)
ax.axvline(xt, color=BLUE, lw=0.9, ls=":", zorder=1)
ax.axvline(-xt, color=BLUE, lw=0.9, ls=":", zorder=1)
ax.annotate(r"$|x|>\sqrt{a/3|b|}$" "\n" r"gate closes again",
            xy=(xt + 0.15, 0.55), fontsize=7.5, color=BLUE, va="center")

# ------------------------------------------------------------- (c) activation
ax = axes[2]
ax.plot(x, x * G(x, 1.0, -0.1), color=BLUE, lw=2, label=r"$b=-0.1$")
ax.plot(x, x * G(x, 1.0, 0.0), color=GREY, lw=2, ls="--", label=r"$b=0$ (SiLU)")
ax.plot(x, x * G(x, 1.0, 0.1), color=RED, lw=2, label=r"$b=+0.1$")
ax.set_title(r"(c) Activation $f(x)=x\,g_{\mathrm{poly}}(x)$")
ax.set_ylabel(r"$f(x)$")
ax.set_ylim(-5.6, 7.6)          # the b<0 branch reaches f ~ -5 at x = -5
ax.set_yticks([-4, -2, 0, 2, 4, 6])
for lo, hi in [(xt, 5.0), (-5.0, -xt)]:
    ax.axvspan(lo, hi, color=BLUE, alpha=0.09, zorder=0)
ax.annotate("suppressed tail", xy=(2.3, 2.6), fontsize=7.5, color=BLUE)
ax.annotate("negative tail passes\nthrough instead", xy=(-4.85, -3.6),
            fontsize=7.5, color=BLUE)

for ax in axes[:2]:
    ax.set_ylim(-0.05, 1.45)
    ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])

for ax in axes:
    ax.axhline(0.0, color="k", lw=0.8)
    ax.axvline(0.0, color="k", lw=0.8)
    ax.set_xlabel(r"$x$")
    ax.set_xlim(-5, 5)
    ax.plot([0], [0.5] if ax is not axes[2] else [0], marker="o", ms=5,
            mfc="w", mec="k", mew=1.2, zorder=5, ls="none")
    ax.legend(loc="upper left", frameon=True, framealpha=1.0,
              edgecolor="0.8", borderpad=0.45, handlelength=1.6, fontsize=7.5)

fig.tight_layout()
fig.savefig(OUT + ".pdf", bbox_inches="tight")
fig.savefig(OUT + ".png", dpi=150, bbox_inches="tight")
print("saved", OUT + ".pdf", OUT + ".png")

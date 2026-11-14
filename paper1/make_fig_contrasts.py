# -*- coding: utf-8 -*-
"""Fig. 4 of paper 1: trained minus frozen for every contrast, with 95% dataset-bootstrap intervals.

Reads the per-run result files in ../notebooks/<N>차/, rebuilds each contrast at the dataset
level exactly as the round's own analysis did, checks every mean against Table 4, and writes
  fig_contrasts.pdf, contrast_intervals.csv, per_dataset_contrasts.csv   (this folder)

    python make_fig_contrasts.py
"""
import os
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(os.path.dirname(HERE), "notebooks")
SUPP = HERE
P = lambda p: os.path.join(ROOT, *p.split("/"))
VAL = "val_sel"            # test accuracy at the epoch selected on validation
B, SEED = 10_000, 20261114
MARGIN = 0.3


def wide(df, index):
    return df.pivot_table(index=index, columns="arm", values=VAL, aggfunc="mean")


def pair(w, a, b):
    return (w[a] - w[b]).dropna()


# ── contrasts: (key, label, per-dataset differences, Table 4 value, equivalent?) ──────────────
R = []
d = wide(pd.read_csv(P("4차/softgate_pa/results/S3B_control.csv")), "dataset")
R.append(("pa6", "Phase-adaptive, 6 UCR, 1D-CNN", pair(d, "learnable", "frozen"), 0.03, False))
d = wide(pd.read_csv(P("10차/10차/results/S12_arms.csv")), "dataset")
R.append(("poly49", "Polynomial, 49 OpenML, MLP", pair(d, "poly_learn", "poly_frozen"), -0.015, True))
d = wide(pd.read_csv(P("14차/14차/results/S24_backbone.csv")), ["backbone", "dataset"])
R.append(("pa40_cnn", "Phase-adaptive, 40 UCR, 1D-CNN", pair(d.loc["1D-CNN"], "V3_trained", "V2_frozen"), -0.213, False))
R.append(("pa40_tr", "Phase-adaptive, 40 UCR, Transformer", pair(d.loc["Transformer"], "V3_trained", "V2_frozen"), -0.019, True))
s27 = pd.read_csv(P("17차/results/S27_ucr.csv"))
d = wide(s27, "dataset")
R.append(("pa123", "Phase-adaptive, 123 UCR, 1D-CNN", pair(d, "PA_trained", "PA_frozen"), 0.123, True))
u = wide(pd.read_csv(P("12차/12차/results/S21_ucr.csv")), "dataset")
t = wide(pd.read_csv(P("12차/12차/results/S22_tab.csv")), "dataset")
R.append(("swish_ucr", r"Swish-$\beta$, 123 UCR, 1D-CNN", pair(u, "A3_SwishB", "A2_SiLU"), -0.031, True))
R.append(("swish_tab", r"Swish-$\beta$, 49 OpenML, MLP", pair(t, "A3_SwishB", "A2_SiLU"), 0.023, True))
R.append(("prelu_ucr", "PReLU, 123 UCR, 1D-CNN", pair(u, "A5_PReLU", "A4_LReLU025"), 0.274, False))
R.append(("prelu_tab", "PReLU, 49 OpenML, MLP", pair(t, "A5_PReLU", "A4_LReLU025"), 0.135, True))
R.append(("sinlu", "SinLU, 123 UCR, 1D-CNN", pair(d, "SinLU_trained", "SinLU_frozen"), -0.112, True))

# equal budget: per (dataset, seed, mode) keep the best of the eight candidates on validation
# (ties -> lower candidate number), exactly as the 17th-round analysis does
def cand_of(arm):
    if arm in ("PA_frozen", "PA_trained"):
        return 0, arm[3:]
    if arm.startswith("PA_c"):
        k, m = arm[4:].split("_")
        return int(k), m
    return None


C = s27[s27.arm.map(lambda a: cand_of(a) is not None)].copy()
C["cand"] = C.arm.map(lambda a: cand_of(a)[0])
C["mode"] = C.arm.map(lambda a: cand_of(a)[1])
sel = []
for (ds, sd, md), g in C.groupby(["dataset", "seed", "mode"]):
    g = g.drop_duplicates("cand")
    assert len(g) == 8
    best = g.sort_values(["best_val", "cand"], ascending=[False, True]).iloc[0]
    sel.append(dict(dataset=ds, seed=sd, mode=md, sel=float(best[VAL])))
S = pd.DataFrame(sel).pivot_table(index="dataset", columns="mode", values="sel", aggfunc="mean")
R.append(("equal_budget", "Equal budget: best of 8 shapes, 123 UCR", (S["trained"] - S["frozen"]).dropna(), 0.185, True))
# positive control: PReLU frozen at a = 0 (= ReLU) minus frozen at a = 0.25 (= LeakyReLU 0.25)
R.append(("positive_control", r"Positive control: PReLU $a=0$ vs $a=0.25$", pair(u, "A1_ReLU", "A4_LReLU025"), 0.972, None))

# ── intervals, checks, tables ────────────────────────────────────────────────────────────────
rng = np.random.default_rng(SEED)
rows, per = [], []
for key, label, s, pub, eq in R:
    x = s.values.astype(float)
    m = x.mean()
    assert abs(m - pub) <= 0.006, (key, m, pub)          # every mean must match Table 4
    boot = x[rng.integers(0, len(x), size=(B, len(x)))].mean(1)
    lo, hi = np.percentile(boot, [2.5, 97.5])
    rows.append(dict(contrast=key, n=len(x), mean=round(m, 4), ci95_low=round(lo, 4), ci95_high=round(hi, 4),
                     wins=int((x > 0).sum()), losses=int((x < 0).sum()), ties=int((x == 0).sum()),
                     wilcoxon_p=float(stats.wilcoxon(x).pvalue)))
    per += [dict(contrast=key, dataset=k, difference=round(float(v), 4)) for k, v in s.items()]
T = pd.DataFrame(rows)
T.to_csv(os.path.join(SUPP, "contrast_intervals.csv"), index=False)
pd.DataFrame(per).to_csv(os.path.join(SUPP, "per_dataset_contrasts.csv"), index=False)
print(T.to_string(index=False))

# ── figure (style of the original Fig. 3) ────────────────────────────────────────────────────
NAVY, BAND, ZERO, RED = "#2c475f", "#dfe7ed", "#6b7b8b", "#b1452d"
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 7.5, "mathtext.fontset": "dejavusans",
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.0})
ypos = [13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 2.4, 1.0]       # ten contrasts, equal budget, control
fig, ax = plt.subplots(figsize=(5.4, 3.05))
ax.axvspan(-MARGIN, MARGIN, color=BAND, zorder=0, lw=0)
ax.axvline(0, color=ZERO, lw=0.8, zorder=1)
ax.text(0, 13.85, r"$\pm$0.3 margin", ha="center", va="center", fontsize=6.5, color=ZERO)
for (key, label, s, pub, eq), y, r in zip(R, ypos, rows):
    c = RED if eq is None else NAVY
    ax.plot([r["ci95_low"], r["ci95_high"]], [y, y], color=c, lw=1.0, zorder=2, solid_capstyle="butt")
    for e in (r["ci95_low"], r["ci95_high"]):
        ax.plot([e, e], [y - 0.18, y + 0.18], color=c, lw=0.8, zorder=2)
    if eq is None:
        ax.plot(r["mean"], y, marker="D", ms=5.0, color=RED, zorder=3)
    else:
        ax.plot(r["mean"], y, marker="o", ms=5.0, mec=NAVY, mew=1.1,
                mfc=NAVY if eq else "white", zorder=3)
ax.set_yticks(ypos)
ax.set_yticklabels([lab for _, lab, *_ in R])
ax.set_ylim(0.3, 14.3)
ax.set_xlim(-0.75, 1.65)
ax.set_xticks([-0.6, -0.3, 0.0, 0.3, 0.6, 0.9, 1.2, 1.5])
ax.set_xticklabels(["−0.6", "−0.3", "0.0", "0.3", "0.6", "0.9", "1.2", "1.5"])
ax.set_xlabel("Difference (percentage points)")
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
ax.tick_params(axis="y", length=0)
fig.tight_layout(pad=0.4)
fig.savefig(os.path.join(HERE, "fig_contrasts.pdf"))
print("wrote fig_contrasts.pdf")

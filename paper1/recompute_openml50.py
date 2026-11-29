"""Recompute the OpenML-50 numbers of the paper from the per-run results in ../openml50/.

Covers Supplementary Section S7 (the Friedman test, Tables S-tabular, poly-overall, s-basis and
poly-full) and the two benchmark figures of main-text Section 5.1 (+0.195 under the tuned protocol,
-0.015 under the SiLU-start protocol). Each printed number is checked against the value in the paper.

Run from the repository root:   python paper1/recompute_openml50.py
Needs numpy, pandas, scipy.

The benchmark was run by a co-author (MLP backbone, five seeds 1001-1005, test balanced accuracy):
  tuned protocol      openml50/openml50_learned_init_hpo/combined_analysis/paper_ready/runs.csv
                      (six fixed activations from the first campaign, four learnable ones re-run with
                      their initial values searched; 2,500 runs)
  SiLU-start protocol openml50/openml50_fast3day/analysis/runs.csv
                      (every gate starts at its SiLU-equivalent point; 2,500 runs)
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).resolve().parents[1] / "openml50"
TUNED = DATA / "openml50_learned_init_hpo/combined_analysis/paper_ready/runs.csv"
SILU_START = DATA / "openml50_fast3day/analysis/runs.csv"
REFERENCE = DATA / "openml50_learned_init_hpo/combined_analysis_fast/wilcoxon_holm_vs_silu.csv"

TIE = 0.001                      # practical margin of W/T/L: 0.1 points of balanced accuracy
BOOT, BOOT_SEED = 10_000, 20260804
ORDER = ["relu", "gelu", "mish", "sigmoid", "tanh", "sinlu", "poly", "poly_phase_joint",
         "poly_phase_weighted", "silu"]
NAME = {"relu": "ReLU", "gelu": "GELU", "mish": "Mish", "sigmoid": "Sigmoid", "tanh": "Tanh",
        "sinlu": "SinLU", "poly": "Polynomial gate", "poly_phase_joint": "Joint gate",
        "poly_phase_weighted": "Weighted gate", "silu": "SiLU"}
failures = []


def check(label, got, paper, digits):
    """Compare a recomputed number with the value printed in the paper, at the paper's precision."""
    ok = round(got, digits) == round(paper, digits)
    if not ok:
        failures.append(label)
    return f"{got:+.{digits}f}" + ("" if ok else f"  <-- paper {paper:+.{digits}f}")


def load(path):
    runs = pd.read_csv(path, encoding="utf-8-sig")
    assert len(runs) == 2500 and runs.groupby(["dataset", "activation"]).size().eq(5).all()
    return runs


def per_dataset(runs, metric="test_balanced_accuracy"):
    """Dataset x activation table of the five-seed mean."""
    return runs.groupby(["dataset", "activation"])[metric].mean().unstack()[ORDER]


def wtl(d):
    d = np.round(d, 12)          # 7/7000 - 0.001 on gisette is a tie, not a float-noise win
    return int((d > TIE).sum()), int((abs(d) <= TIE).sum()), int((d < -TIE).sum())


def holm(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    adj = np.maximum.accumulate((len(p) - np.arange(len(p))) * p[order])
    out = np.empty_like(p)
    out[order] = np.minimum(adj, 1.0)
    return out


def mean_ranks(table, decimals=None):
    """Rank 1 = highest balanced accuracy on a dataset; tied activations share the average rank.
    The co-author's two analyses differ in one detail, kept here so that the printed values match:
    the tuned-protocol ranks use the raw five-seed means, while the SiLU-start ranks
    (openml50_fast3day/analysis/task_ranks.csv) treat means equal to 12 decimals as ties."""
    if decimals is not None:
        table = table.round(decimals)
    return table.rank(axis=1, ascending=False, method="average").mean()


# ---------------------------------------------------------------- tuned protocol (Table S-tabular)
tuned = load(TUNED)
ba = per_dataset(tuned)
n = len(ba)
rng = np.random.default_rng(BOOT_SEED)
idx = rng.integers(0, n, size=(BOOT, n))      # one set of dataset resamples shared by all activations
rows = []
for act in ORDER[:-1]:
    d = (ba[act] - ba["silu"]).to_numpy()
    boot = d[idx].mean(axis=1)
    rows.append(dict(activation=act, mean_delta=d.mean(), ci95_low=np.percentile(boot, 2.5),
                     ci95_high=np.percentile(boot, 97.5), wtl=wtl(d), p_raw=stats.wilcoxon(d).pvalue))
tab = pd.DataFrame(rows)
tab["p_holm"] = holm(tab.p_raw)

ref = pd.read_csv(REFERENCE, encoding="utf-8-sig").set_index("activation")
PAPER_S_TABULAR = {  # Table S-tabular: delta, CI low, CI high, W/T/L, p_Holm
    "poly_phase_joint": (0.269, -0.173, 0.703, (23, 9, 18), 1.00),
    "poly": (0.195, -0.191, 0.580, (23, 12, 15), 1.00),
    "sinlu": (0.188, -0.352, 0.675, (24, 7, 19), 1.00),
    "mish": (0.068, -0.355, 0.464, (19, 11, 20), 1.00),
    "poly_phase_weighted": (-0.037, -0.371, 0.279, (20, 9, 21), 1.00),
    "gelu": (-0.242, -0.606, 0.096, (22, 7, 21), 1.00),
    "relu": (-0.362, -1.013, 0.176, (20, 12, 18), 1.00),
    "tanh": (-0.490, -1.315, 0.426, (11, 5, 34), 0.13),
    "sigmoid": (-4.469, -6.530, -2.613, (8, 5, 37), 9.4e-7),
}
print("Table S-tabular: difference from SiLU, 50 OpenML datasets, tuned protocol (points)")
for act, (dp, lo, hi, w, ph) in PAPER_S_TABULAR.items():
    r = tab.set_index("activation").loc[act]
    same = np.allclose([r.mean_delta, r.ci95_low, r.ci95_high, r.p_raw, r.p_holm],
                       ref.loc[act, ["mean_delta", "ci95_low", "ci95_high", "p_raw", "p_holm"]].to_numpy(float),
                       rtol=1e-9, atol=1e-12)
    if not same or r.wtl != w or r.wtl != tuple(ref.loc[act, ["wins", "ties", "losses"]]):
        failures.append(f"S-tabular {act} vs reference CSV")
    if r.wtl != w:
        failures.append(f"S-tabular {act} W/T/L")
    ok_p = f"{r.p_holm:.2g}" == f"{ph:.2g}" or (ph == 1.00 and r.p_holm > 0.995)
    if not ok_p:
        failures.append(f"S-tabular {act} p_Holm")
    print(f"  {NAME[act]:16s} {check(act, 100 * r.mean_delta, dp, 3)}  "
          f"[{check(act + ' lo', 100 * r.ci95_low, lo, 3)}, {check(act + ' hi', 100 * r.ci95_high, hi, 3)}]  "
          f"{'/'.join(map(str, r.wtl))}  p_Holm {r.p_holm:.2g}"
          f"{'' if ok_p else '  <-- paper ' + str(ph)}  {'(= reference CSV)' if same else '(DIFFERS from reference CSV)'}")

# ------------------------------------------------------------------- Friedman and Table poly-overall
fr = stats.friedmanchisquare(*[ba[c] for c in ORDER])
print(f"\nFriedman over ten activations: chi2_F = {check('Friedman', fr.statistic, 90.06, 2)}, p = {fr.pvalue:.1e} (paper 1.6e-15)")
if f"{fr.pvalue:.1e}" != "1.6e-15":
    failures.append("Friedman p")
r12 = mean_ranks(ba, 12)
print(f"  (treating means equal to 12 decimals as ties would give ReLU {r12['relu']:.2f} and GELU {r12['gelu']:.2f}; "
      "no conclusion depends on it)")

acc, f1 = per_dataset(tuned, "test_accuracy"), per_dataset(tuned, "test_macro_f1")
seed_sd = tuned.groupby(["dataset", "activation"]).test_balanced_accuracy.std().unstack()[ORDER].mean()
runtime = tuned.groupby("activation").runtime_sec.sum()
ba12 = ba.round(12)               # a tie for the best mean counts for each tied activation
wins = ba12.eq(ba12.max(axis=1), axis=0).sum()
mr = mean_ranks(ba)
PAPER_OVERALL = {  # mean rank, mean BA, accuracy, macro-F1, seed sd, runtime vs SiLU, wins
    "poly_phase_joint": (4.31, .8580, .8797, .8393, .0133, 1.16, 8), "sinlu": (4.35, .8572, .8756, .8372, .0149, 1.40, 13),
    "mish": (4.97, .8560, .8775, .8375, .0115, 1.09, 5), "poly": (4.98, .8573, .8818, .8412, .0136, 1.29, 7),
    "relu": (5.11, .8517, .8845, .8408, .0165, 0.87, 6), "gelu": (5.12, .8529, .8801, .8375, .0149, 1.00, 5),
    "silu": (5.18, .8553, .8767, .8358, .0151, 1.00, 5), "poly_phase_weighted": (5.19, .8549, .8779, .8380, .0128, 1.94, 3),
    "tanh": (7.12, .8504, .8639, .8238, .0155, 1.30, 3), "sigmoid": (8.67, .8106, .8646, .8016, .0257, 1.72, 0),
}
print("\nTable poly-overall: mean rank, mean BA, accuracy, macro-F1, seed sd, runtime vs SiLU, wins")
for act, (r0, b0, a0, m0, s0, t0, w0) in PAPER_OVERALL.items():
    if wins[act] != w0:
        failures.append(f"overall {act} wins")
    print(f"  {NAME[act]:16s} {check(act + ' rank', mr[act], r0, 2)}  {check(act + ' BA', ba[act].mean(), b0, 4)}  "
          f"{check(act + ' acc', acc[act].mean(), a0, 4)}  {check(act + ' F1', f1[act].mean(), m0, 4)}  "
          f"{check(act + ' sd', seed_sd[act], s0, 4)}  {check(act + ' time', runtime[act] / runtime['silu'], t0, 2)}  "
          f"{wins[act]}{'' if wins[act] == w0 else '  <-- paper ' + str(w0)}")
if wins.sum() != 55:
    failures.append("wins sum")
print(f"  wins sum to {wins.sum()} (paper 55)")

# ------------------------------------------------------------------------------- Table s-basis
print("\nTable s-basis (a): tuned protocol, pairwise, Holm over three comparisons")
pairs = [("poly_phase_joint", "poly", 0.074, (24, 11, 15), 0.56), ("poly_phase_joint", "poly_phase_weighted", 0.306, (27, 11, 12), 0.11),
         ("poly_phase_weighted", "poly", -0.231, (16, 12, 22), 0.56)]
pp = holm([stats.wilcoxon(ba[a] - ba[b]).pvalue for a, b, *_ in pairs])
for (a, b, dp, w, ph), p in zip(pairs, pp):
    d = (ba[a] - ba[b]).to_numpy()
    if wtl(d) != w or round(p, 2) != ph:
        failures.append(f"s-basis(a) {a}-{b}")
    print(f"  {NAME[a]} - {NAME[b]:16s} {check(a + '-' + b, 100 * d.mean(), dp, 3)}  {'/'.join(map(str, wtl(d)))}  p_Holm {p:.2f}")

start = per_dataset(load(SILU_START))
mr_start = mean_ranks(start, 12)
print("Table s-basis (b): SiLU-start protocol, vs SiLU (Holm over three), mean rank over ten activations")
rows_b = [("poly", -0.015, (20, 7, 23), 4.76), ("poly_phase_joint", -0.244, (17, 9, 24), 5.26), ("poly_phase_weighted", 0.018, (19, 13, 18), 4.93)]
pb = holm([stats.wilcoxon(start[a] - start["silu"]).pvalue for a, *_ in rows_b])
for (a, dp, w, r0), p in zip(rows_b, pb):
    d = (start[a] - start["silu"]).to_numpy()
    if wtl(d) != w or p < 0.995:
        failures.append(f"s-basis(b) {a}")
    print(f"  {NAME[a]:16s} - SiLU {check(a + ' start', 100 * d.mean(), dp, 3)}  {'/'.join(map(str, wtl(d)))}  "
          f"rank {check(a + ' start rank', mr_start[a], r0, 2)}  p_Holm {p:.2f}")

# ------------------------------------------------------------------------------- Table poly-full
full = (100 * ba[["silu", "poly", "poly_phase_joint", "poly_phase_weighted"]]).round(2)
summary = pd.read_csv(DATA / "openml50_learned_init_hpo/combined_analysis_fast/combined_task_summary.csv", encoding="utf-8-sig")
summary = summary.pivot(index="dataset", columns="activation", values="test_balanced_accuracy_mean")[ORDER]
if not np.allclose(ba.to_numpy(), summary.loc[ba.index].to_numpy(), rtol=0, atol=1e-12):
    failures.append("per-dataset means vs combined_task_summary.csv")
print(f"\nTable poly-full: per-dataset mean balanced accuracy (%), {len(full)} datasets "
      "(all 500 dataset x activation means equal combined_task_summary.csv); first rows:")
print(full.head(5).to_string())

print("\nMain text, Section 5.1: tuned polynomial gate vs SiLU "
      f"{100 * tab.set_index('activation').loc['poly', 'mean_delta']:+.3f} points; SiLU-start polynomial gate vs SiLU "
      f"{100 * (start['poly'] - start['silu']).mean():+.3f} points")
print("\nALL CHECKS PASS" if not failures else f"\n{len(failures)} MISMATCHES: {failures}")

# -*- coding: utf-8 -*-
"""
S25 — 15차 · 등가성 검정 (TOST)

사전등록: 사전등록_15차_등가성_2026-08-17.md
새 학습 없음. 등록·실행이 끝난 차수의 원자료만 다시 잰다. GPU 0시간.

    python S25_등가성검정.py

출력: 15차/results/S25_tost.csv, 15차/15차_등가성_결과.txt
"""
import io
import os
import numpy as np
import pandas as pd
from scipy import stats

# ── 사전등록에서 고정한 값 ────────────────────────────────────────────
DELTA = 0.3          # 등가 문턱 (정확도 백분율 포인트). §4 에서 고정.
ALPHA = 0.05
G0_TOL = 0.01        # 관문 G0: 원고 실린 값과의 허용 오차

ROOT = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(ROOT)


def P(p):
    return os.path.join(PAPER, *p.split("/"))


# ── 도구 ─────────────────────────────────────────────────────────────
def tost(d, delta=DELTA):
    """Wilcoxon 기반 TOST. d = 학습 - 고정 (데이터셋별 차이).

    p_lower: d > -delta 인가   p_upper: d < +delta 인가
    둘 다 통과해야 등가이므로 p_TOST = max.
    """
    d = np.asarray(d, float)
    if np.allclose(d, 0):
        return 0.0, 0.0, 0.0          # 완전 동일 = 자명하게 등가
    lo = stats.wilcoxon(d + delta, alternative="greater").pvalue
    hi = stats.wilcoxon(d - delta, alternative="less").pvalue
    return lo, hi, max(lo, hi)


def delta_min(d, hi=5.0, tol=1e-4):
    """등가가 성립하는 최소 delta (이분탐색). 사후 서술량."""
    d = np.asarray(d, float)
    if tost(d, hi)[2] >= ALPHA:
        return float("nan")
    lo = 0.0
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if tost(d, mid)[2] < ALPHA:
            hi = mid
        else:
            lo = mid
    return hi


def holm(pv):
    idx = np.argsort(pv)
    m, adj, run = len(pv), np.empty(len(pv)), 0.0
    for r, i in enumerate(idx):
        run = max(run, (m - r) * pv[i])
        adj[i] = min(run, 1.0)
    return adj


def paired(df, index, arm_col, learn, frozen, value):
    """데이터셋 단위로 접어 (학습 - 고정) 벡터를 만든다."""
    w = df.pivot_table(index=index, columns=arm_col, values=value, aggfunc="mean")
    w = w[[frozen, learn]].dropna()
    return (w[learn] - w[frozen]).values


# ── 9개 지점 ─────────────────────────────────────────────────────────
E = []

# E1  5팔 시계열 (4차 S3B_control)
d = pd.read_csv(P("4차/softgate_pa/results/S3B_control.csv"))
E.append(("E1", "5-arm time series, trained - frozen",
          paired(d, "dataset", "arm", "learnable", "frozen", "val_sel"), +0.03))

# E2  5팔 표 (10차 S12_arms)
d = pd.read_csv(P("10차/10차/results/S12_arms.csv"))
E.append(("E2", "5-arm tabular, trained - frozen",
          paired(d, "dataset", "arm", "poly_learn", "poly_frozen", "val_sel"), -0.015))

# E3~E6  외부 활성화 (12차)
u = pd.read_csv(P("12차/12차/results/S21_ucr.csv"))
t = pd.read_csv(P("12차/12차/results/S22_tab.csv"))
E.append(("E3", "Swish-beta UCR, trained - frozen",
          paired(u, "dataset", "arm", "A3_SwishB", "A2_SiLU", "val_sel"), -0.031))
E.append(("E4", "Swish-beta tabular, trained - frozen",
          paired(t, "dataset", "arm", "A3_SwishB", "A2_SiLU", "val_sel"), +0.023))
E.append(("E5", "PReLU UCR, trained - frozen",
          paired(u, "dataset", "arm", "A5_PReLU", "A4_LReLU025", "val_sel"), +0.274))
E.append(("E6", "PReLU tabular, trained - frozen",
          paired(t, "dataset", "arm", "A5_PReLU", "A4_LReLU025", "val_sel"), +0.135))

# E7~E9  14차 백본
b = pd.read_csv(P("14차/14차/results/S24_backbone.csv"))
piv = b.pivot_table(index=["backbone", "dataset"], columns="arm",
                    values="val_sel", aggfunc="mean")
dt = (piv.loc["Transformer"].V3_trained - piv.loc["Transformer"].V2_frozen).values
dc = (piv.loc["1D-CNN"].V3_trained - piv.loc["1D-CNN"].V2_frozen).values
E.append(("E7", "14th Transformer, trained - frozen", dt, -0.019))
E.append(("E8", "14th 1D-CNN, trained - frozen", dc, -0.213))
E.append(("E9", "14th backbone interaction (Trans - CNN)", dt - dc, +0.193))

# ── 실행 ─────────────────────────────────────────────────────────────
rows = []
for tag, name, d, published in E:
    mean = float(np.mean(d))
    gate = abs(mean - published) <= G0_TOL
    lo, hi, p = tost(d)
    two = (1.0 if np.allclose(d, 0)
           else stats.wilcoxon(d, alternative="two-sided").pvalue)
    rows.append(dict(endpoint=tag, name=name, n=len(d), mean=mean,
                     published=published, gate_G0=gate, sd=float(np.std(d, ddof=1)),
                     p_lower=lo, p_upper=hi, p_tost=p, p_two_sided=two,
                     delta_min=delta_min(d)))

R = pd.DataFrame(rows)
ok = R.gate_G0.values
R["p_tost_holm"] = np.nan
R.loc[ok, "p_tost_holm"] = holm(R.loc[ok, "p_tost"].values)
R["equivalent"] = R.p_tost_holm < ALPHA

os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
R.to_csv(os.path.join(ROOT, "results", "S25_tost.csv"), index=False)

# ── 보고서 ───────────────────────────────────────────────────────────
o = []
A = o.append
A("S25 — 등가성 검정 (TOST)   delta = %.1f 점,  alpha = %.2f" % (DELTA, ALPHA))
A("사전등록: 사전등록_15차_등가성_2026-08-17.md   ·   새 학습 없음")
A("")
A("관문 G0 — 재계산한 평균차가 원고 값과 %.2f 이내인가" % G0_TOL)
for _, r in R.iterrows():
    A("  %-3s  재계산 %+7.4f   원고 %+7.3f   %s"
      % (r.endpoint, r["mean"], r.published, "통과" if r.gate_G0 else "실패"))
A("")
A("=" * 86)
A("%-3s %-34s %4s %8s %7s %8s %9s %s"
  % ("", "지점", "n", "평균차", "sd", "p_TOST", "p_Holm", "판정"))
A("=" * 86)
for _, r in R.iterrows():
    if not r.gate_G0:
        A("%-3s %-34s %4d %8s %7s %8s %9s %s"
          % (r.endpoint, r["name"][:34], r.n, "--", "--", "--", "--", "관문 실패"))
        continue
    A("%-3s %-34s %4d %+8.3f %7.3f %8.4f %9.4f %s"
      % (r.endpoint, r["name"][:34], r.n, r["mean"], r.sd, r.p_tost,
         r.p_tost_holm, "등가" if r.equivalent else "미달"))
A("=" * 86)
A("")
A("등가 성립 %d / %d   (판정은 Holm 보정 후 기준. 사전등록 §5)"
  % (int(R.equivalent.sum()), int(ok.sum())))
A("")
A("등가가 성립하는 최소 delta   ** 보정 전 기준 · 검정이 아닌 사후 서술량 **")
A("  (Holm 은 9개 지점을 함께 보정하므로 지점별 delta_min 에는 정의되지 않는다.")
A("   따라서 아래 값이 0.3 보다 작은데 판정이 '미달'인 경우가 있을 수 있다.)")
for _, r in R.iterrows():
    if r.gate_G0:
        A("  %-3s  delta_min = %-12s %s"
          % (r.endpoint,
             "%.3f 점" % r.delta_min if r.delta_min == r.delta_min else "5.0 초과",
             "" if r.equivalent else "<- 보정 전에는 0.3 에서 통과"
             if (r.delta_min == r.delta_min and r.delta_min < DELTA) else ""))
A("")
A("양측 검정과 나란히 (원고에 이미 실린 값)")
for _, r in R.iterrows():
    if r.gate_G0:
        A("  %-3s  양측 p = %.4f   TOST p = %.4f" % (r.endpoint, r.p_two_sided, r.p_tost_holm))

io.open(os.path.join(ROOT, "15차_등가성_결과.txt"), "w",
        encoding="utf-8").write("\n".join(o))
print("done ->", os.path.join(ROOT, "15차_등가성_결과.txt"))

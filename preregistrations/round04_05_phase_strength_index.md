<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 4-5 pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_위상강도지표_2026-08-11.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `4차/SoftGate_PA_실험.ipynb` cell 11 (code) — S_cyc 정의와 cut point 가 고정된 코드 셀, file mtime 2026-09-04 13:43
- `5차/S4P_논문Table6_재실행.ipynb` cell 2 (code) — 두 번째 그룹 축이 고정된 코드 셀, file mtime 2026-08-11 01:47

---

## From `4차/SoftGate_PA_실험.ipynb`, cell 11

```python
# @title S1-1. 1층 지표 (X 만 사용)
def _prep(X):
    """(N,L) -> 추세 제거 + z정규화. 진동이 없는 행은 버린다.
       논문 Table 6 의 Synthetic 입력은 말 그대로 linspace 라 여기서 전부 걸러진다."""
    X = np.asarray(X, np.float64)
    if X.ndim == 3:
        X = X[:, 0, :]
    L = X.shape[1]; tc = np.arange(L) - (L-1)/2.0
    slope = (X * tc).sum(1) / (tc**2).sum()
    X = X - slope[:, None]*tc[None, :] - X.mean(1, keepdims=True)
    sd = X.std(1); keep = sd > 1e-8
    return X[keep] / sd[keep][:, None], keep


def _pg(X):
    F = np.fft.rfft(X, axis=1)
    return (np.abs(F)**2 / X.shape[1])[:, 1:]        # DC 제외

def s_spec(X, w=W_NEIGH):
    P = _pg(X); m = P.shape[1]; j = P.argmax(1)
    lo, hi = np.clip(j-w, 0, m), np.clip(j+w+1, 0, m)
    num = np.array([P[i, lo[i]:hi[i]].sum() for i in range(len(P))])
    return float(np.mean(num / (P.sum(1) + 1e-12)))

def _fisher_p(g, m):
    """Fisher g 검정의 정확 p값. 백색잡음 귀무가설.
       Pr(g>z) = sum_k (-1)^(k-1) C(m,k) (1-kz)^(m-1)"""
    if g <= 0: return 1.0
    if g >= 1: return 1e-300
    tot = 0.0
    for k in range(1, min(int(1.0/g), 200) + 1):
        lc = special.gammaln(m+1) - special.gammaln(k+1) - special.gammaln(m-k+1)
        tot += (-1)**(k-1) * math.exp(lc + (m-1)*math.log(max(1-k*g, 1e-300)))
    return float(min(max(tot, 1e-300), 1.0))

def s_fisher(X):
    P = _pg(X); m = P.shape[1]
    g = P.max(1) / (P.sum(1) + 1e-12)
    return float(np.mean([-math.log10(_fisher_p(float(v), m)) for v in g]))

def s_ent(X):
    P = _pg(X); m = P.shape[1]
    p = P / (P.sum(1, keepdims=True) + 1e-12)
    return float(np.mean(1.0 + (p*np.log(p + 1e-300)).sum(1)/math.log(m)))

def s_harm(X, w=W_NEIGH, H=N_HARM_M):
    """기본 주파수 + 배음에 모인 전력 비율.

    창을 단순히 더하면 안 된다. f0 가 작으면 h=1,2,3 의 창이 겹쳐서 같은 bin 을
    여러 번 세게 되고 값이 1 을 넘는다 (첫 실행에서 GunPoint 2.921 이 나온 원인).
    bin 의 합집합으로 센다."""
    P = _pg(X); m = P.shape[1]
    f0 = P.argmax(1) + 1                              # 1-기반 주파수 번호
    out = np.empty(len(P))
    for i in range(len(P)):
        idx = set()
        for h in range(1, H+1):
            c = h*int(f0[i]) - 1                      # 0-기반 인덱스
            if c >= m:
                break
            idx.update(range(max(c-w, 0), min(c+w+1, m)))
        out[i] = P[i, sorted(idx)].sum()
    return float(np.mean(out / (P.sum(1) + 1e-12)))

def s_acf(X):
    L = X.shape[1]; tmin = max(2, L//ACF_MIN)
    F = np.fft.rfft(X, n=2*L, axis=1)
    r = np.fft.irfft(np.abs(F)**2, axis=1)[:, :L]
    return float(np.mean((r/(r[:, :1] + 1e-12))[:, tmin:].max(1)))

def s_logcyc(X):
    """log_cyc -- 관측창 안에 들어가는 사이클 수. 자유 파라미터 0개.

    다른 1층 지표는 전부 '파워가 한 주파수에 몰렸는가' 를 잰다. 그러면 느리고
    매끄러운 신호가 자동으로 만점이다: 아치 하나인 GunPoint 가 S_spec 0.96,
    20 사이클 엔진 진동인 FordA 가 0.53 이다. 지배 주파수의 인덱스를 세면
    그 혼동이 없다.

    표본별로 계산하므로 클래스 평균의 상쇄가 없고(FordA 는 평균이 신호의 98%
    를 지운다), |rfft| 는 순환 이동에 불변이므로 표본마다 시작 위상이 달라도
    흔들리지 않는다. 정의와 cut point 는 실행 전에 고정했다:
    사전등록_위상강도지표_2026-08-11.md
    """
    return float(np.mean(np.log2(_pg(X).argmax(1) + 1)))


def n_cycles(X):
    """사이클 수의 중앙값. log_cyc 를 사람이 읽을 수 있게 하는 보조값."""
    return float(np.median(_pg(X).argmax(1) + 1))


# UCR 127개에서 계산한 3분위. 해석하기 쉬운 2 / 4 사이클 로 잘라도
# 논문 13개의 배정은 완전히 동일하다 (사전등록 §3).
LOGCYC_CUT = (0.9846, 1.4479)          # = 1.98 / 2.73 사이클


def cyc_group(v):
    lo, hi = LOGCYC_CUT
    return "weak" if v < lo else ("moderate" if v < hi else "strong")


LAYER1 = {"S_spec": s_spec, "S_fisher": s_fisher, "S_ent": s_ent,
          "S_harm": s_harm, "S_acf": s_acf,
          "log_cyc": s_logcyc, "n_cyc": n_cycles}
BOUNDED = {"S_spec", "S_ent", "S_harm", "S_acf"}      # 정의상 [0,1]

def check_bounds(name, k, v):
    """범위를 벗어나면 크게 실패한다. s_harm 버그가 조용히 논문에 들어갈 뻔했다."""
    if k in BOUNDED and not (-1e-9 <= v <= 1 + 1e-9):
        raise ValueError(f"{name}: {k} = {v:.4f} -- 정의상 [0,1] 이어야 한다. "
                         f"지표 계산이 틀렸다.")

# 자체 검사 -- 알려진 신호에서 기대한 순서가 나오는가
_rng = np.random.RandomState(0); _t = np.arange(256)
_sine = np.sin(2*np.pi*8*_t/256 + _rng.uniform(0, 6.28, (50, 1)))
_low  = np.sin(2*np.pi*1*_t/256 + _rng.uniform(0, 6.28, (50, 1)))   # f0=1, 창 겹침
_wn   = _rng.randn(50, 256)
print(f"{'':14}" + "".join(f"{k:>9}" for k in LAYER1))
for _n, _X in [("정현파 f=8", _sine), ("정현파 f=1", _low), ("백색잡음", _wn)]:
    _Xp, _ = _prep(_X)
    _v = [f(_Xp) for f in LAYER1.values()]
    for _k, _vv in zip(LAYER1, _v):
        check_bounds(_n, _k, _vv)
    print(f"{_n:14}" + "".join(f"{x:9.3f}" for x in _v))
print("\n1층 지표 범위 검사 통과 (f0=1 에서도 S_harm <= 1)")
# log_cyc 는 정현파 f=8 에서 3.0, f=1 에서 0.0 이어야 한다 (log2 의 정의).
assert abs(s_logcyc(_prep(_sine)[0]) - 3.0) < 1e-6, "log_cyc 가 틀렸다"
assert abs(s_logcyc(_prep(_low)[0])) < 1e-6, "log_cyc 가 틀렸다"
print("log_cyc 자체 검사 통과 (f=8 -> 3.0, f=1 -> 0.0)")
```

## From `5차/S4P_논문Table6_재실행.ipynb`, cell 2

```python
# @title 2. 설정  ★ 여기 한 줄만 바꾸면 된다
SMOKE = True     # True: 15분 파이프라인 확인 / False: 본실행 2~3시간

# ---- 논문과 일치시켜야 하는 상수 (learnable_soft_gate_revised.tex §3.3) ----
PHASE_INIT_A, PHASE_INIT_B = 0.5, (0.5, 5.0)
ACT_LR_RATIO, ACT_GRAD_CLIP, GATE_WD = 0.1, 1.0, 0.0
LR, WD = 1e-3, 1e-4
VAL_FRAC, MIN_VAL, KFOLD = 0.2, 30, 5
EPOCHS, BATCH = 50, 64
SEEDS = [42, 123, 7, 2024, 31337, 8, 99, 555, 1234, 77]     # 6차 §5.5: 3 -> 10

# ---- 논문 Table 6 의 데이터셋과 그룹 ----
# 그룹 배정은 부록 tab:phase-full 그대로다. 결과보다 먼저 정해진 값이므로
# 여기서 다시 계산하지 않는다.
# Synthetic 은 뺐다: oracle 54.9% 인 학습 불가 과제라 순위에 잡음만 더한다
# (6차 §4.5 권장안 1). 따라서 phase-strong 은 n=4 다.
PAPER_GROUP = {
    "GunPoint": "weak", "Wafer": "weak", "ChlorineConcentration": "weak",
    "HandOutlines": "weak", "PhalangesOutlinesCorrect": "weak",
    "ECG5000": "moderate", "ECG200": "moderate", "TwoLeadECG": "moderate",
    "StarLightCurves": "moderate",
    "Earthquakes": "strong", "FordA": "strong", "FordB": "strong",
    "NonInvasiveFetalECGThorax1": "strong",
}
DATASETS = list(PAPER_GROUP)

# ---- 사전 등록된 두 번째 그룹 축 (사전등록_위상강도지표_2026-08-11.md) ----
# S_cyc = 표본별 log2(지배 주파수 인덱스) 의 평균 = 관측창 안의 사이클 수.
# 이 값과 cut point 는 이 노트북을 한 번도 돌리기 전에 확정되었다.
S_CYC = {
    "Earthquakes": 5.8457, "FordB": 4.4503, "FordA": 4.3412,
    "PhalangesOutlinesCorrect": 1.3029, "ECG5000": 1.0546,
    "NonInvasiveFetalECGThorax1": 1.0003, "ECG200": 0.7758,
    "TwoLeadECG": 0.5652, "Wafer": 0.4204, "StarLightCurves": 0.3230,
    "ChlorineConcentration": 0.0564, "HandOutlines": 0.0166, "GunPoint": 0.0000,
}
S_CYC_CUT = (0.9846, 1.4479)      # UCR 127개의 3분위 = 1.98 / 2.73 사이클

def cyc_group(d):
    v = S_CYC.get(d)
    if v is None: return "?"
    lo, hi = S_CYC_CUT
    return "weak" if v < lo else ("moderate" if v < hi else "strong")

ACTS8 = ["ReLU", "LeakyReLU", "ELU", "GELU", "SiLU", "Mish", "SinLU", "P-A"]

if SMOKE:
    EPOCHS, SEEDS = 5, [42]
    print("!! SMOKE 모드 -- 논문에 쓰면 안 되는 결과. 파이프라인만 확인한다.\n")

SUF = "_smoke" if SMOKE else ""
RESULT = f"{ROOT}/results/S4P_paper{SUF}.csv"

def set_seed(s):
    torch.manual_seed(s); torch.cuda.manual_seed_all(s); np.random.seed(s)
    torch.backends.cudnn.deterministic = True

print(f"데이터셋 {len(DATASETS)} × 활성화 {len(ACTS8)} × seed {len(SEEDS)}"
      f"  =  {len(DATASETS)*len(ACTS8)*len(SEEDS)}회")
print("저장 위치:", RESULT)
```

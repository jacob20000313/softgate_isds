<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 9 pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_9차_사전활성화지표_2026-08-13.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `9차/S10_사전활성화지표_S11_각도과제.ipynb` cell 0 (markdown) — 실행 전 헤더, file mtime 2026-08-13 20:18

---

## From `9차/S10_사전활성화지표_S11_각도과제.ipynb`, cell 0

```markdown
# 9차 — 사전활성화 교번 지수(S10)와 회전기계 각도 과제(S11)

사전 등록: `사전등록_9차_사전활성화지표_2026-08-13.md` (**실행 전 작성 완료**)

## 왜 도는가

8차가 남긴 상태는 이렇다.

| | 값 |
|---|---|
| UCR 123개에서 P-A − SiLU | +0.46 %p (p = 0.034) — **8개 중 6위**, 다섯에게 유의하게 짐 |
| 신호 주기성 `log_cyc` 와 이득의 상관 | ρ = **−0.103**, p = 0.257 — **예측력 없음** |
| 구성한 과제(라벨이 사전활성화에 주기 의존) | **+7.23 %p**, 학습의 몫 +1.31 (p_holm < 1e-6) |
| k 에 대한 반응 | **역U자**, k=7 에서 +20.11 %p 정점 |

**메커니즘은 실재하는데 그것을 켤 조건이 실제 데이터에서 언제 성립하는지 모른다.**

`log_cyc` 가 실패한 이유는 특정돼 있다 — 그것은 **관측 파형**의 주기성을 재지,
게이트가 실제로 보는 **사전활성화**의 주기성을 재지 않는다. 강하게 주기적인 신호도
진폭 같은 단조 특징으로 분류될 수 있고, 눈에 주기성이 없는 신호도 학습된 사영 뒤에는
라벨이 여러 번 뒤집힐 수 있다.

**S10 은 그 올바른 양을 직접 잰다.** 실패하면 (C)안이 약 1 GPU시간에 죽는다.
**S11 은 라벨 자체가 위상인 과제**(기어 맞물림 위상)에서 게이트가 쓸모 있는지 본다 --
S9 구성 과제의 조건을 물리 신호에서 실현한 것이다.

### κ 는 무엇을 재는가

표본별로, 헤드가 읽는 **시간 풀링된 사전활성화** 값에 대해 라벨이 몇 번 교번하는지를
센다. 부록 A 의 `log_cyc` 와 같은 구성(주기도의 DC 제외 최대 성분)이되, 대상이
원신호가 아니라 "사전활성화 구간별 라벨 곡선"이다. 라벨 치환 문턱을 넘지 못하면 0 이다.

```
단조 관계 -> 1     k 번 교번 -> 약 k     무관계 -> 0
```

노트북이 합성 데이터로 이 세 값을 **본실행 전에 assert 로 확인**한다.
사전등록 문서 §4 에 정의 수정 이력(부호 세기 -> 주기도, 위치 단위 -> 표본 단위,
S11 라벨 다중클래스 -> 이진)과 그 근거 수치가 있다.

## 사전 등록한 예측

| | 내용 | |
|---|---|---|
| **F0** | 라벨 치환 대조에서 `mean|kappa| < 0.5` | 관문 |
| **F0b** | S9 구성 과제에서 `Spearman(k, kappa) > 0` | **관문** |
| **F1** | **`Spearman(kappa, P-A − SiLU) > 0`, 양측 p < 0.05** | **1차 검정** |
| **F2** | κ 상위 3분의 1의 이득 > 하위 3분의 1 | 2차 |
| **F3** | `log_cyc` 와 `log n_train` 통제 편상관에서도 κ 가 양수 | 2차 |
| **H0** | `|FFT|` 만 쓰는 분류기가 우연 수준 | 관문 |
| **H1** | 위상 오라클이 90 % 이상 | 관문 |
| **G0** | S11 의 κ 가 UCR 90 분위보다 높음 | 관문 |
| **G1** | **`P-A > SiLU`, 양측 Wilcoxon p < 0.05** | **1차 검정** |
| **G2** | `P-A > SinLU` — 게이트 안이 밖보다 나음 | 2차 |
| **G3** | `P-A > ReLU, GELU, Mish` | 2차 |

F1 과 G1 은 사전 지정한 1차 종점이라 보정하지 않는다. 나머지는 가족 안에서 Holm 보정한다.

> **관문(F0·F0b·H0·H1·G0)이 실패하면 그 뒤 검정을 보고하지 않는다.**
> 6차 A5 에서 통제 과제의 난이도를 맞췄다고 믿었다가 판정 불가로 끝난 일이 있었다.
> 이번에는 **정답을 아는 과제에서 지표가 먼저 작동하는지**를 확인하고 넘어간다.

## 어떻게 돌리는가

1. `SMOKE = True` 로 **런타임 > 모두 실행** (약 10분)
2. 통과하면 `SMOKE = False` 로 바꾸고 다시 **모두 실행**

```
S10  약 369 run   1 ~ 2 GPU시간   (이득은 8차 결과를 그대로 쓴다)
S11  약 240 run   1 ~ 2 GPU시간
```

결과는 드라이브의 `softgate_pa/9차/` 에 차수별로 쌓인다.

```
9차/results/  S10_kappa.csv  S10_f0b.csv  S11_rotor.csv
9차/tables/   S10_kappa_gain.csv  S11_cells.csv
```

> UCR 캐시는 `softgate_pa/cache/` 에 차수 공유로 쌓여 있으므로 8차를 돈 뒤라면 빠르다.
> F1 은 8차의 `S8_ucr.csv` 를 읽어 쓴다. 첫 셀이 그 경로를 찍어주니 확인할 것.
> 중간에 끊겨도 다시 실행하면 끝난 조합은 건너뛴다.
```

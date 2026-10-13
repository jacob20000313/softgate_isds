<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 10 pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_10차_미완항목완결_2026-08-14.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `10차/S12_tabular_frozen_control.ipynb` cell 0 (markdown) — 실행 전 헤더 (S12), file mtime 2026-08-14 19:14
- `10차/S13_회전기계_S14_구조일반화_S15_S16_S17.ipynb` cell 0 (markdown) — 실행 전 헤더 (S13~S17), file mtime 2026-08-16 03:40

---

## From `10차/S12_tabular_frozen_control.ipynb`, cell 0

```markdown
# 10차-A — S12 tabular frozen-versus-learnable control

사전 등록: `사전등록_10차_미완항목완결_2026-08-14.md` (**실행 전 작성 완료**)

## 왜 도는가

원고 §3.3 이 스스로 지목한, tabular 에서 **아직 없는 가장 가치 있는 실험**이다.

현재 tabular 결론은 유보 상태다.

| | |
|---|---|
| SiLU 에서 정확히 출발한 게이트 | SiLU 와 분리되지 않음 (−0.015 / −0.244 / +0.018) |
| 초기 모양을 탐색한 게이트 | SiLU 보다 0.19 ~ 0.27 점 앞서나 유의하지 않음 |
| 원고의 판정 | *"두 프로토콜은 초기 모양 효과와 학습 효과를 구분하지 못한다"* |

시계열에서는 §5.6 이 이미 답했다 — **초기 모양 쪽**이었다
(학습 arm 91.84 vs 초기값 고정 arm 91.81, functional distance 0.00043).
같은 질문을 tabular 에서 답한다.

## 무엇을 죽이고 무엇을 살리는가

**죽이려는 것:** *"tabular 에서는 게이트가 학습돼서 좋아졌다"* 는 가능성
**살리려는 것:** *"좋은 초기 모양을 고른 것이다"* 라는 설명

다섯 arm 이 **한 번에 한 가지만** 다르다. 같은 split, 같은 schedule,
같은 budget, **같은 초기값**에서 출발한다.

```
arm 1  SiLU
arm 2  PolyGate 학습                      <- 기준
arm 3  PolyGate 를 arm 2 와 같은 초기값에 고정
arm 4  PolyGate 를 무작위 (a,b) 에 고정
arm 5  같은 예산으로 고정 게이트 모양만 탐색
```

## 예상되는 메커니즘 (쉬운 말)

게이트 파라미터는 채널당 2개인데 신경망 나머지는 수십만 개다.
**2개를 굳이 안 움직여도 나머지가 알아서 맞춰버린다.**
시계열에서 실제로 그랬고(게이트가 초기값에서 0.0004 만큼만 이동),
tabular 라고 다를 이유가 약하다.

## 사전 등록한 예측

| | 내용 | |
|---|---|---|
| **T0** | arm 2 와 arm 3 의 초기 `(a,b)` 가 수치적으로 동일 | **관문** |
| **T1** | **`arm2 − arm3 ≠ 0`, 양측 Wilcoxon p < 0.05 (n = 50)** | **1차 검정** |
| T2 | `arm2 > arm4` | 2차 |
| T3 | `arm2` vs `arm5` | 2차 |
| T4 | split 간 분산 < activation 간 분산 | 2차 |

**T1 은 양측이다.** 어느 방향이든 결론이 되므로 방향을 미리 걸지 않는다.
T2 ~ T4 는 가족 안에서 Holm 보정한다.

## split 반복을 여기에 흡수한다

기존 tabular 프로토콜은 단일 split 이다. S12 는 **층화 split 3개 x seed 3개**로
돈다. 실행 수는 `5 seed x 단일 split` 과 같으면서 split 분산을 함께 분리한다.
6차 피드백 §5.5(split 반복)를 위해 따로 예산을 쓰지 않는다.

## 어떻게 돌리는가

1. `SMOKE = True` 로 **런타임 > 모두 실행** (약 10분)
2. 통과하면 `SMOKE = False` 로 바꾸고 다시 **모두 실행**

```
50 dataset x 5 arm x 3 split x 3 seed = 2,250 run   약 4 ~ 6 GPU시간
```

> 결과는 드라이브의 `softgate_pa/10차/` 에 쌓인다. 중간에 끊겨도 다시 실행하면
> 끝난 조합을 건너뛴다. OpenML 원본은 `softgate_pa/cache_tab/` 에 공유로 쌓인다.
```

## From `10차/S13_회전기계_S14_구조일반화_S15_S16_S17.ipynb`, cell 0

```markdown
# 10차-B — S13 회전기계 · S14 구조 일반화 · S15 · S16 · S17

사전 등록: `사전등록_10차_미완항목완결_2026-08-14.md` (**실행 전 작성 완료**)

## 왜 도는가

9차로 논문의 주장은 확정되었다. 이 노트북은 **새 주장을 만들지 않는다.**
교수님 피드백 1~6차 중 아직 닫히지 않은 항목과, 원고가 스스로 지목한 미완 실험을 닫는다.

| 실험 | 닫는 항목 | 1차 검정 |
|---|---|---|
| **S13** 회전기계 난이도 상향 + κ | 6차 §5.6 · 9차의 "모사라서 그런 것 아니냐" | **M1** |
| **S14** 구조 일반화 재실행 | 6차 §4.5 · Table 7 출처 추적 불가 | **B1** |
| **S15** joint gate 를 시계열에서 | 6차 §5.4 cross-domain gap | 없음 |
| **S16** weight decay ablation | 4차 §9.5 | 없음 |
| **S17** 성공/실패 게이트 모양 | 4차 §11.7 | 없음 |

## S13 — 무엇을 죽이고 무엇을 살리는가

9차는 **모사 신호**에서 *"라벨이 위상이어도 학습 후엔 조건이 사라진다"* 를 보였다.
남은 반론 하나가 **"모사라서 그런 것 아니냐"** 다. 실측으로 그 여지를 닫는다.

**난이도를 올리는 방법으로 창 길이 축소를 골랐다.**

| 방법 | 채택 | 이유 |
|---|---|---|
| **창 길이 축소** | **주축** | 창이 짧으면 주파수 분해능이 나빠져 **진폭·포락선 특징이 먼저 무너지고** 한 주기 안의 위상이 상대적으로 살아남는다. 과제를 게이트가 노리는 조건 쪽으로 미는 유일한 방법이다. 9차 S11 이 `L=256` 이었으므로 κ 를 같은 창에서 비교할 수 있다 |
| cross-load split | 부축 | 회전기계 분야의 표준 시험이라 외적 타당성을 준다. 다만 cross-load 실패는 도메인 시프트 문제이지 위상 문제가 아니다 |
| 가산 잡음 | **버림** | 잡음은 위상 정보를 진폭 정보와 **함께** 파괴한다. 난이도만 올리고 과제 성질은 그대로다. 6차 A5 의 warped 통제와 같은 함정 |

**κ 는 관문이 아니라 결과다.** 9차 S11 은 조건을 만들어 넣은 과제였으므로 κ 가 관문이었다.
여기서는 *"실제 데이터에 조건이 있는가"* 자체가 질문이므로 κ 를 1차 검정으로 둔다.
이 구분을 **지금** 명시한다 — 결과를 보고 관문/결과를 바꾸지 않기 위해서다.

| | 내용 | |
|---|---|---|
| **M0** | Stage 0 에서 채택 셀이 데이터셋마다 1개 이상 | **관문** |
| **M1** | **채택 셀의 κ 가 UCR 90 분위(0.99)보다 낮다** | **1차 검정** |
| M2 | `P-A > SiLU` | 2차 |
| M3 | `P-A > SinLU, ReLU, GELU, Mish` | 2차 |

M2·M3 는 M1 의 결과와 무관하게 보고한다. **M0 만 관문이다.**

## S14 — Table 7 을 대체한다

현재 Table 7 은 (a) 누출 프로토콜, (b) seed 3개, (c) **저장 데이터로 재현 불가**다.
UCR 20개에서 5개를 뽑는 **15,504개 조합 어디에서도** 하단 블록이 나오지 않는다.
숫자의 출처를 댈 수 없는 표는 실을 수 없다.

**backbone 5종 x 20개** 대신 **3종 x 40개**로 재배분한다. 비용이 비슷한데 데이터셋이
2배라 backbone 별 순위에 검정을 붙일 수 있다.

| | 내용 | |
|---|---|---|
| **B0** | 세 backbone 모두 40개 중 35개 이상 학습 성공 | **관문** |
| **B1** | **P-A 의 데이터셋별 순위가 backbone 에 따라 다르다** (Friedman) | **1차 검정** |
| B2 | P-A 순위가 Transformer 보다 convolutional 두 종에서 낮다(=좋다) | 2차 |
| B3 | 각 backbone 안에서 P-A vs SiLU | 2차 |

**B1 이 실패하면 Discussion 의 `Why convolutional backbones benefit more` 문단을 삭제한다.**
가설을 살릴 다른 축을 사후에 찾지 않는다.

## 어떻게 돌리는가

1. `SMOKE = True` 로 **런타임 > 모두 실행** (약 15분)
2. 통과하면 `SMOKE = False` 로 바꾸고 다시 **모두 실행**

```
S13   약 450 run    8 ~ 12 GPU시간
S14   4,800 run    45 ~ 65 GPU시간   <- 대부분의 시간
S15     200 run     2 GPU시간
S16     100 run     1 GPU시간
S17       6 run     0.3 GPU시간 (저장 checkpoint 가 없어 짧게 재학습한다)
```

> S14 가 가장 비싸므로 마지막에 둔다. 중간에 끊겨도 다시 실행하면 끝난 조합을 건너뛴다.
> **S13 만 끝나도 9차 결론이 실측으로 확장된다.**
```

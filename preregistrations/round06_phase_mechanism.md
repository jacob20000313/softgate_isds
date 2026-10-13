<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 6 pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_6차_위상메커니즘_2026-08-11.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `6차/S6_위상메커니즘_실험.ipynb` cell 0 (markdown) — 실행 전 헤더, file mtime 2026-08-11 17:33

---

## From `6차/S6_위상메커니즘_실험.ipynb`, cell 0

```markdown
# 6차 실험 — 위상 메커니즘 검증

사전 등록: `사전등록_6차_위상메커니즘_2026-08-11.md` (**실행 전 작성 완료**)

## 왜 도는가

S4P 본실행에서 사전 등록한 예측 세 개가 모두 빗나갔고, P3 는 **방향이 반대로** 나왔다.

| | weak → strong (P-A 평균순위) | 차이 |
|---|---|---|
| 논문 정성 배정 | 3.80 → 6.00 | **−2.20** |
| S_cyc 배정 | 4.50 → 7.67 | **−3.17** |

```
Spearman(log_cyc, P-A − SiLU) = −0.582   p = 0.037   n = 13
```

주기성은 P-A 이득의 **유의한 음의 예측자**다. 남은 질문은 두 개다.

- **Stage A** — 이론이 이득을 *예측하는* 통제된 설정에서는 메커니즘이 작동하는가?
- **Stage B** — UCR 의 음의 상관은 **게이트의 주기항 때문인가?**

> 지표를 정성 분류에 맞추는 갈래는 실험하지 않는다. 그 지표의 그룹 배정은 정의상
> 논문의 `group` 열이고, 그 결과는 이미 −2.20 으로 측정되었다. 두 끝점이 모두
> 음수라 중간에 양수 지점이 없다.

## Stage A — 위상 전용 통제 과제

`X ~ U(-1,1)²`, `y = 1[s(X) > 0]`, 잡음 없음.

| 모드 | s(X) | 역할 |
|---|---|---|
| `linear` | `x1 + x2` | 음성 대조 1 |
| `periodic` | `sin(k·x1) + sin(k·x2)` | 본 조건 |
| `warped` | `sin(k·g(x1)) + sin(k·g(x2))`, `g(x)=(x+2x³)/3` | **음성 대조 2 (관문)** |

`g` 는 [-1,1] 위의 단조 전단사다. 따라서 **`warped` 의 결정 영역 개수는 `periodic`
과 정확히 같고, 달라지는 것은 간격뿐** — 주기성만 파괴된다. `linear` 는 쉬워서
천장 효과로 통과할 수 있으므로 `warped` 가 진짜 관문이다.

## Stage B — 초기화 스윕과 간섭 검증

`a = 0` 에서 P-A 는 **정확히 SiLU** 다 (아래 셀이 `allclose` 로 검사한다).
그러므로 a 를 줄이는 것은 주기항만 제거하는 깨끗한 개입이다. 주기성이 강한
데이터셋일수록 a 를 키울 때 손해가 커야 한다 — `ρ = −0.582` 에 대한 직접 검정.
동시에 4차 §9.3(phase gate 초기화 ablation)을 갚는다.

## 사전 등록한 예측

**판정 순서를 고정한다. 관문이 막히면 뒤를 읽지 않는다.**

| | 내용 | 실패하면 |
|---|---|---|
| **A5** | `gain(periodic) > gain(warped)` (같은 k) | ← **관문.** 원인이 주기성이 아니라 복잡도 |
| **A4** | `linear` 에서 이득 ≈ 0 | 음성 대조 1 실패 |
| **A1** | `P-A − SiLU > 0`, W 가 작을수록 커진다 | 귀납 편향 주장 성립 안 함 |
| **A3** | 이득이 주파수 k 와 함께 커진다 | 주기성과 무관 |
| **A2** | `P-A − P-A_frozen > 0` | 6차 §5.1 의 질문. 학습이 기여 못 함 |
| **B0** | `acc(a=0)` == S4P 의 SiLU (±0.5%p) | ← **관문.** 구현 불일치 |
| **B1** | `Spearman(log_cyc, acc(a=.5)−acc(a=0)) < 0` | 음의 상관은 주기항 탓이 아니다 |
| **B3** | `Spearman(log_cyc, 최적 b) < 0` | 간섭 가설 기각 |

## 어떻게 돌리는가

1. `SMOKE = True` 로 두고 **런타임 > 모두 실행** (약 10분). 파이프라인 확인용.
2. 통과하면 `SMOKE = False` 로 바꾸고 다시 **모두 실행** (약 3~4시간).

중간에 끊겨도 그대로 다시 실행하면 끝난 조합은 건너뛰고 이어서 돈다.
SMOKE 결과는 `_smoke` 가 붙은 별도 파일로 나가므로 본실행을 오염시키지 않는다.
```

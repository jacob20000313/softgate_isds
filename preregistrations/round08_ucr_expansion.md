<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 8 pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_8차_UCR확장_2026-08-12.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `8차/S8_UCR확장_S9_주파수반응.ipynb` cell 0 (markdown) — 실행 전 헤더, file mtime 2026-08-12 01:33

---

## From `8차/S8_UCR확장_S9_주파수반응.ipynb`, cell 0

```markdown
# 8차 — UCR 확장(S8)과 주파수-반응 확장(S9)

사전 등록: `사전등록_8차_UCR확장_2026-08-12.md` (**실행 전 작성 완료**)

## 왜 도는가

S4P·S6·S7 을 마친 시점에서 P-A 대 SiLU 는 이렇다.

| | 값 |
|---|---|
| P-A − SiLU (UCR 13) | **+0.413 %p**, 8/13 승, Wilcoxon **p = 0.110** |
| 효과 크기 | **dz = 0.606** (중간) |
| 13개에서의 검정력 | **약 36 %** |
| 80 % 검정력에 필요한 수 | **22 ~ 24개** |

**지금 있는 것은 "효과 없음"이 아니라 "검정력 부족"이다.** 13개로는 이 크기의 효과를
세 번 중 두 번 놓친다. 데이터셋을 늘리면 어느 쪽이든 답이 난다 — 그리고 그 답이
논문의 방향을 정한다.

S9 는 별개 문제를 푼다. 6차 Stage A 의 주파수-반응은 `ρ = +0.800` 으로 방향이
예측대로였으나 k 가 4개뿐이라 `p = 0.20` 이었다. 같은 6차의 A5(위상 고유성) 대조는
**난이도를 맞추지 못해 판정 불가**로 끝났다(warped 가 periodic 보다 평균 3.90 %p 쉬웠다).
그래서 주기성 의존은 periodic 계열 안에서 k 를 늘려 직접 재야 한다.

## S8 — 대상 집합은 결과를 보기 전에 정해져 있다

1차 실험에서 적재에 성공한 UCR 단변량 **123개**가 후보다. 그중 노트북이 기계적으로
**고정 길이 · 결측 없음 · 클래스 2개 이상**만 남긴다. 배제 목록과 사유를 결과와 함께
출력한다. **성능을 본 뒤에 데이터셋을 넣거나 빼지 않는다.**

seed 는 5개다. 추론 단위가 데이터셋이므로 같은 예산이면 시드보다 데이터셋을 늘리는
쪽이 검정력에 유리하다. 중복되는 13개에서 S4P(10시드) 값과 대조해 일관성을 본다.

## 사전 등록한 예측

| | 내용 | |
|---|---|---|
| **D0** | 중복 13개에서 S4P 와 일치 (\|차이\| < 0.5 %p) | 관문 |
| **D1** | **`P-A > SiLU`, 양측 Wilcoxon p < 0.05** | **1차 검정** |
| **D2** | Friedman 유의 + Holm 후 P-A 가 SiLU 와 분리 | 2차 |
| **D3** | `Spearman(log_cyc, P-A − SiLU) < 0` 이 n≈120 에서도 유지 | 2차 |
| **E0** | 병합 후 측정 가능한 k 가 6개 이상 | 관문 |
| **E1** | **`Spearman(k, P-A − SiLU) > 0`, p < 0.05** | **1차 검정** |
| **E2** | `Spearman(k, 학습의 몫) > 0` | 2차 |

D1 과 E1 은 사전 지정한 1차 종점이라 보정하지 않는다. D2·D3·E2 는 2차이며 Holm 보정한다.

## 어떻게 돌리는가

1. `SMOKE = True` 로 **런타임 > 모두 실행** (약 10분)
2. 통과하면 `SMOKE = False` 로 바꾸고 다시 **모두 실행**

```
S8  약 4,800 run   8 ~ 15 GPU시간
S9  약 1,080 run   약 3 GPU시간
```

> **첫 실행은 UCR 다운로드로 느리다.** 캐시는 `softgate_pa/cache/` 에 차수 공유로
> 쌓이므로 두 번째부터는 빠르다. 중간에 끊겨도 다시 실행하면 끝난 조합은 건너뛴다.
```

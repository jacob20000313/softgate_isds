<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 7 pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_9_2_파라미터공유_2026-08-11.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `7차/S7_파라미터공유_실험.ipynb` cell 0 (markdown) — 실행 전 헤더, file mtime 2026-08-11 17:43

---

## From `7차/S7_파라미터공유_실험.ipynb`, cell 0

```markdown
# 4차 §9.2 — 파라미터 공유 ablation

사전 등록: `사전등록_9_2_파라미터공유_2026-08-11.md` (**실행 전 작성 완료**)

## 무엇을 묻는가

S4P 에서 위상 해석이 무너졌다 (`Spearman(log_cyc, P-A − SiLU) = −0.582`, `p = 0.037`,
방향이 가설과 **반대**). S3-B 는 이득의 95% 가 초기 게이트 모양이고 학습의 몫은
5% (`p = 0.6875`) 라고 말한다. 그러면 **이득의 출처가 무엇인가** 가 남는다.

유력한 후보는 `b` 를 채널마다 `linspace(0.5, 5.0)` 로 흩뿌리는 것이 만드는
**채널 간 게이트 모양의 다양성**이다. 실제로 채널의 56~59% 가 비단조 영역
(`|ab| > 1`)에 들어간다. 이것은 **위상과 무관한 설명**이고, 참이라면 논문에
위상 얘기 없이도 성립하는 기여가 생긴다.

## 왜 §9.2 의 세 단계만으로는 부족한가

4차 §9.2 는 global / per-layer / per-channel 을 요청했다. 그런데 이 셋만으로는
**파라미터 세분성**과 **초기값 다양성**이 섞인다 — per-channel 은 둘 다 갖는다.
그래서 네 번째 팔 `chan_same` 을 넣는다.

| 팔 | 파라미터 | 초기 `b` | 게이트 스칼라 수 |
|---|---|---|---|
| `silu` | 없음 | — | 0 |
| `global` | 네트워크당 1쌍 | 2.75 | 2 |
| `layer` | 층당 1쌍 | 2.75 | 6 |
| `chan_same` | 채널당 1쌍 | 2.75 (전부 동일) | 640 |
| `chan_div` | 채널당 1쌍 | `linspace(0.5, 5.0)` | 640 |

- **`chan_div` vs `chan_same`** — 파라미터 수가 **같다.** 차이는 초기 다양성뿐이다.
- **`chan_same` vs `layer` vs `global`** — 다양성이 **없다.** 차이는 세분성뿐이다.

`b = 2.75` 는 `linspace(0.5, 5.0)` 의 산술평균이다. 게이트가 `b` 에 비선형이므로
"평균 모양"과 같지는 않다 — 본문에 그대로 적는다.

## 사전 등록한 예측

| | 내용 | 뜻 |
|---|---|---|
| **C0** | `chan_div` 가 S4P 의 P-A 와 일치 (±0.5%p) | ← **관문.** 어긋나면 구현 불일치 |
| **C1** | `chan_div > chan_same` | ← **핵심.** 이득의 원천은 초기 다양성 |
| **C2** | `chan_same ≈ layer ≈ global` | 다양성 없이 세분성만으로는 이득 없음 |
| **C3** | `chan_div > silu`, 크기가 S4P 의 `+0.413%p` 와 비슷 | 재현 확인 |

판정 순서를 **C0 → C1 → C2 → C3** 으로 고정한다. `chan_div` 가 져도 그대로 보고한다.

## 어떻게 돌리는가

1. `SMOKE = True` 로 두고 **런타임 > 모두 실행** (약 3분).
2. 통과하면 `SMOKE = False` 로 바꾸고 다시 **모두 실행** (약 40분).

> **결과는 차수별 폴더로 나간다** — `softgate_pa/7차/results/S7_share.csv`.
> UCR 캐시(`softgate_pa/cache/`)만 차수 사이에 공유하므로 데이터를 다시 받지 않는다.
> 폴더를 나누기 전에 평면 구조(`softgate_pa/results/`)에서 돌린 결과가 있으면
> 1번 셀이 자동으로 이어받으니, 이미 돈 조합을 다시 돌지 않는다.
>
> GPU 는 하나이므로 S6 이 끝난 뒤에 돌리거나 별도 런타임에서 돌릴 것.

중간에 끊겨도 다시 실행하면 끝난 조합은 건너뛴다.
```

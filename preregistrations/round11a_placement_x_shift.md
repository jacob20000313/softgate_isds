<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 11A pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_11차_통합지점x분포시프트_2026-08-15.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `11차/S18_통합지점x시프트_S19_CWRU부하사다리.ipynb` cell 0 (markdown) — 실행 전 헤더, file mtime 2026-08-15 18:24

---

## From `11차/S18_통합지점x시프트_S19_CWRU부하사다리.ipynb`, cell 0

```markdown
# 11차 — 통합 지점 x 분포 시프트

사전등록: `사전등록_11차_통합지점x분포시프트_2026-08-15.md`

논문이 스스로 "아직 실행하지 않았다" 고 적어둔 인과 검정이다. 10차 S13 에서
사인을 게이트 **밖**에 둔 SinLU 와 **안**에 둔 P-A 의 차이가 같은 부하에서는 0.375 점,
부하가 바뀌면 8.750 점이었다 (23 배). 그런데 그 둘은 통합 지점 말고 초기값도 달랐다.
**여기서는 초기값을 맞추고 통합 지점만 바꾼다.**

## 팔 6개

| | 형태 | 무엇이 다른가 |
|---|---|---|
| `G1_SiLU` | `x·σ(x)` | 기준 |
| `G2_inside` | `x·σ(x + a·sin(bx))` | 사인이 **전이 안** (= P-A) |
| `G3_outside` | `(x + a·sin(bx))·σ(x)` | 사인이 **신호 경로**. G2 와 `(a,b)` 초기값 동일 |
| `G4_shift` | `x·σ(x + c)` | 전이는 학습되지만 입력에 따라 흔들리지 않는다 |
| `G5_SinLU` | SinLU (`a=b=1`) | 기존 표와 잇는 앵커 |
| `G6_ELU` | ELU | 비게이트 앵커 |

**G4 가 두 설명을 가른다.** "사인이 전이 안에 있는 것" 이 문제면 G4 는 견디고,
"전이가 학습되는 것" 자체가 문제면 G4 도 같이 무너진다.

## 실행 순서

```
셀 1~6  준비 (게이트 자체 검사가 P0a·P0b 관문이다)
셀 7~8  S19  CWRU 부하 사다리   ~4시간    ← 먼저. 싸고 실측이다
셀 9~10 S18  UCR 123 합성 시프트 ~35시간
셀 11   요약
```

**먼저 `SMOKE = True` 로 파이프라인을 확인하고 `False` 로 본실행한다.**

> S19 는 `cache/mech_CWRU.npz` 의 `cond` 가 4종이어야 돌아간다.
> 1종으로 나오면 10차의 `S13_회전기계_캐시변환.ipynb` 를 먼저 다시 돌릴 것.
```

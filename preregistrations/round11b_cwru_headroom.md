<!-- TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT -->
# Round 11B pre-registration record (transcribed)

**This file is a verbatim transcription, not a standalone pre-registration
document.** For this round the registered predictions were written into the
experiment notebook itself and no separate document was kept. The notebook
header names a filename (`사전등록_11차B_S20_CWRU헤드룸사다리_2026-08-15.md`); no such file exists, and the evidence is
that none was ever created (see `README.md`, "What supports the ordering").

Nothing below has been edited, reordered, or added to. The source notebooks are
in `notebooks/` and can be diffed against this file.

Source:
- `11차/S20_CWRU헤드룸사다리.ipynb` cell 0 (markdown) — 실행 전 헤더, file mtime 2026-08-15 22:38

---

## From `11차/S20_CWRU헤드룸사다리.ipynb`, cell 0

```markdown
# 11차-B (S20) — CWRU 헤드룸 사다리 · 두 시프트의 분리

사전등록: `사전등록_11차B_S20_CWRU헤드룸사다리_2026-08-15.md`

11차가 두 개의 답을 냈고 둘이 반대다.

```
S18  UCR 123 · 입력 스케일 γ    ->  사인이 안에 있는 편이 낫다
S19  CWRU · 부하 전이           ->  사인이 밖에 있는 편이 낫다
```

두 실험은 **데이터셋과 시프트 종류가 함께** 다르다. 교락되어 있다.
게다가 S19 는 70셀 중 40셀이 모든 팔 100 % 라 사실상 두 fold 가 만든 값이었다.

**S20 은 같은 CWRU 에 두 시프트를 모두 걸고, 창 길이를 훑어 측정 여지가 있는
셀만 채택한다.** γ 는 평가 시점 변환이라 추가 학습 비용이 없다.

```
              γ=1.0        γ=2.0
  sev 0     무시프트      스케일 시프트만
  sev 1,2   부하 시프트   부하 + 스케일
```

## 관문과 검정

| | 내용 |
|---|---|
| **Q0a** | P0a·P0b — 11차와 동일한 자체 검사 (셀 4) |
| **Q0b** | 채택 셀이 `sev=0` 에 1개 이상, `sev>=1` 에 1개 이상 |
| **Q1** | **1차.** `Δ_load > 0` 이면서 `Δ_scale < 0` (교집합-합집합 검정) |
| Q2 | `γ=1` 에서 `(G3−G2)` 가 심각도에 따라 커지는가 (Page) |
| Q3 | `sev=0` 에서 `(G3−G2)` 가 γ 에 따라 작아지는가 (Page) |

## 실행 순서

```
셀 1~6   준비 (셀 4 가 Q0a 관문)
셀 7     Stage 0  헤드룸 훑기   105 회
셀 8     Stage 1  팔 6종        240~360 회
셀 9     분석
셀 10    요약
```

**11차 S19 를 덮어쓰지 않는다.** 결과 파일 이름이 다르다 (`S20_*`).
```

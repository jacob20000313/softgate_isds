# Pre-registration records

Records for the thirty-seven endpoints reported in Table 14 of *What Does
Gate-Transition Learning Contribute? Separating Initial-Shape and Learning
Effects in Learnable Activation Functions*.

The records take **two different forms**, and we describe both rather than
presenting them as uniform.

| Form | Rounds | Files |
|---|---|---|
| Standalone document, written before the notebook was built | 12–16 | `round12_*.md` … `round16_*.md` |
| Registered predictions written into the experiment notebook itself | 4–11 | `round04_05_*.md` … `round11b_*.md` |

Files of the second kind carry a `TRANSCRIPTION, NOT AN ORIGINAL DOCUMENT`
banner. They are verbatim copies of notebook cells, with a provenance header
added and nothing else changed; the notebooks are in `../notebooks/` and can be
diffed against them.

For rounds 6–11 the notebook header names a separate pre-registration file
(for example `사전등록_8차_UCR확장_2026-08-12.md`). **No such file exists.** The
evidence is that none was ever created rather than that one was lost: no
Markdown file of any kind from that period survives anywhere, and the practice
of writing a separate document began at round 12, whose document was saved
seven minutes before its notebook. We say this plainly instead of leaving the
filenames to imply documents we cannot produce.

## What supports the ordering

Each experiment notebook from round 5 onward contains **no stored cell outputs**.
These are the sources uploaded to Colab, not copies downloaded after execution,
and the registered predictions sit in their first cell. So a notebook whose file
timestamp precedes its first result file is a notebook whose predictions existed
before the numbers did.

| Round | Standalone doc | Notebook (no outputs) | First result | Gap |
|---|---|---|---|---|
| 5  | –           | 08-11 01:47 | 08-11 15:53 | +14.1 h |
| 6  | –           | 08-11 17:33 | 08-12 00:59 | +7.4 h |
| 7  | –           | 08-11 17:43 | 08-11 19:31 | +1.8 h |
| 8  | –           | 08-12 01:33 | 08-13 15:51 | +38.3 h |
| 9  | –           | 08-13 20:18 | 08-13 21:49 | +1.5 h |
| 10 | –           | 08-14 19:14 | 08-15 17:56 | +22.7 h |
| 11 | –           | 08-15 18:24 | 08-16 00:18 | +5.9 h |
| 12 | 08-16 05:36 | 08-16 05:43 | 08-16 18:47 | +13.1 h |
| 13 | 08-16 06:02 | 08-16 06:07 | 08-16 18:27 | +12.3 h |
| 14 | 08-16 18:51 | 08-16 18:54 | 08-16 20:56 | +2.0 h |
| 16 | 08-24 01:35 | 08-24 01:59 | 08-24 16:11 | +14.2 h |

All timestamps are 2026. Per-file times and SHA-256 digests for 132 files are in
`evidence_manifest.csv`; its paths are relative to `../notebooks/`.

The ordering holds without exception from round 5 to round 16 — including every
round that *does* have a standalone document. Rounds 6–11 and rounds 12–16
therefore rest on the same evidence; what differs is only whether a second copy
of the predictions was filed separately.

**Round 4 is the exception.** Its notebook retains outputs and was saved after
its results (the pre-edit timestamp, 08-11 01:35, is preserved in
`../notebooks/4차/SoftGate_PA_실험.ipynb.bak`; the working copy was edited on 2026-09-04 to
correct a broken effect-size cell whose output the paper never used). Round 4
predates the pre-registration discipline. What the paper takes from it is the
definition of the signal-periodicity index, and the test that uses that index
was run in round 8.

## What this evidence does not do

File timestamps are local records and are forgeable in principle. Their weight
here comes from being consistent across twelve rounds, not from being
independently attested. **This is not a third-party timestamp**, and the DOI
attached to this archive certifies only that nothing has changed since the
archive was deposited — it does not reach backwards.

We state this because the paper's claim is that we kept the predictions we
registered, and the support for that claim is Table 14 itself: twenty-six of
thirty-seven registered predictions failed, two came out with their signs
reversed, and three of the failures were errors in our own specifications. Those
are reported against us. A record that overstated its own provenance would sit
badly beside them.

## Which round produced which endpoints

| Round | Experiments | Table 14 group |
|---|---|---|
| 4  | S1–S4: five-arm control on six UCR datasets, 13-dataset benchmark | What the learning contributes |
| 5  | S4P: re-run under the corrected protocol | — |
| 6  | S6: constructed phase-only task, frequency response | Where the gate applies |
| 7  | S7: parameter-sharing ablation | — |
| 8  | S8: 123-dataset UCR archive; S9: frequency sweep | Where the gate applies; Whether the beneficiaries can be identified |
| 9  | S10: pre-activation alternation index; S11: gear-mesh task | Whether the beneficiaries can be identified |
| 10 | S12: tabular frozen control; S13–S17: rotating machinery, backbones | What the learning contributes; Where the gate applies |
| 11 | S18: placement × input-scale shift; S19/S20: CWRU ladders | Where the basis enters the gate |
| 12 | S21/S22: PReLU and Swish-β under the same five-arm design | Whether the null holds outside this framework |
| 13 | S23: depth ladder, layer-wise index | Where the condition is lost |
| 14 | S24: frozen vs trained on two backbones, 40 datasets | Whether the null depends on the backbone |
| 15 | S25: equivalence tests (TOST) | re-analysis; no new rows |
| 16 | S26: initialization grid | Which initial gate shape |

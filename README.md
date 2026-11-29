# softgate_isds

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24643458.svg)](https://doi.org/10.5281/zenodo.24643458)

Code, per-run results, and pre-specification records for the manuscript
*Learning or Initial Shape? Separating the Sources of Gain in Learnable
Activation Functions*.

The experiments were first written up as one combined manuscript (*What Does
Gate-Transition Learning Contribute? …*), which was later split in two. This
repository supports the first paper. Rounds whose results belong to a companion
study (where a periodic term should act, distribution shift) are kept here
unchanged, because the record of every round is part of the evidence.

| Path | Contents |
|---|---|
| `paper1/` | Scripts, figures and tables of the paper: `make_fig_contrasts.py` rebuilds every trained-versus-frozen contrast from the per-run results in `notebooks/` and writes the 95% dataset-bootstrap intervals (`contrast_intervals.csv`), the per-dataset differences (`per_dataset_contrasts.csv`) and Fig. 4; `make_fig_decomp.py` draws Fig. 1; `recompute_openml50.py` recomputes the numbers of the 50-dataset OpenML benchmark (Supplementary Section S7 and the two benchmark figures of Section 5.1) from `openml50/` and checks each against the paper. |
| `preregistrations/` | The dated internal records written before the runs, how each was kept, and `evidence_manifest.csv` (file times and SHA-256 digests). They list thirty-seven endpoints of the combined manuscript (its Table 14); the endpoints that concern the paper are in its Supplementary Section S6. Start with its `README.md`. |
| `notebooks/<N>차/` | One folder per experimental round (`N차` = round *N*), copied without edits: the Colab notebooks, per-run results (`results/`), aggregate tables (`tables/`), figures (`figs/`), and for rounds 12–16 the standalone record and the run log. |
| `openml50/` | The 50-dataset OpenML benchmark (Supplementary Section S7), run by a co-author and copied from their output folders without edits: per-run results and gate parameters under the tuned-initialization protocol (`openml50_learned_init_hpo/combined_analysis/paper_ready/`) with the analysis tables the paper reports (`openml50_learned_init_hpo/combined_analysis_fast/`), the runs and analysis of the protocol that starts every gate at SiLU (`openml50_fast3day/analysis/`), and the loader manifest (`data_prepare/`). `openml50_datasets.csv` maps each dataset to its OpenML `data_id`. The `run_dir` and `source_path` fields hold the co-author's Google Drive paths. |
| `figures/` | Figure files and scripts of the combined manuscript. |

"Registered" and "registration" in the folder names and notebooks mean these
dated internal records; they are not entries in a third-party registry, and the
paper calls the endpoints *pre-specified*.

Folder names, file names, and notebook comments are partly in Korean.
Experiment IDs `S1`–`S30` below are the IDs used inside the notebooks and result
files; they are not the section numbers of the supplement.

## Rounds

| Round | Notebook | Experiments | Status |
|---|---|---|---|
| 2 | `1D_CNN_time_series_data*.ipynb` | early 1D-CNN time-series runs | exploratory, before registration; notebooks keep their outputs |
| 3 | `experiment_architecture.ipynb` | early architecture runs on vibration data | exploratory, before registration; notebook keeps its outputs |
| 4 | `SoftGate_PA_실험.ipynb` | S1–S4: five-arm control on six UCR datasets, 13-dataset benchmark | predictions in the notebook; saved after its results (see `preregistrations/README.md`) |
| 5 | `S4P_논문Table6_재실행.ipynb` | S4P | registered in the notebook |
| 6 | `S6_위상메커니즘_실험.ipynb` | S6: constructed phase-only task | registered in the notebook |
| 7 | `S7_파라미터공유_실험.ipynb` | S7: parameter sharing | registered in the notebook |
| 8 | `S8_UCR확장_S9_주파수반응.ipynb` | S8: 123-dataset UCR archive; S9: frequency response | registered in the notebook |
| 9 | `S10_사전활성화지표_S11_각도과제.ipynb` | S10: pre-activation alternation index; S11: gear-mesh task | registered in the notebook |
| 10 | `S12_tabular_frozen_control.ipynb`, `S13_회전기계_S14_구조일반화_S15_S16_S17.ipynb`, `S13_회전기계_캐시변환.ipynb` | S12: tabular trained-vs-frozen control; S13–S17: rotating machinery, backbones | registered in the notebook |
| 11 | `S18_통합지점x시프트_S19_CWRU부하사다리.ipynb`, `S20_CWRU헤드룸사다리.ipynb` | S18: placement × input-scale shift; S19, S20: CWRU ladders | registered in the notebook |
| 12 | `S21_S22_외부학습가능활성화.ipynb` | S21, S22: PReLU and Swish-β | standalone registration document |
| 13 | `S23_깊이사다리_층별kappa.ipynb` | S23: depth ladder, layer-wise index | standalone registration document |
| 14 | `S24_백본일반화_동결대학습.ipynb` | S24: trained vs frozen on two backbones | standalone registration document |
| 15 | `S25_등가성검정.py` | S25: equivalence tests (TOST) | standalone registration document; re-analysis only |
| 16 | `S26_초기값지도.ipynb` | S26: initialization grid | standalone registration document |
| 17 | `S27_UCR_학습대고정.ipynb`, `S28_합성과제_원인분석.ipynb` | S27: five arms on all 123 UCR datasets, SinLU, equal-budget search; S28: constructed-task ablation | not pre-registered; not counted in Table 14 |
| 18 | `S29_합성과제_위치거리_SiLU출발.ipynb` | S29: placement and distance from SiLU, learning from SiLU, on the constructed task | not pre-registered; not counted in Table 14 |
| 19 | `S30_CIFAR_학습대고정.ipynb` | S30: trained vs frozen on CIFAR-10 and CIFAR-100, ResNet-18, seven arms, 70 runs | not pre-registered; analysis fixed in the notebook before the runs |

Files ending in `_smoke` come from the short pipeline check (`SMOKE = True`) run before each full run.

Round 19's notebook keeps the outputs of its second Colab session (NVIDIA L4,
bfloat16), which resumed after twelve runs had finished on a T4 (float16).
`results/S30_cifar.csv` records the GPU of each run. One run (CIFAR-10,
`PReLU_trained`, seed 7) was interrupted after 60 epochs on the T4, resumed from
its checkpoint on the L4, and is recorded with the L4.

## Data

No dataset is redistributed here; every per-run result file is.

- **UCR archive.** From round 4 on, the notebooks download each dataset with
  `aeon.datasets.load_classification` (rounds 2–3 use `tslearn`) and cache it as
  `softgate_pa/cache/ucr_<name>.npz`. Those cache files are not included.
- **OpenML.** Datasets are fetched by `data_id`; the identifiers are in the
  notebooks of rounds 10 and 12 and, for the 50-dataset benchmark, in
  `openml50/openml50_datasets.csv`.
- **CIFAR-10 and CIFAR-100.** Round 19 downloads them with `torchvision.datasets`.
- **CWRU, Paderborn, MaFaulDa.** The raw files come from their distributors and
  are read from a Google Drive folder; `notebooks/10차/S13_회전기계_캐시변환.ipynb`
  converts them.

## Checking the registration evidence

Git does not keep file modification times, so the times are recorded in
`preregistrations/evidence_manifest.csv`. The digests confirm that the files in
this repository are the ones recorded there. The repository's `.gitattributes`
turns off line-ending conversion, so a fresh clone reproduces the digests:

```python
# run from notebooks/
import csv, hashlib
rows = list(csv.DictReader(open("../preregistrations/evidence_manifest.csv", encoding="utf-8")))
bad = [r["path"] for r in rows
       if hashlib.sha256(open(r["path"], "rb").read()).hexdigest() != r["sha256"]]
print(len(rows) - len(bad), "of", len(rows), "files match", bad)
```

## Not in this repository

The training code of the 50-dataset OpenML benchmark (Supplementary Section S7
of the paper), which was run on a co-author's machine, is not yet included. Its
per-run results and analysis tables are, in `openml50/`, and every number the
paper reports from it can be recomputed with `paper1/recompute_openml50.py`. The
tabular trained-versus-frozen controls (rounds 10 and 12) are in `notebooks/`.

## License

The code (notebooks and `.py` scripts) is released under the MIT License
(`LICENSE`). The result files, tables, figures, and pre-specification records
are released under the Creative Commons Attribution 4.0 International License
(CC BY 4.0; `LICENSE-DATA`). The datasets themselves (UCR, OpenML, CIFAR,
CWRU, Paderborn, MaFaulDa) are not part of this repository and keep their own terms.

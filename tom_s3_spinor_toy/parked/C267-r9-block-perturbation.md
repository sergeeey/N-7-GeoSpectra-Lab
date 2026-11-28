# C267 / R9 — coupled-block approximation of the noisy-graph half-point: research reserve

**Parked by the owner on 2026-11-28.** Not falsified and not decided: stage A (N = 1156) opened the gate,
stage B (N = 2304) was not run. **No scientific novelty is claimed.**

Full record: `experiments/20261128-c267-r9-protocol/decision.md` (results, limits),
`review_results.md` and `review.md` (reviews). Ledger:
`C267_R9_BLOCK_STAGE_A_1156_GATE_OPEN_STAGE_B_NOT_RUN`.

## Why parked

- The blocks that reproduce the half-point are subspace (Rayleigh-Ritz) approximations of textbook kind; by
  the protocol's kill criterion the outcome O6 does not make R9 a candidate for a new result.
- No block model was shown to beat a two-point power-law extrapolation from smaller sizes.
- For one noise level on a graph the block route is not cheaper than one exact solve.
- The smallest sufficient block was not determined (40 fixed modes is an upper bound on the tested ladder).
- The results were reviewed once (verdict weakened); the corrected text was not reviewed again.

## Revival conditions

Revive only with **the owner's approval and at least one** of the following, written down before any new run:

| id | condition | measurable form |
|---|---|---|
| RC1 | a concrete task that needs many noise evaluations on one clean graph | a task statement with at least 3 evaluations per graph (levels or noise vectors), the break-even measured here |
| RC2 | a prediction that textbook perturbation theory does not already give, for example the smallest sufficient block at a new size from quantities of the clean graph alone | the predicted number or functional form, frozen before the data |
| RC3 | a setting where the two-point extrapolation misses the 10% tolerance, so that a block model has something to beat | an operator, noise law or size range where the extrapolation error is measured outside 10% |

Running stage B alone does not meet any of them: it would add a second size to a textbook approximation, and
at 160 pairs of each kind it is below the precision target of the calibration, so statuses may stay
undetermined.

## What a revival needs technically

- `manifest.sha256` must verify. Its three external files live in a study folder outside the repository;
  byte-identical copies are in `external_snapshot/` (`.py.snapshot` suffix removed to restore).
- Stage B under this manifest: `STAGE_B_APPROVED.txt` with the line `APPROVED <manifest hash>`, created only
  on the owner's approval. The protocol estimates about 3.2 h at 80 pairs on one thread, about twice that at
  160 pairs.
- Any change of a frozen file, criterion, block rule or constant: a new version with a new review; results
  of this version then count as exploratory.
- Environment of the run: Windows, Python 3.13.2, NumPy 2.3.4, SciPy 1.16.3 (scipy-openblas), one linear
  algebra thread. Bit-identical regeneration was checked only within this environment.

## What is preserved

| item | where |
|---|---|
| protocol, code, locks, instrument checks | `experiments/20261128-c267-r9-protocol/` (commit 0e11537 and the stage A commit) |
| calibration and stage A results, exploratory additions, recheck | the same folder |
| copies of the three external dependencies | `external_snapshot/` |
| raw fingerprints, 660 files, 21 MB | `data/` (not tracked) and a second local copy in `GeoSpectra_R9_reserve_data_2026-11-28/` beside the repository; hashes in `data_manifest.sha256` |
| earlier study the design rests on | `GeoSpectra_independent_study_2026-10-15/` (local, not a git repository; only the three files above are copied) |
| pre-assessment | C265, `docs/R9_PREASSESSMENT_2026-11-28.md` |

# C267 decision

Ledger: C267_R9_BLOCK_STAGE_A_1156_GATE_OPEN_STAGE_B_NOT_RUN

**Status (2026-11-28):** calibration and stage A (N = 1156) run once under manifest
`d38a4c13a2543c289e873308e39fbf2f591bd3bc0cad645625f812b19bc56383`. Gate to stage B open (outcome row O6).
**Stage A gives no verdict on the hypothesis** (claim.md section 7). Stage B (N = 2304) has not been run and
is not approved. No criterion, block rule or model constant was changed. No novelty is claimed.
**Verdict: ARCHIVE** — moved to the research reserve by the owner on 2026-11-28
(`parked/C267-r9-block-perturbation.md`: reasons, revival conditions, what is preserved).

## 1. What was run

| step | design | result |
|---|---|---|
| protocol commit | 0e11537, before any calibration or validation graph | freeze dated |
| calibration | N = 576, 40 pairs of each kind | pipeline checks passed; pairs for N = 1156 raised from 100 to 180 (cap 200); for 2304 from 80 to the cap 160, precision target not reachable within it |
| stage A | N = 1156, 180 pairs of each kind (1080 graphs), 61 min on one thread | all protocol checks passed |

SHA-256 of `analysis_calibration_576.json` starts with `5141e688`; printed before stage A started and after
it ended. The manifest verified after the run. The calibration interval of the reference half-point
(half-width 14.1%) was wider than the 12.5% required of a validation stage; the protocol does not require
precision of the calibration. At 1156 the half-width is 3.8%.

Checks at 1156: 2160 distinct point-cloud and noise hashes; same-class split offset 0.012 (limit 0.108); no
censored replicate in any model; reference half-point 5.74 [5.53, 5.97] against 5.67 in the study's stage 3.

## 2. Accuracy of each model (error of the half-point against the exact process on the same graphs)

| model | w50 | error | 95% interval | status | stage 3 of the study |
|---|---|---|---|---|---|
| M3, exact | 5.74 | reference | | | |
| M1, diagonal only | 10.24 | +78.5% | +66.8 to +90.6 | **N** | not evaluated |
| m1, isotropic | 7.72 | +34.5% | +24.9 to +45.4 | **N** | +48.1 |
| M2e, near modes (16) | 6.65 | +15.9% | +9.8 to +23.0 | U | not evaluated |
| K20 | 6.39 | +11.4% | +6.1 to +17.1 | U | +14.1 |
| K40 | 5.97 | +4.1% | -0.2 to +8.8 | **R** | not evaluated |
| K60 | 5.89 | +2.7% | -2.0 to +7.9 | **R** | +2.2 |
| K120 | 5.74 | -0.0% | -4.2 to +4.7 | **R** | not evaluated |
| Wa2, window a/2 (32) | 6.00 | +4.6% | +0.6 to +9.1 | **R** | not evaluated |
| Wa, window a (98) | 5.76 | +0.4% | -3.6 to +5.0 | **R** | not evaluated |

R: interval inside +/-10%; N: entirely outside; U: neither. Numbers in brackets are median block sizes at
the grid point nearest the reference half-point (w = 5.52). Statuses carry no multiplicity correction. m1 is
lower than in stage 3 (+34.5 against +48.1, intervals overlap). The point half-points were recomputed from
the saved fingerprints with separately written distance, AUC and interpolation code
(`recheck_stage_a.py`, written after the data; agreement to machine precision), and again by the reviewer
(agreement within 1e-6). The bootstrap intervals and the generation of the fingerprints were not
reimplemented.

Registered predictions, 1156 part only: P1 (m1 is N), P2 (M1 is N), P3 (Wa, K120 are R) and P6 (Wa2 is R)
agree. Each is stated for both sizes (P6 too), so none is settled. P4 and P5 concern 2304 only.

## 3. Smallest sufficient block

- Smallest tested block with status R: the window Wa2, 32 modes at w = 5.52 and 39 at w = 6.19, the two grid
  points around its own half-point; its median size over graphs runs from 11 to 179
  over the noisy grid. Smallest fixed block
  with status R: K40.
- **The smallest sufficient size is not determined.** No block below these was shown to be insufficient:
  K20 and M2e are U, not N. The statement is "40 fixed modes suffice at this size and design", an upper
  bound on the tested ladder 20, 40, 60, 120.
- Nothing about growth with N: that needs stage B.

## 4. Computational cost (exploratory: 3 graphs of the check seed block, one thread, one machine)

Seconds per graph for the whole noise grid (16 noisy levels, one noise vector):

| step | seconds |
|---|---|
| clean eigendecomposition (needed once per graph by every block model and by M1) | 0.327 |
| exact solve M3, 16 levels | 2.49 |
| K20 / K40 / K60 / K120 on top of the decomposition | 0.004 / 0.006 / 0.010 / 0.038 |
| M2e / Wa2 / Wa on top | 0.003 / 0.016 / 0.689 |
| M1 on top | 0.030 |

- For **one** noise level on a graph the block route is **not** cheaper: 0.33 s against 0.16 s for one exact
  solve. With K40 or Wa2 it becomes cheaper from the third evaluation (noise level or noise vector) on the
  same graph; for 16 levels the ratio is about 7.
- Wa, the block that differs from M1 only by the off-diagonal elements, is only about 2.5 times cheaper than
  the exact solve over 16 levels, because at the top of the noise grid it takes the whole spectrum.
- The three timed graphs are all of geometry A and no spread is reported. The timing code forms the
  projected matrix again at each level, which overstates the block cost.
- No block model predicts from N alone: each needs the eigenvectors of the very graph. The two-point
  extrapolation needs no target graph, but it needs noisy simulations at two smaller sizes.
- Neither the exact solver (all eigenvalues) nor the clean basis (all eigenvectors) was restricted to the
  needed part of the spectrum. A subset or sparse solver changes both sides; not measured.

## 5. Stability

| variation (exploratory unless said) | outcome |
|---|---|
| fresh graphs against stage 3 (protocol check) | reference half-point ratio 1.012 |
| second bootstrap seed | every status unchanged (M2e lower end 9.94%) |
| even and odd halves of the pairs, point values | K40 4.4 / 3.6, Wa2 4.9 / 3.9, K60 2.4 / 2.7; K20 14.0 / 8.4, M2e 21.9 / 11.8 |
| crossing level 0.25 / 0.75 instead of 0.5, point values | K40 7.6 / 1.9, Wa2 5.7 / 3.9; K20 18.4 / 8.5, M2e 24.0 / 12.5 |

- K40 and Wa2 stay inside 10% in every variation as point values. Their upper interval ends (8.8, 9.1) are
  about one point inside the tolerance; the lower end of M2e (9.8) is 0.2 points below the tolerance of 10,
  so its U is close to N.
- K20 depends on the half and on the crossing level.
- **Graph by graph (outside the design, claim.md section 11.3).** At w = 5.52, in z-scored shape (mean
  absolute difference, as in D_shape), the median distance of a model from the exact fingerprint, relative
  to the shape change that the noise itself produces on that graph, is 0.33 to 0.45 for the coupled blocks
  (M2e 0.45, K20 0.42, K40 0.36, Wa 0.33) and 0.86 and 0.87 for M1 and m1; the 10th to 90th percentiles are
  wide (K40 0.22 to 0.60). Agreement for individual graphs is not supported at this design, and per-graph
  D_shape between pairs was not tested. The raw-value measure of `posthoc_accuracy_1156.json` (0.66 to 0.99)
  is 99.8% a common offset that D_shape removes and should not be read as agreement of shape.

## 6. Advantage of a coupled block over the diagonal approximation

- **The one contrast that isolates coupling:** M1 and Wa use the same graphs, noise, mode set and sorting
  and differ only in the off-diagonal elements: +78.5% against +0.4%.
- Reduction of the absolute error relative to M1, paired bootstrap (exploratory, second seed, point
  crossings; no replicate was censored):

| block | reduction, points | 95% interval |
|---|---|---|
| Wa (same mode set as M1) | 78 | 65 to 90 |
| M2e | 63 | 51 to 75 |
| K20 | 67 | 56 to 80 |
| K40 | 74 | 63 to 87 |
| K60 | 76 | 64 to 88 |
| Wa2 | 74 | 63 to 86 |
| K120 | 78 | 65 to 90 |

- Rows other than Wa also differ from M1 in the mode set, so their reduction is not attributable to the
  coupling alone.
- M1 is also further from the reference than the isotropic model m1. The two differ in the distribution and
  in the number of modes, so the difference is not attributed to one cause. A first-order diagonal on a
  smaller mode set was not tested.

## 7. Negative results, kept as they are

1. **No block model was shown to beat the two-point power-law extrapolation** (fitted at N = 289 and 576 in
   the study; error -5.6% at 1156): for every coupled block the 2.5th percentile of
   |error of extrapolation| - |error of block| is below zero. With the uncertainty of the reference only, the
   interval of the extrapolation error is -9.2% to -2.0%, inside the tolerance; that omits the uncertainty of
   its fit, with which the study's stage 3 reported -4.4% [-17.8, +6.3] against its own truth. The protocol
   gives the extrapolation no status. Point errors of K40, K60, K120, Wa2 and Wa are smaller than 5.6%.
2. M1, the diagonal of the window block, has status N: +78.5% [+66.8, +90.6].
3. 20 modes and the near-mode block are undetermined.
4. Agreement for individual graphs is not supported at this design (section 5, exploratory).

## 8. Reading and decision

- Reading allowed by the protocol: gate open, row O6: at N = 1156 M1 has status N and the blocks K40, K60,
  K120, Wa2 and Wa have status R. This is a gate result, not a verdict on H.
- Kill criterion of claim.md section 12: with an O6 outcome R9 is not a candidate for a new result in this
  form; the blocks are subspace (Rayleigh-Ritz) approximations of textbook kind. Coupling had already been
  seen to remove most of the error on the study's graphs (claim.md section 1).
- **Decision (owner, 2026-11-28): research reserve.** Stage B is not run; it needs a new approval under the
  revival conditions of the parked note. `STAGE_B_APPROVED.txt` was not created.
- If stage B is ever run: 2304 has 160 pairs of each kind, below the calibration's precision target, so some
  statuses may stay U.

## What this does not mean

1. Nothing about N other than 1156, about 2304 in particular, other manifolds, k, noise laws or correlated
   noise.
2. No scaling law and no prediction from N alone.
3. Nothing about physics, and nothing new in perturbation theory.

Files: `analysis_calibration_576.json`, `analysis_validation_1156.json` (frozen analysis);
`posthoc_accuracy_1156.json`, `posthoc_timing_1156.json` (exploratory, script written before any data);
`recheck_stage_a.py` and `.json` (exploratory, written after the data); `review_results.md`; raw
fingerprints in `data/` (not tracked, hashes in `data_manifest.sha256`); copies of the external
dependencies in `external_snapshot/`.

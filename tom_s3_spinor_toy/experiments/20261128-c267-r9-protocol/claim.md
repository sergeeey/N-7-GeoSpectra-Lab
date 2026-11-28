# C267 claim and protocol, version 3: how large a coupled block of modes is needed to reproduce the large-N half-point?

**Date:** 2026-11-28
**FL tier:** Full. **Question type:** predictive, about a computation on random graphs.
**State:** protocol only. No calibration or validation graph has been generated. Sanity checks on separate
small graphs and a one-graph timing were run (`checks.json`, `timing.json`). Versions 1 and 2 were
reviewed and returned with required changes; version 3 supersedes them before any data.
**Interpretation:** random graphs and their spectra; no particle-physics reading.

## 1. What is already known (seen data, not evidence for this test)

From the 2026-10-15 study, same operator and noise, A = S^3 x S^1 against B = S^2 x S^2.

Against fresh truth (stage 3), error of the predicted half-point at N = 1156 and 2304: m1 +41%, +53%;
m2_20 +8.8%, +24.6%; m2_60 -2.6%, +5.7%; two-point power law -4.4%, -3.2%.

**Against the exact process on the same graphs** (stage 3, "approximation error", 95% intervals):

| model | N = 1156 | N = 2304 |
|---|---|---|
| m1 | +48.1 [34.2, 63.0] | +53.3 [37.9, 71.2] |
| 20 modes | +14.1 [9.3, 19.1] | +25.0 [17.7, 33.3] |
| 60 modes | +2.2 [-1.3, 5.0] | +6.0 [1.7, 11.3] |

So the question "does coupling among modes remove the error of the isotropic model" is **already answered
descriptively** for these graphs: coupled blocks of 20 to 60 modes remove most or all of it. Stage 4: 90%
of the weight of the noisy low modes lies in clean modes up to about one noise amplitude (about 54 and 104
modes at N = 576 and 1156). A diagonal Gaussian model with the first-order covariance fails by about 20 to
70% (exploratory).

**Ordering fixed by mathematics.** All coupled models are Rayleigh-Ritz approximations on nested spans of
the lowest clean modes, so level by level: exact <= larger block <= smaller block. Levels are ordered;
half-points need not be.

What is still open: the diagonal part of the coupling evaluated on the same graphs; where between 20 and
120 modes agreement starts at each size; whether an energy window does better than a fixed count; and
whether the needed number grows with N. Two sizes cannot establish a scaling law.

## 2. Question and hypothesis

H: at N = 1156 and 2304 the diagonal part of the noise does not reproduce the half-point of the process,
and some coupled block of low modes does. Secondary: the smallest sufficient number of modes grows
between the two sizes.

## 3. Models (same graph, same noise vector U, same w)

L is the clean normalised kNN heat-kernel Laplacian (k = 12), eigenpairs (lambda_i, psi_i), n0 the number
of zero modes, a = w s_ref(N). Noise a U with U uniform on [-1, 1]. Fingerprint: ten sorted values from
index n0. "Block B" means the eigenvalues of diag(lambda_B) + a V_B' diag(U) V_B.

| name | definition |
|---|---|
| M3 | exact eigenvalues of L + a diag(U): reference |
| M1 | sorted lambda_i + a psi_i' diag(U) psi_i over the block of Wa: the diagonal of the largest window block |
| m1 | the study's isotropic model: sorted lambda_i + sigma g_i, i < n0 + 13, sigma = a sqrt(ipr / (3N)) |
| M2e | block of modes with lambda <= lambda_(n0+9) + 2 sigma (near modes; about 14 modes) |
| K20, K40, K60, K120 | block of the 20, 40, 60, 120 lowest modes |
| Wa2 | block of modes with lambda <= a/2 |
| Wa | block of modes with lambda <= a |

Every block holds at least the n0 + 10 lowest modes. No constant is fitted and no class label enters. The
windows a and a/2 were chosen knowing the stage 4 result (prior information, declared). Near the reference
half-point Wa holds roughly a tenth of the spectrum; at the upper end of the noise grid it reaches the
whole spectrum and equals M3 by construction. M1 and Wa share their mode set.

## 4. Data

| item | value |
|---|---|
| sizes | N = 1156 (stage A), N = 2304 (stage B) |
| pairs per kind (between, same A, same B) | planned 100 and 80; the calibration analysis may only raise them, at most to twice the planned number |
| samples | independent point samples and independent noise for both graphs of a pair; one noise vector reused for every w and model |
| noise grid | the study's stage 3 frozen grid for that N, extended upward by two or three points of ratio 1.12, plus 0 |
| seed blocks | validation 9_990_000; calibration 9_991_000 (N = 576, 40 pairs); checks 9_992_000. No earlier use of `999xxxx` was found in the study and experiment folders |
| numerics | numpy dense solvers, one thread |

## 5. Metrics

D_shape = mean absolute difference of z-scored fingerprints. AUC(w): between pairs against both kinds of
same pairs. Half-point w50: first crossing of 0.5 + 0.5 (AUC(0) - 0.5), log interpolation. A half-point that
is not reached inside the grid is kept as a bound: no crossing means [last grid value, infinity); a
crossing at the first noisy point means (0, that value]; a clean AUC below 0.8 means (0, infinity). Error
e_X = w50_X / w50_M3 - 1 is then bounded by the extreme values compatible with both bounds. Uncertainty:
2000 bootstrap resamples of pairs within each kind, one resample shared by all models and all w; no
replicate is dropped. The 95% interval runs from the 2.5th percentile of the lowest compatible errors to
the 97.5th percentile of the highest.

**Status of a model at a size**, from the 95% interval of e_X against the tolerance 10%: **R** (reproduces)
interval inside [-10%, +10%]; **N** (does not) interval entirely above +10% or entirely below -10%; **U**
(undetermined) otherwise. A model that never crosses inside the grid therefore reads N when the bound
alone puts the interval above the tolerance. Requiring the 95% interval inside
the tolerance is stricter than the usual two one-sided tests at 5%. Statuses are read model by model with
no multiplicity correction; "reproduces" in a final verdict requires R at both sizes.

## 6. Checks before any reading

| check | rule | what it can show |
|---|---|---|
| frozen files | runner and analysis verify every file against `manifest.sha256`; every data file records that hash | detects edits after review |
| independence | all point-cloud and noise hashes distinct | sampling mistakes |
| same-class split (sanity) | AUC between even and odd halves of same-A pairs (M3): median over w of its distance from 0.5 at most 2.5 standard errors | gross pipeline faults only |
| precision | bootstrap half-width of w50_M3 at most 12.5%; its point estimate not censored and at most 2.5% censored replicates | informativeness |
| replication | w50_M3 within [0.875, 1.143] of the stage 3 value, or the intervals overlap | drift from the study |
| instrument sanity (`r9_checks.py`) | whole-spectrum block equals M3; second solver (scipy evr) agrees; nested ordering holds; scale identities; bit-identical repeat in a second process; one thread; every row of the outcome table reachable on constructed inputs; censoring cases; runner, locks and analysis end to end on synthetic files. Generation is locked until these have passed twice for the frozen manifest | code faults |

## 7. Decision rules (`r9_analyze.py`, `verdict`; the first row that applies)

| id | condition | reading | gate to stage B |
|---|---|---|---|
| O0 | a pipeline check fails | no reading | closed |
| O1 | precision or censoring check fails | uninformative | closed |
| O2 | replication fails | investigate; no reading | closed |
| O3 | at some size the interval of m1 is not entirely above +10% | nothing to explain | closed |
| O4 | M1 is R at every size | the diagonal part suffices at this design | closed |
| O5 | M1 is N at no size | diagonal part not shown to fail: no discrimination | open |
| O6 | M1 is N at some size and some coupled model is R at every size | coupling suffices; the passing blocks are listed | open |
| O7 | otherwise, and at some size every coupled model is N | no tested block reproduces there | closed |
| O8 | otherwise | undetermined | closed |

With both sizes, O6 adds a size reading:
- **growth shown**: some fixed block is R at 1156 and N at 2304 while a larger tested block is R at 2304;
- **same smallest fixed block**: one fixed block is R at both sizes and all smaller fixed blocks are N at both;
- otherwise **undetermined**.
A further clause is added if at some size every fixed block up to 120 is N while a window is R. "Same
smallest fixed block" is a statement about the steps 20, 40, 60, 120 and does not mean that the needed
number does not grow.

A window is never called necessary when a fixed block reproduces. A failure to reproduce is reported as
"not supported at this design", with the interval; no statement of absence is made.

**Stage A is analysed alone** and gives a gate, never a verdict on H. Stage B runs only if the gate is open
**and** the owner approves (`STAGE_B_APPROVED.txt` with the line `APPROVED <manifest hash>`).

**Reported without a decision:** e(2304) - e(1156) per model (point values or their lower bounds); for each
block the 2.5th percentile of |e_pl| - |e_X|, taking the case least favourable to the block (a block is
"better than extrapolation" only if this is above 0 at both sizes); median block sizes at the grid point
nearest the reference half-point.

## 8. Registered predictions

| id | prediction | information |
|---|---|---|
| P1 | m1 is N at both sizes | known |
| P2 | M1 is N at both sizes | expected from the diagonal Gaussian result |
| P3 | Wa and K120 are R at both sizes | nearly fixed by the ordering and by the 60-mode result |
| P4 | K20 is N at N = 2304 | expected from stage 3 |
| P5 | K40 is not R at N = 2304 | open |
| P6 | Wa2 is R at both sizes | open |

## 9. Order of execution and allowed deviations

1. Independent review of this version: `REVIEW_PASSED.txt` with the line `PASS <manifest hash>`.
   `r9_checks.py` run twice for the same manifest. Both are needed to unlock calibration.
2. Commit of the protocol and code (needs the owner's approval), so that the freeze has a date.
3. Calibration at N = 576: it reports checks, interval half-widths and `pairs_required`, no errors or
   statuses. The required number is the smallest multiple of ten, not below the planned one, at which the
   projected half-width of every coupled model is at most 7 points, capped at twice the planned number. If
   the cap binds, `precision_target_met_within_cap` is false and the run goes ahead with the cap, where
   some statuses may stay U. The runner and the analysis read this number from the calibration file, accept
   it only for the same manifest and a calibration whose pipeline checks passed and whose reference
   half-point lies inside the grid (precision is not required of the calibration), and every data file
   records it.
   The projection assumes that widths do not grow with N; in the study they did, so the target is a
   planning aid, not a guarantee.
4. Stage A, analysis, gate. Stage B after approval.

Permitted deviations: resuming after an interruption (every graph is determined by its seed). Any other
change makes a new version with a new review; results of the old version are then exploratory.

## 10. Cost (one graph per size, one thread, idle machine, planned pair numbers)

At the planned pair numbers, N = 1156 is 600 graphs, about 0.6 h, and N = 2304 is 480 graphs, about 3.2 h
(`timing.json`); at the cap, twice that. Calibration: minutes.

## 11. What no outcome will mean

1. Not a new theorem or principle: the blocks are subspace approximations of textbook kind. A success says
   standard perturbation theory in a low subspace accounts for the half-point.
2. Nothing about other manifolds, k, noise laws, correlated noise, or N outside the two sizes; no scaling law.
3. No prediction from N alone: every block needs the eigenvectors of the graph it describes, and graph by
   graph agreement is not tested.
4. Nothing about physics.

## 12. Kill criteria

Whatever the outcome, R9 is not a candidate for a new result in this form: O6 reduces it to known
perturbation theory; O4, O7 and O8 leave the coupling reading unsupported. A size reading, if obtained, is
a descriptive fact about two sizes.

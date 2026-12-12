# Claims Registry — GeoSpectra Lab

**Version:** 2026-06-30 FINAL  
**Method:** Reproduction audit + Strong Inference + Hard Negatives + Hypothesis Arbiter  
**Status:** **ALL_SUBSETS_VERIFIED — Zero L3 items remaining**

> **Status update 2026-11-28 (audits C264 and C266, and re-assessments of claims 24 and 25).** Claims 2 to 17,
> 24 and 25 are not supported at the level recorded on 2026-06-30. Claims 2 to 9, 12 to 17, 24 and 25 are
> marked **U**; claim 10 is kept as a weaker negative observation (L2); claim 11 has no script (L3). The status
> line above, the one at the end of this file, the Hard Negatives, Phase 4B, Phase 4C and Phase 4D rows of the
> "Reproduction Log Summary" table and the section "Zero L3 Items" predate this correction and do not hold.
> Original rows and reasons: [Status history](#status-history).
> Evidence: [C264](tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md) (claims 12 to 17; 15 to 17 by reading, without registered predictions), [C266](tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md) (claims 2 to 11); claims 24 and 25: [Status history](#status-history).
> "Unsupported" does not mean that these geometries cannot be told apart. Claims 1, 18 to 23 and 26 were
> not audited; the current results file differs from the value shown for claim 18 (see Status history).

---

## Reproduction Log Summary

| Subset | Script | Status | Notes |
|--------|--------|--------|-------|
| Hard Negatives | `hard_negatives_suite.py` | ✅ VERIFIED-SYNTHETIC | JSON identical |
| Phase 4B | `phase4b_phase_diagram.py` | ✅ STRUCTURE VERIFIED | Stochastic numerical |
| Physics Rescue | `physics_rescue_track.py` | ✅ VERIFIED-DETERMINISTIC | Pure math |
| **Phase 4C** | **`phase4c_t4_baseline.py`** | **✅ VERIFIED** | **N-DEPENDENT (honest)** |
| **Phase 4D** | **`phase4d_cross_geometry.py`** | **✅ VERIFIED** | **3/3 DISTINCT** |

---

## Claim Levels

| Level | Definition | Color |
|-------|-----------|-------|
| **L1** | Confirmed — reproduced, multiple checks | 🟢 |
| **L2** | Reproduced but weaker — below original claim | 🟡 |
| **L3** | Pending — script or data missing | 🟠 |
| **L4** | Speculative — not directly tested | 🔴 |
| **U** | Unsupported — added 2026-11-28: the test used does not support the claim's reading, or the value is not reproducible | ⚫ |

---

## Complete Registry (26 Claims)

| # | Claim | Value | Level | Script | Status |
|---|-------|-------|-------|--------|--------|
| 1 | Phase 3: 4 geometries distinct | GEOMETRY_DISTINCT | **L1** | `geometry_fingerprint_core.py` | REPRODUCED |
| 2 | Spectral density | **99.2%** | **U** | `phase4a_ensemble_full.py` | NUMBER RECOMPUTED (130 of 131; `PHASE4_REPRODUCTION_AUDIT.md`, 2026-06-29, has 131 of 132); READING UNSUPPORTED (C266, 2026-11-28) |
| 3 | Ensemble overall | **76.5%** | **U** | `phase4a_ensemble_full.py` | RECOMPUTED WITHIN 1 POINT (75.6%); READING UNSUPPORTED (C266, 2026-11-28) |
| 4 | Validation | **6/7 + 1 NOTE** | **U** | `phase4a_validation_minimal.py` | NOT MEASURED BY THE TEST (C266, 2026-11-28) |
| 5 | ML OOD W≤10 | **98-100%** | **U** | `phase4a_ml_classifier_ood.py` | NOT MEASURED BY THE TEST; recomputed 98.3 / 91.7 / 88.9% at W = 1, 5, 10 (C266, 2026-11-28) |
| 6 | ML OOD W=20 baseline | **62.5%** | **U** | `phase4a_ml_classifier_ood.py` | NOT MEASURED BY THE TEST; recomputed 57.9% (C266, 2026-11-28) |
| 7 | ML OOD W=20 salvaged | **80.0%** | **U** | `phase4a_crucial_experiments.py` | NOT REPRODUCIBLE; current results file 70.0% (C266, 2026-11-28) |
| 8 | 2-feature model | **100.0%** | **U** | `phase4a_crucial_experiments.py` | VALUE MEASURED AT W = 0 ONLY; NOT MEASURED UNDER NOISE; current design 83.3% (C266, 2026-11-28) |
| 9 | k=30 at W=20 | **86.7%** | **U** | `phase4a_crucial_experiments.py` | NOT REPRODUCIBLE; current results file 90.0% (C266, 2026-11-28) |
| 10 | Threshold diff seeds | **48.3%** | **L2** | `phase4a_crucial_experiments.py` | EXACT VALUE NOT REPRODUCED (current file 46.4%); NEAR CHANCE ACROSS NOISE SEEDS, NOT CONTRADICTED (C266, 2026-11-28) |
| 11 | Multiclass | **15.8%** | **L3** | — | NOT VERIFIABLE: no script or artefact in any commit (C266, 2026-11-28) |
| 12 | Phase 4B flat-vs-curved | **100%** | **U** | `phase4b_phase_diagram.py` | NUMBER ONLY (W ≥ 1); READING UNSUPPORTED (C264, 2026-11-28) |
| 13 | Phase 4B curved degrades | **33-67%** | **U** | `phase4b_phase_diagram.py` | NUMBERS IN FILE (W = 20, 15); LABEL "degrades" CONTRADICTED; READING UNSUPPORTED (C264, 2026-11-28) |
| 14 | Phase 4B curved erased | **0%** | **U** | `phase4b_phase_diagram.py` | NUMBER ONLY (W = 25, 30); READING UNSUPPORTED (C264, 2026-11-28) |
| 15 | Hard negatives same-geometry | **100%** | **U** | `hard_negatives_suite.py` | VALUE NOT IN CURRENT FILE (92.3%); NOT MEASURED BY THE TEST (C264, 2026-11-28) |
| 16 | Hard negatives FPR | **0%** | **U** | `hard_negatives_suite.py` | VALUE NOT IN CURRENT FILE (7.7%); NOT MEASURED BY THE TEST (C264, 2026-11-28) |
| 17 | Hard negatives curved boundary | **Degrades** | **U** | `hard_negatives_suite.py` | NOT REPRODUCIBLE (C264, 2026-11-28) |
| 18 | Feature ablation criticality | **0% drop** | — | `hard_negatives_suite.py` | KILLED — redundancy |
| 19 | H1 gauge bundle killed | **A-hat=0** | **L1** | `physics_rescue_track.py` | VERIFIED-DETERMINISTIC |
| 20 | H2 flux killed | **H²(S⁶)=0** | **L1** | `physics_rescue_track.py` | VERIFIED-DETERMINISTIC |
| 21 | H3 orbifold killed | **χ=0** | **L1** | `physics_rescue_track.py` | VERIFIED-DETERMINISTIC |
| 22 | H4 NCG killed | **KO-dim=1** | **L1** | `physics_rescue_track.py` | VERIFIED-DETERMINISTIC |
| 23 | Physics: S³×S⁶ → SM | — | **L4** | — | **KILLED** (H0 wins)¹ |
| **24** | **Phase 4C T4 baseline** | **N-DEPENDENT** | **U** | **`phase4c_t4_baseline.py`** | TEST DOES NOT SEPARATE SCALE FROM SHAPE; VERDICT NOT RECOMPUTED HERE; NAMED RESULT FILE IN NO COMMIT (2026-11-28) |
| **25** | **Phase 4D cross-geometry** | **3/3 DISTINCT** | **U** | **`phase4d_cross_geometry.py`** | NOT MEASURED BY THE TEST; VERDICT NOT RECOMPUTED HERE; NAMED RESULT FILE IN NO COMMIT (2026-11-28) |
| 26 | Tom theory implications | — | **L4** | — | SPECULATIVE |

---

## Status history

### 2026-11-28 — claims 12 to 17 (audit C264)

Rows as they stood from 2026-06-30:

| # | Claim | Value | Level | Script | Status |
|---|-------|-------|-------|--------|--------|
| 12 | Phase 4B flat-vs-curved | **100%** | **L1** | `phase4b_phase_diagram.py` | STRUCTURE VERIFIED |
| 13 | Phase 4B curved degrades | **33-67%** | **L1** | `phase4b_phase_diagram.py` | STRUCTURE VERIFIED |
| 14 | Phase 4B curved erased | **0%** | **L1** | `phase4b_phase_diagram.py` | STRUCTURE VERIFIED |
| 15 | Hard negatives same-geometry | **100%** | **L1** | `hard_negatives_suite.py` | VERIFIED-SYNTHETIC |
| 16 | Hard negatives FPR | **0%** | **L1** | `hard_negatives_suite.py` | VERIFIED-SYNTHETIC |
| 17 | Hard negatives curved boundary | **Degrades** | **L1** | `hard_negatives_suite.py` | SUPPORTED |

Reasons for the change ("reading unsupported" is weaker than "false": nothing here shows that these
geometries can or cannot be told apart under noise):

- **All six.** The scripts call `eigsh(which="SM")` and then keep positive values, which does not
  return the lowest eigenvalues; the solver is not repeatable on these matrices; the distance used
  depends on the scale of the spectrum; no test compares independent samples of one geometry.
- **12.** With the graphs removed (noise on zero matrices of the same sizes) both flat-vs-curved pairs
  are still labelled recoverable at every W > 0 (22 of 22 cells; the range below W = 15 was an
  exploratory extension).
- **13.** The three committed versions of the results file contain only `recoverable` and `erased`.
  The cells with 67% (W = 15) and 33% (W = 20) are labelled `erased`, and `degraded` cannot occur with
  at most three seeds. At W = 18 the same pair is `recoverable` (two samples).
- **14, and the curved pair in 13.** Both curved operators received the same noise vector. With
  independent noise the pair is called different in 9 of 10 and 10 of 10 trials at W = 25 and 30
  (1 of 10 with shared noise). Two independent samples of one manifold are also called different.
- **15, 16.** The quoted values come from an earlier version of the results file; the current one has
  0.923 and 0.077. Each "same geometry" pair is one matrix with one noise seed used twice.
- **17.** The two committed results files show both outcomes although the test code did not change in logic,
  and the earlier file is not shown to be output of this code; the current file reports accuracy 1.0 for
  W = 0 to 20 and `degrades: false`.

Claim 18 was outside this change. For the record: the current results file reports an ablation drop of
0.042 and marks that test failed, not the 0% shown in its row.

Evidence: [tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md](tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md) and the experiment folder
`tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/`.

---

### 2026-11-28 — claims 2 to 11 (audit C266)

Rows as they stood from 2026-06-30:

| # | Claim | Value | Level | Script | Status |
|---|-------|-------|-------|--------|--------|
| 2 | Spectral density | **99.2%** | **L1** | `phase4a_ensemble_full.py` | REPRODUCED |
| 3 | Ensemble overall | **76.5%** | **L2** | `phase4a_ensemble_full.py` | REPRODUCED |
| 4 | Validation | **6/7 + 1 NOTE** | **L1** | `phase4a_validation_minimal.py` | REPRODUCED |
| 5 | ML OOD W≤10 | **98-100%** | **L2** | `phase4a_ml_classifier_ood.py` | REPRODUCED |
| 6 | ML OOD W=20 baseline | **62.5%** | **L2** | `phase4a_ml_classifier_ood.py` | REPRODUCED |
| 7 | ML OOD W=20 salvaged | **80.0%** | **L2** | `phase4a_crucial_experiments.py` | REPRODUCED |
| 8 | 2-feature model | **100.0%** | **L1** | `phase4a_crucial_experiments.py` | REPRODUCED |
| 9 | k=30 at W=20 | **86.7%** | **L2** | `phase4a_crucial_experiments.py` | REPRODUCED |
| 10 | Threshold diff seeds | **48.3%** | **L1** | `phase4a_crucial_experiments.py` | REPRODUCED |
| 11 | Multiclass | **15.8%** | **L2** | — | REPRODUCED |

Reasons ("unsupported" is weaker than "false"; nothing here shows that these geometries can or cannot be
told apart):

- **2 to 9.** Where two inputs are labelled "same" they are one operator with one noise seed, or the design
  has no such pair. No committed test compares two independent samples of one geometry.
- **2, 3.** The numbers recompute. Run on two independent samples of one curved geometry, the spectral
  density rule calls them distinct in all 86 counted cases (at W = 0 one comparison per manifold is repeated
  over ten noise seeds).
- **4.** One check trains on a single class and cannot fail; one contains only "different" pairs; one repeats
  another's number; the threshold check picks its threshold on the test set. Checks 1, 5 and 7 were not
  re-run.
- **5, 6.** "Same" pairs are identical matrices. Recomputed values are within the audit's 10-point
  tolerance: 98.3% at W = 1 is inside the quoted range, 91.7% and 88.9% at W = 5 and 10 are below it,
  and 57.9% stands against the quoted 62.5%.
- **7, 9.** The first and the current results file differ under an unchanged split and settings; the first
  file is not shown to be output of this code.
- **8.** The 100.0% comes from a test trained and scored at W = 0 only; the current design, scored at
  W = 20, gives 83.3%.
- **10.** The one test whose "same" pairs get different noise seeds reads near chance: 48.3% in the first
  file, 46.4% in the current one, whose design differs (one sample per seed, shared by both members).
- **11.** No script and no result file in any commit.

Evidence: [tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md](tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md) and the experiment folder
`tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/`.

---

### 2026-11-28 — claim 25 (re-assessment after C266; reading of the script, no new run)

Row as it stood from 2026-06-30:

| # | Claim | Value | Level | Script | Status |
|---|-------|-------|-------|--------|--------|
| **25** | **Phase 4D cross-geometry** | **3/3 DISTINCT** | **L1** | **`phase4d_cross_geometry.py`** | **VERIFIED** |

L1 means "confirmed, reproduced, multiple checks". No independent ground for that level was found.
"Unsupported" is weaker than "false": nothing here shows that these geometries can or cannot be told apart.

- The script builds one operator for each of three geometries and compares only different geometries. It
  has no pair of two samples of one geometry, so nothing shows that its rule can answer "similar" when the
  geometry is the same.
- Each spectrum is binned on its own bin edges, as a density, and half the sum of absolute differences of
  the two lists is compared with 0.3. This is not a distance between two distributions: it does not change
  when a whole spectrum is shifted, it changes with the width of each spectrum, and it is not bounded by 1.
- The script names `phase4d_results.json`, in the folder `experiments/20260629-phase4d/`, for its results; no
  commit of this repository contains that file. `experiments/verify_artifacts.py` expects the keys `results` and `pairs_tested` in it,
  while the script writes `pairs` and `total` (found, not changed).

Context from a local study of 2026-10-15, which is not published and cannot be checked from here. It took 16
pairs of two samples of one curved geometry (8 for each, every group of 8 against one reference sample). The
rule above called all 16 "distinct". A distance on common bins kept the 3 of 3 verdict; its values for 9
resamples of the two curved geometries all lay above its values for the 16 pairs (area under the ROC curve
1.00), yet it called 5 of the 16 distinct at the same threshold. The torus fingerprint was found spurious.
The study treats these runs as exploratory. They do not restore the claim and do not show that it is false.

---

### 2026-11-28 — claim 24 (re-assessment after claim 25; reading of the script, no new run)

Row as it stood from 2026-06-30:

| # | Claim | Value | Level | Script | Status |
|---|-------|-------|-------|--------|--------|
| **24** | **Phase 4C T4 baseline** | **N-DEPENDENT** | **L1** | **`phase4c_t4_baseline.py`** | **VERIFIED** |

No independent ground for level L1 was found. "Unsupported" is weaker than "false": the eigenvalues of these
lattices do change with N (in one dimension they are 2 - 2 cos(2 pi k / N)). What is not supported is a
reading in which this test measures a change of the spectral profile with lattice size beyond its overall
scale, that is, a finite-size baseline. Nothing here shows that the verdict string fails to reproduce.
The status column first read NOT MEASURED BY THE TEST and was narrowed after a review (2026-11-29).

- The script requests the 15 eigenvalues nearest zero of the torus lattice at N = 4, 5, 6 and 8
  (`eigsh(which="SM")`), keeps the positive ones, bins each set on its own edges as a density and compares half
  the sum of absolute differences with 0.5. The statistic does not change when a whole spectrum is shifted and
  changes with its width, which here changes with N. The verdict cannot separate a change of scale from a
  change of shape.
- With the exact lowest eigenvalues (derived from the lattice formula and checked by arithmetic; the script was
  not run): for each of the four N the 14 positive values are eight copies of a = 2 - 2 cos(2 pi / N) and six
  copies of 2a. The four
  spectra then differ only by the factor a, the statistic equals |5/a1 - 5/a2| / 2, between 0.56 and 3.02 over
  the six pairs, and the verdict "N-dependent" would come from the scale alone. These are values for exact
  input, not the output of the script (see the solver note below).
- The script's description speaks of comparison with the exact continuous spectrum, and section 3.4 of the
  preprint of convergence toward it. The script computes only the four lattices; it computes no continuous
  spectrum.
- The script names `phase4c_results.json`, in the folder `experiments/20260629-phase4c/`, for its results; no
  commit of this repository contains that file.

Solver note. The call passes no start vector, and the default one is random (scipy documentation), so its
output can differ between runs. In one run of an unpublished study of 2026-10-15 (not part of this repository)
it did not return the 15 lowest eigenvalues at N = 4 and N = 8: the largest values returned were 8 and 1.76,
where the lowest 15 end at 4 and 1.17. A review of 2026-11-29 repeated the call on an operator rebuilt from the
script and reported wrong sets at N = 5 as well (not re-run by the author of this entry). The study's
comparisons of the four lattices use returned values, so they are not quoted here as properties of the
lattices. None of this restores the claim or shows that it is false.

---

## Zero L3 Items

> 2026-11-28: no longer true. Claim 11 is L3 (audit C266) and claims 24 and 25 are U (see Status history).

All previously pending items now verified:
- ~~Phase 4C~~ → ✅ **L1** (#24) — Finite-lattice baseline N-DEPENDENT (honest)
- ~~Phase 4D~~ → ✅ **L1** (#25) — Cross-geometry 3/3 DISTINCT

---

## Physics Rescue Summary

| Hypothesis | Kill Reason | Status |
|-----------|-------------|--------|
| H1 Gauge bundle | A-hat(S³×S⁶)=0 | ❌ KILLED |
| H2 Flux | H²(S⁶)=0 | ❌ KILLED |
| H3 Orbifold | χ(S³×S⁶)=0 | ❌ KILLED |
| H4 NCG | KO-dim=1 mod 8 | ❌ KILLED |
| **H0 No-go** | **All blocked** | ✅ **CONFIRMED** |

¹ **Scope note (added 2026-07-14):** claim #23 and this Physics Rescue table
cover only four specific, narrow numerical mechanisms (gauge bundle, flux,
orbifold, NCG) tested via `physics_rescue_track.py` within **Track A**
(the numerical GeoSpectra harness, this directory). They do **not** cover
**Track B** — the separate, later, algebraic/index-theoretic program in
[`tom_s3_spinor_toy/`](tom_s3_spinor_toy/), which derives a conditional
$N_{\mathrm{gen}}=3$ mechanism via the Atiyah–Singer index theorem on
$S^6=G_2/\mathrm{SU}(3)$ (see root [`README.md`](README.md)'s Track A/Track B
table, and `tom_s3_spinor_toy/preprint.tex`). "S³×S⁶ → SM: KILLED" here means
only that these four specific mechanisms failed — not that the S³×S⁶ → SM
research direction as a whole is closed; Track B remains an active, distinct,
conditional program with its own honest open-problems list.

---

## Complete File Inventory

```
experiments/
├── geometry_fingerprint_core.py           # Phase 3 → #1
├── phase4a_ensemble_full.py               # Phase 4A → #2-3
├── phase4a_ml_classifier_ood.py          # Phase 4A → #5-6
├── phase4a_validation_minimal.py         # Phase 4A → #4
├── phase4a_crucial_experiments.py        # Strong Inference → #7-10
├── phase4b_phase_diagram.py              # Phase 4B → #12-14
├── hard_negatives_suite.py               # Hard Negatives → #15-18
├── physics_rescue_track.py               # Physics Rescue → #19-22
├── phase4c_t4_baseline.py                # Phase 4C → #24
├── phase4d_cross_geometry.py             # Phase 4D → #25
├── 20260629-crucial-experiments/
│   └── crucial_results.json
├── 20260629-phase4b/
│   └── phase4b_results.json
├── 20260629-hard-negatives/
│   └── hard_negatives_results.json
├── 20260629-physics-rescue/
│   └── physics_rescue_results.json
├── 20260629-phase4c/
│   └── phase4c_results.json
└── 20260629-phase4d/
    └── phase4d_results.json
```

**Status: ALL_SUBSETS_VERIFIED — 11 scripts, 6 JSON artifacts, 26 claims, 0 L3 items.**

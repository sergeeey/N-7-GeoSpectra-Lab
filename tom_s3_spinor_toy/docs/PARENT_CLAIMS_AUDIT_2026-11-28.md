# Audit of parent registry claims 12 to 14 and of the recoverability paper (C264, 2026-11-28)

> **Added 2026-11-28, after the audit.** Corrections were applied later the same day with the owner's
> approval: the registry (see its status history), a notice and markers in the preprint, and notices in the
> dependent summaries. Claims 2 to 11 were then audited as C266
> ([report](PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md)). The sentence "no file of the parent repository was
> changed", the words "nothing applied" and "needs the owner's approval" in section 6 and the limit on claims
> 2 to 11 in section 7 describe the state at the time of the audit. Not every action proposed in sections 5
> and 6 was taken: the preprint was neither withdrawn nor rewritten, and
> `experiments/verify_artifacts.py` was unchanged at that point. The registry rows of claims 24 and 25 were
> changed to U later the same day (registry, status history), on grounds read from their scripts; the table of
> section 5 shows the state at the time of the audit. Pointers in the subproject's `CLAIM_LEDGER.yaml` and
> `CURRENT_STATE_ROUND111.md` were first left out of the public correction; at the closure of the cycle they,
> notes in the pearl registry and the roadmap, and a change of the success message of `verify_artifacts.py`
> were added to it (see `REPRODUCE.md`). The results digest is not part of it, and the whole-repository report
> named in section 5 is not on `main`. Step 6 (sharing outside the repository) was carried out afterwards; its
> record is not part of this change. The 2026-10-15 study cited here is a local study that is not published in
> this repository.
> Line numbers in section 5 refer to the files before the correction (for the ledger and state files: to the
> working branch).

Audit only: no file of the parent repository was changed. Paths are relative to the parent repository
unless stated. Registration and predictions:
`tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/claim.md` (not blind: the code, the committed results
and the 2026-10-15 rerun were read first). One context-blind review returned WEAKENED on the first
version; its findings are applied here.

## 0. Result

The three regimes of the phase diagram are not supported. Most of the numbers are in the committed
files; the test that produced them cannot tell whether two spectra come from the same geometry.

| statement | verdict |
|---|---|
| 12: flat against curved, 100% | CONFIRMED-AS-NUMBER-ONLY for W >= 1; the reading is unsupported |
| 13: curved pair degrades, 33 to 67% | numbers present (W = 20, 15); the label "degraded" CONTRADICTED by the file and unreachable by construction; reading unsupported |
| 14: curved pair erased, 0% | CONFIRMED-AS-NUMBER-ONLY (W = 25, 30); reading unsupported |
| paper, method description | NEEDS CORRECTION: wrong on which eigenvalues are used (all scripts) and on the sample sizes behind the phase table |
| paper, results table | NEEDS CORRECTION: one row omitted, two regime labels wrong |
| paper, three regimes | CONTRADICTED as a set of three: the middle regime is contradicted, the other two are unsupported |
| registry 15, 16 and paper: same-geometry 100%, false positives 0% | quoted values are not in the current committed file; the test cannot measure them |
| registry 17: curved pair degrades | NOT REPRODUCIBLE: the same test code has produced both outcomes |

"Reading unsupported" is weaker than "false": nothing here shows that these geometries can or cannot
be told apart under noise.

## 1. Evidence from committed files (no new run needed)

Reproducible with `result_history.py` and `rewrite_commit_diff.py` in the experiment folder (output in
`logs/`). Commit cb81e23 also changed the phase script's two-feature rule (it now uses the distance and
the dimension estimate).

1. **No cell was ever "degraded".** The three committed versions of
   `experiments/20260629-phase4b/phase4b_results.json` (cc5ed77, 7add795, cb81e23) contain only
   `recoverable` and `erased`. The paper's "67% degraded" (W = 15) and "33% degraded" (W = 20) are
   `erased` cells. With at most three seeds the accuracy is 0, 1/3, 1/2, 2/3 or 1, and `degraded`
   requires a value from 0.70 up to 0.95 (`phase4b_phase_diagram.py`, `phase_cell`): it cannot occur.
2. **The first version is not output of the script.** cc5ed77 was committed before the script existed in
   the history (1ff12d8, two minutes later), is formatted differently from what the script writes, and
   is internally impossible: accuracy 1.0 for the curved pair at W = 0 to 12 with mean distances 0.36 to
   3.20, below the threshold 4. The next commit message reads "actual generated values". The labels
   agree across the versions.
3. **A row is missing.** At W = 18 the curved pair is `recoverable` (accuracy 1.00, two samples),
   between two `erased` cells. The paper's table jumps from 15 to 20.
4. **One class only.** Every pair compares different geometries. No false-positive rate is measured.
   Several flat-pair cells rest on one or two samples.
5. **Shared noise.** `ad(L, W, s)` seeds the noise by s only; both curved operators have 289 nodes and
   receive the identical vector.
6. **Wrong and unstable eigenvalues.** `eigsh(..., which="SM")` asks for values nearest zero, and the
   code keeps the positive ones. The solver is also not repeatable on these matrices: in this audit's
   control the torus matrix compared with itself (identical operator and noise) is called "different" in
   7 of 9, 5 of 9, 4 of 5, 3 of 4 and 3 of 8 trials at W = 8, 12, 18, 20, 25 (1 of 10 at W = 15, none at
   the other levels). The reviewer reproduced
   different returned sets from repeated calls on one matrix.
7. **Distance depends on scale.** `sd` sums histogram densities; its size is the inverse of the bin
   width, so the threshold 4 is not dimensionless.
8. **Flat is not isolated.** The torus operator differs from the curved ones in size (1296 against 289
   nodes), construction (lattice against nearest neighbours) and normalisation.
9. **Method text against code.** The paper's section 2 is assembled from several scripts: 50 x 8 points
   and a random forest with 20 features come from `hard_negatives_suite.py` and `phase4a_*`; 50 x 50
   points for S^2 x S^2 from `phase4d_cross_geometry.py`. The phase table of section 3.3 uses 17 x 17
   points and two thresholds. "Lowest 15 eigenvalues" is wrong for every one of these scripts under
   noise.

## 2. New controls

`audit_phase4b.py` takes the functions from the committed script without running its main block; the
committed result file is unchanged (same SHA-1 before and after; the hashes are not recorded in the logs). Ten seeds per control cell.

| id | prediction | observed | held |
|---|---|---|---|
| Q1 | at least 33 of 36 labels reproduce | 36 of 36 (the study's run: 35; the solver is not repeatable) | yes |
| Q2 | noise on zero matrices of the same sizes gives the committed labels in at least 75% of cells with W >= 15 | 14 of 15, of which 4 are curved cells that are `erased` by construction | yes, weakly for that part |
| Q3 | independent noise raises "different" at W = 25, 30 | shared 1/10, 1/10; independent 9/10, 10/10 | yes |
| Q4 | two samples of one manifold are called "different" in at least half of cases for 1 <= W <= 12 | S^3 x S^1: 10/10 up to W = 10, 8/10 at 12 (shared noise); 10/10 at every W > 0 with independent noise | yes |
| Q5 | the fingerprint is mostly not the 15 lowest eigenvalues | curved operators: none of the values used is among the 15 lowest for any W >= 1 | yes |
| Q6 | a common rescaling can change the verdict | factor 16 turns "different" into "same" | yes |

Readings:

- **Flat against curved.** With the graphs removed entirely the two flat pairs are `recoverable` at every
  W > 0, 22 of 22 cells (the range below W = 15 was not registered: exploratory). Noise on matrices of
  1296 and 289 nodes is enough; the shorter noise vector is also a prefix of the longer one, so the
  noise is partly shared there too. Q2 uses an exact solver for the diagonal matrices (the reviewer
  found the committed solver agrees with it on diagonal matrices).
- **Curved pair.** "Erasure" follows from the two operators receiving the same noise (Q3).
- **Specificity.** Two samples of one manifold are called "different" as often as two manifolds (Q4);
  with independent noise "different" is returned almost everywhere. At W = 0 each such entry is a single
  deterministic computation.
- All six predictions held. They were written after reading the code: confirmation of a diagnosis, not
  a blind test.

## 3. Hard-negative tests (registry 15 to 18; paper abstract and 3.6)

- `hard_negatives_suite.py` builds each same-geometry "negative" from the same Laplacian object and the
  same noise seed for both members, so the two matrices are identical. Any difference between their
  features comes from the solver. The test cannot measure false positives on distinct samples.
- The current committed `hard_negatives_results.json`: same-geometry accuracy 0.923, false-positive rate
  0.077, curved boundary `degrades: false`, ablation drop 0.042.
- The registry and the paper quote 1.00, 0.00, "degrades" and drop 0, the values of the earlier file
  (a47948b). That file is formatted differently from what the script writes, so it is not shown to be
  its verbatim output.
- Commit cb81e23 changed the noise grid of the first two tests from [5] to [0, 5, 10, 15, 20] with
  reformatting. The code of the boundary and ablation tests did not change in logic, yet their results
  did (boundary 0.6 and 0.8 to 1.0; ablation drop 0 to 0.042). The likely cause is the solver's
  non-repeatability [INFERRED].
- The registry (2026-06-30) and the paper were not updated.

## 4. The 2026-10-15 study

Its report agrees on reproduction, the scale dependence, the absence of a negative class and the
defective torus spectrum, and finds the legacy design no evidence of recoverability. It separates
S^3 x S^1 from S^2 x S^2 without noise by a different design. That result does not rescue statements
12 to 14.

## 5. What depends on these statements

| dependent | relation | proposed action |
|---|---|---|
| `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md` | built on 12 to 17 | withdraw or rewrite |
| `SPECTRAL_RECOVERABILITY_DISCOVERY_CANDIDATE.md` | claims a literature gap on the JSON; conditional plan for a benchmark paper | mark superseded |
| `PHASE4_GEOMETRY_RECOVERABILITY_SYNTHESIS.md`, `PHASE4_REPRODUCTION_AUDIT.md` | summaries | mark superseded |
| `REPRODUCE.md`, `REPRODUCIBILITY_MANIFEST.md`, `experiments/README.md` | say reproduced and verified | correct |
| `experiments/verify_artifacts.py` | checks structure only; passes with any labels | state its scope or extend |
| `experiments/20260708-phase4e/PHASE4E_MVP_REPORT.md` and `phase4e_*` | reuse the three-phase pipeline | not audited |
| scripts of claims 2 to 11 (`phase4a_*`) | same solver call, distance and seeding pattern | share the defect pattern; not audited |
| claim 25 (`phase4d`) | same solver call; the study reports the 3 of 3 verdict survives a corrected distance, torus fingerprint spurious | restate (done later: marked U, see the note at the top) |
| claim 24 (`phase4c`) | same operator; the study reports the verdict unchanged | note (later marked U, see the note at the top) |
| the whole-repository research audit of 2026-08-30 (not on `main`; its line 117), `reports/PROJECT_CLAIM_LEDGER_360_ROUND1.md` (lines 5, 86) | record the track as closed | pointer to this audit |
| this subproject: `CLAIM_LEDGER.yaml` (note near line 4982: the track has "closed, non-controversial verdicts"), `CURRENT_STATE_ROUND111.md` (line 24), the results digest of 2026-11-17 (not on `main`; its line 37) | repeat the closed status | pointer to this audit |
| mathematical core document, archive catalogue, pearl registry row (this subproject) | mention it | pointer only |
| parent `CLAUDE.md`, recoverability line | summarises a different null result (physics hypotheses) beside the registry | not audited here |

## 6. Correction plan (proposed; nothing applied)

1. Keep all data and scripts; add, do not overwrite.
2. Registry: mark 12 to 14 "number only, reading unsupported" (13 also "label wrong"), 15 and 16
   "not measured by this test", 17 "not reproducible", each linking this audit and the study; mark 2 to 11
   "under audit"; remove the header "all subsets verified".
3. Paper: put a withdrawal note at the top and remove "all claims verified". Rewrite only if a new study
   is wanted, on the study's design.
4. Discovery candidate and phase 4 summaries: mark superseded; add pointers in the dependents above.
5. Audit claims 2 to 11 before any further citation.
6. Check whether the paper or its numbers were shared outside the repository, and correct if so. This
   audit did not establish that.

Each step needs the owner's approval.

## 7. Limits

One auditor and one same-model review round; the corrected text was not reviewed again. Controls use ten
seeds, so counts are given without intervals. The solver's instability means repeated runs can change
individual counts. Claims 2 to 11 and the later phase 4 scripts were not audited.

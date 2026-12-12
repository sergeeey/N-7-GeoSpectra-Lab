# Audit of parent registry claims 2 to 11 (C266, 2026-11-28)

The audit itself changed no row, number or text of claims 2 to 11 (corrections were applied afterwards,
section 5). Paths are relative to the parent
repository unless stated. Registration and predictions:
`tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/claim.md` (not blind: the scripts and committed results were
read first). One review by a context-blind agent of the same model family returned "pass with required
fixes" (verdict for the ledger: weakened) on the first version; its findings are applied here and this
version was not reviewed again.

## 0. Result

Several numbers can be recomputed. None of claims 2 to 9 shows that a method recognises geometry: where two
inputs are labelled "same" they are one operator with one noise seed, or there is no such pair at all. The
spectral density rule, run here on two independent samples of one curved geometry, calls them distinct in
all 86 counted cases (at W = 0 one comparison per manifold is repeated for each of the ten noise seeds).
The torus has one construction; its 35 pairs differ only in noise and are also all called distinct.

No committed test compares two independent samples of one geometry. The one test in which the two members
of a "same" pair receive different noise seeds (claim 10) reads near chance.

| claim | recorded | what was found | verdict |
|---|---|---|---|
| 2 spectral density 99.2% | L1 reproduced | recomputed 130 of 131 (99.2%); no "same" pair in the design; the rule calls independent samples of one curved geometry distinct in 86 of 86 counted cases | CONFIRMED-AS-NUMBER-ONLY; reading unsupported |
| 3 ensemble overall 76.5% | L2 | recomputed 99 of 131 (75.6%); independent same-geometry samples called distinct in 81% (S^3 x S^1) and 67% (S^2 x S^2), torus pairs under noise only in 51%; the preprint attaches a bootstrap 95% interval, for which the script has no code | CONFIRMED-AS-NUMBER-ONLY (within 1 point); reading unsupported |
| 4 validation 6/7 + 1 note | L1 | check 2 cannot fail (trains on one class); check 3 contains only "different" pairs, so it measures no false-positive rate and an always-"different" rule passes it; check 4 repeats the number of check 1; check 6 picks its threshold on the test set. In the script of 2026-06-29 (061ee03; the same patch as 8c9c933 on `main`) checks 4 and 7 print PASS unconditionally and check 2 scores on its own training data | NOT MEASURED BY THE TEST |
| 5 ML OOD W <= 10, 98 to 100% | L2 | recomputed 98.3, 91.7, 88.9% at W = 1, 5, 10: within the registered 10-point tolerance, below the quoted range at W = 5 and 10; "same" pairs are identical matrices | NOT MEASURED BY THE TEST (geometry recognition) |
| 6 ML OOD W = 20, 62.5% | L2 | recomputed 57.9% (38 pairs against 40): within tolerance, exact value not matched | NOT MEASURED BY THE TEST |
| 7 salvaged 80% | L2 | first committed results file 0.800; current file 0.700 with the same split and settings, and its stored verdict flipped | NOT REPRODUCIBLE |
| 8 two features 100% | L1 | the 1.000 of the first results file comes from a test trained and scored at W = 0 only (df1ac02), where "same" pairs are identical matrices; the preprint's "at W = 20" is contradicted by that code. The current design (scored at W = 20) gives 0.833 | CONTRADICTED ("at W = 20"); the 1.000 is NOT MEASURED BY THE TEST under noise |
| 9 k = 30 at W = 20, 86.7% | L2 | first file 0.867; current 0.900 with the same split and settings | NOT REPRODUCIBLE |
| 10 threshold, different seeds, 48.3% | L1 | first file 0.483 (one sample per manifold, noise seeds differ); current file 0.464 from a changed design (one sample per seed, still shared by both members); both near chance | exact value NOT REPRODUCIBLE; the qualitative reading (the threshold does not carry over to independent noise seeds) is not contradicted |
| 11 multiclass 15.8% | L2 | no script and no artefact in any commit | NOT VERIFIABLE FROM COMMITTED FILES |

Levels "L1" and "L2" in the registry are therefore not backed for claims 2 to 9, nor the exact value of
claim 10. The registry still showed them at the time of the audit (see section 5).

The files holding the first values of claims 7 to 10 are not formatted the way the script writes them
(lists on one line, a literal dash), so they are not shown to be verbatim script output.

## 1. Registered predictions

| id | prediction | observed | held |
|---|---|---|---|
| P1 | rates within 5 points of 99.2% and 76.5% | 99.2% and 75.6% | yes |
| P2 | spectral density rule calls independent same-geometry samples distinct in at least 80% | curved, independent samples: 86 of 86 counted; torus, noise only: 35 of 35 | yes |
| P3 | matrices identical exactly when the label is "same" | yes at every noise level for seed 42; for the other seeds it follows from the code, which gives both members one seed | yes |
| P4 | classifier within 10 points of 100, 100, 98, 62.5% | 98.3, 91.7, 88.9, 57.9% (largest gap 9.1) | yes, narrowly at W = 10 |
| P5 | classifier labels independent same-geometry pairs "same" in at most 20% | pooled 30 of 107 (28%); by noise level 33, 17, 4, 70% | **no** |

P5 failed and is reported as failed. The pattern behind it: at W <= 10 the classifier called almost all
independent pairs of one curved geometry "different" (0 of 20, 5 of 20 and 1 of 19 "same" at
W = 1, 5, 10), while at W = 1 it called all ten torus pairs "same" (one construction, noise differs) and
at W = 20 it called 14 of 20 curved pairs "same", where its accuracy on the committed design is itself
57.9%. The control therefore does not show one uniform behaviour. It does not rescue claim 5: the design
being scored contains no pair of distinct samples with the label "same".

## 2. Evidence from committed files

- `phase4a_ensemble_full.py` compares only different geometries.
- `phase4a_ml_classifier_ood.py`, `phase4a_validation_minimal.py` and the first three tests of
  `phase4a_crucial_experiments.py` build a "same" pair from one operator and one noise seed.
- One sample per curved manifold is used, except in the current version of the fourth crucial test
  (since cb81e23), which draws one sample per seed; even there both members of a pair share it.
- The threshold on the density distance (4) was chosen on test data and was already present in the
  version of 2026-06-29, before the phase diagram that reused it.
- The artefacts behind claims 2, 3, 5 and 6 (`phase4a_ensemble_results.json` and `phase4a_ml_ood.json`,
  which the scripts write to the `data` folder) are in no commit.
- `data/validation_minimal.json` first appears on 2026-07-02, in a commit that also changed the script's
  features and checks. The numbers of the 2026-06-29 run survive in `PHASE4_REPRODUCTION_AUDIT.md`; its
  JSON does not.
- `experiments/20260629-crucial-experiments/crucial_results.json`: registry rows 7 to 10 match its first
  version (df1ac02). The commit of 2026-07-02 (cb81e23) changed the split of the two-feature test, the
  sampling of the fourth test and the way the baseline is computed, and the values changed; the registry
  was not updated.
- All scripts call `eigsh(which="SM")`, which under noise does not return the lowest eigenvalues. The
  solver is not always repeatable (C264, on the phase diagram matrices; in the review of this audit two
  calls on the torus at W = 20 returned different sets, while other matrices repeated).

## 3. New controls

`audit_phase4a.py` extracts functions and constants from the committed scripts without running their
top-level code, and adds one comparison the committed designs lack: a second sample of the same manifold
(sample seed shifted by 1000) with its own noise (noise seed shifted by 1000). The SHA-1 of two committed
result files was recorded before the run (`tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/logs/sha1_before.txt`). The recorded values are those of the Windows working copies, which have CRLF line endings; the committed files have LF endings, so their SHA-1 differs, while the content matches the recorded values once line endings are converted. One process, two threads, 677 s. Output:
`results_audit_phase4a.json`.

SHA-1 of the two files as committed, added 2026-11-29 (the log is kept as written; converting these bytes to
CRLF endings gives the values in the log):

| file | SHA-1 of the committed bytes | value in the log (CRLF) |
|---|---|---|
| `data/validation_minimal.json` | `6128f786d68aa39b874a32c6fddbef23ff1eb387` | `a0ce9a1229a214750f0f1eff20e6fce0fa06b8a8` |
| `experiments/20260629-crucial-experiments/crucial_results.json` | `374ae58c905217fd47f748c4777f58760912193f` | `a4f22864d11502d78fe2e3539cc83314676a2e92` |

To check: `git show HEAD:data/validation_minimal.json | sha1sum`.

Pair counts are below the nominal ones because the committed fingerprint function returns nothing when the
solver does not converge or fewer than three positive eigenvalues come back (the torus at W = 20 in
particular).

## 4. What this does not show

1. Not that these geometries cannot be told apart, with or without noise.
2. Nothing about claims 1, 19 to 22, 24 and 25.
3. Checks 1, 5 and 7 of the validation suite were not re-run; the statements on checks 2, 3, 4 and 6 come
   from reading the code.

## 5. Handling, applied 2026-11-28 with the owner's approval

Claims 2 to 9 are marked U in the registry; claim 10 is L2 as a negative observation about noise seeds, with
both values; claim 11 is L3, not verifiable. The original rows are kept in the registry's status history.
The preprint text is unchanged; a notice covering C264 and C266 was added at the top, and sections 3.2
and 4 carry a C266 marker.

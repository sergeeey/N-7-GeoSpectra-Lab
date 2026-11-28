# Repository check: both test suites and ruff (2026-11-28)

Scope: the whole repository with the pending corrections (claims 2 to 17, audits C264 to C266, protocol
C267) in the working tree. Nothing found here was fixed. Tool versions: Python 3.13.2, pytest 8.4.2,
NumPy 2.3.4, SciPy 1.16.3 (scipy-openblas), ruff 0.17.2; 24 logical processors.

## 0. Result

| check | result |
|---|---|
| `pytest tests/` in the parent root | 517 passed, **1 failed**, 2 warnings (1 h 35 min) |
| `pytest tests/` in `tom_s3_spinor_toy` | 2585 passed, **1 failed**, 4 skipped, 5 warnings (10 min 29 s) |
| `ruff check .` (no fixes applied) | **1017 findings in 394 files**; none in a file changed or added by the pending work |
| claim ledger lint and its tests, rerun after the last text edits | 248 claims, 0 errors, 3 advisories; 49 tests passed |
| `correspondence/tom_line_check.py` | 21 unchanged, 2 not checkable, no row needs a ledger entry |

Both suites were run one after the other with `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and
`MKL_NUM_THREADS` set to 2. The set of changed files reported by git was the same before and after the
run. Some review edits to text files were applied after the suites had started.

## 1. Test failures

### 1.1 The result of one parent-root test depends on the number of linear algebra threads

`tests/test_s2_s1_product.py::test_compare_localization_gate_v3_w8_anchor_ring_is_fragile_or_window_sensitive_not_fail`
expects `window_robust_pass` and obtained `fragile_pass`.

The single test was then run alone three times:

| thread setting | result |
|---|---|
| 2 | failed |
| 1 | failed |
| default (variables not set) | passed |

- The failure in the full run was produced by the thread setting chosen for that run. Under the default
  setting only this one test was rerun, not the suite.
- The same seed and parameters give a different classification under different thread counts, so the
  test does not fix a reproducible property. Its docstring records an earlier window sensitivity as
  resolved on 2026-05-15; that does not hold across thread settings.
- Possible cause, not tested: the code uses a dense symmetric eigensolver, and if the spectrum has
  degenerate eigenvalues the basis returned inside each of them, and with it a per-state localisation
  measure, can change with the thread count. The projector measure introduced for Gate 4C (commit
  8b46c17) was meant for that kind of dependence.
- The test and the module it calls are not touched by the pending work (neither has changed since commit
  cb81e23, 2026-07-02).
- Other results that rest on per-state localisation values were not checked for the same dependence.

### 1.2 The guard against a bare coupling symbol fails in the subproject

`tom_s3_spinor_toy/tests/test_g79a_lambda_identity_audit.py::test_no_new_ambiguous_lambda_usage` reports
two occurrences, lines 6 and 9 of `scripts/gate4c_projector_ipr.py`. Both are in the module docstring,
where the word denotes an eigenvalue. The file was added in commit 8b46c17 (2026-11-05), is not on
`origin/main`, and is not touched by the pending work. The project rule forbids the bare word in new
code, so the guard is doing what it states; either the docstring or the guard's list of known contexts
needs a change, which is not made here.

## 2. Warnings and skips

- `PytestUnknownMarkWarning`: the marker `slow` is not registered; used at line 122 of
  `tests/test_s2_s1_product_discretized_ipr_smoke.py` and of
  `tests/test_s3_s1_product_discretized_ipr_smoke.py`. A run that deselects `slow` relies on an
  unregistered name.
- `PytestReturnNotNoneWarning`, 5 cases: the tests `G1` to `G5` in
  `tom_s3_spinor_toy/tests/test_g75_triality_independence.py` return a dictionary. What they check was
  not reviewed.
- 4 skipped tests in the subproject suite; their names and reasons were not collected.

## 3. Ruff

| area | findings |
|---|---|
| `tom_s3_spinor_toy/experiments` | 442 |
| `tom_s3_spinor_toy/tests` | 216 |
| `scripts` | 149 |
| `cc_toy_lab` | 65 |
| `tests` | 58 |
| `experiments` | 38 |
| other files of `tom_s3_spinor_toy` | 49 |

All findings are in tracked files. Most frequent codes: I001 305,
RUF100 158, F541 81, RUF059 71, F401 49, UP031 36, RUF046 31, C401 31, F841 26. ruff marks 676 findings
as automatically fixable. No fix was applied: a mass rewrite would change files behind committed results.

Findings that can affect behaviour, listed by location:

- F821, `tom_s3_spinor_toy/tests/test_g55_two_flux_2d.py` line 298: undefined name `V_flux_min` inside an
  assertion message. If the assertion failed, a `NameError` would replace the message.
- F811, `cc_toy_lab/compactification/p13h_integral.py` line 32 (`ConventionId` redefined) and
  `experiments/phase4a_validation_minimal.py` line 230 (`sp` redefined).
- E722, bare `except`: `experiments/phase4a_ensemble_full.py` lines 87 and 104,
  `experiments/phase4a_ml_classifier_ood.py` line 49. At line 87 it turns any solver error into a missing
  fingerprint without a message; these scripts belong to the claims audited in C264 and C266.

## 4. Not covered

No type check, no run of the scripts under `experiments/` beyond what the tests import, no full parent
suite under the default thread setting, and no search for further thread-dependent results.

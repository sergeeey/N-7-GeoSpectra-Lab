# Final set of the public correction: 34 files (revised 2026-11-29)

Companion of `PUBLICATION_PLAN_CLAIM_CORRECTIONS_2026-11-28.md`. Nothing was pushed, merged or branched, and the
changes of the closure are not committed. The earlier set of 29 files (tree `7372f282`) is superseded.

## 1. Identity of the set

| item | value |
|---|---|
| base: `main` on the remote | `40ae3f402bbc829c1bb4a53b5d71d122d7123bbc` (confirmed with `git ls-remote` on 2026-11-29) |
| tree of `main` plus the 34 files | `4f343678dc3ba9089d526c93f3c48a389606536c` |
| patch | `.claude/checkpoints/publication_2026-11-29/public_correction.patch` in the repository root: a local, git-ignored file |
| SHA-256 of the patch | `7d292fd2cebf28e2501faa513fb17c5e6987a74df5ba6121cc3eb5ead3aa2dee` |
| size of the change | 34 files changed, 3147 insertions(+), 26 deletions(-); 15 modified, 19 added |
| content | 25 files as in `e635820`; 4 edited at closure; 5 added at closure, of which 3 are `main`'s versions with one note each and exist in no commit |

**The patch is the deliverable.** The tree is referenced by no branch and may be pruned by git. If the patch file
is lost, the three `main`-based files have to be rebuilt.

## 2. Checks on this tree

| check | result | note |
|---|---|---|
| patch on a clean temporary index of `main` | gives the same tree | `git apply --cached`; not tried in a worktree |
| lines of `main` no longer present verbatim | only in `experiments/verify_artifacts.py` (code) and one pearl row, kept as the start of the longer row | every line of the other 13 modified files of `main` is still present |
| Markdown links in added lines | none broken | |
| privacy scan of the one-commit change | 0 findings, 0 warnings | names and patterns only |
| the workflow of `main` (identity audit) | 5 passed | export with all files of the tree in its index |
| `pytest tests/` of the subproject on the exported tree | 2524 passed, 4 skipped, 0 failed | Windows, Python 3.13.2, two linear algebra threads; not the Linux runner |
| parent-root tests | not run | no file under `tests/` names a changed file; one globs only its own output folder |
| `ruff check` on the Python files of the set | no findings | |
| `verify_artifacts.py` on the exported tree | `SOME ARTIFACTS MISSING OR INVALID`, exit code 1 | expected: the phase 4C and 4D result files are in no commit. On `main` today it prints the same line and exits 0 |
| both output branches of the changed verifier on a throwaway tree | all files present: exit 0; one removed: exit 1 | run on the final file |
| claim ledger of the set | 123 claims; the linter of the working branch reports 15 errors before and after the note | the note adds none |

## 3. Errors: those already there and those brought by the change

**Present on `main` before this change** (the change repairs only the first and the last row):

| item | state after the change |
|---|---|
| the readings of parent claims 2 to 9, 12 to 17, 24 and 25 | relabelled with reasons; "unsupported" is not "false" |
| the result files of phases 4C and 4D are in no commit | unchanged; the verifier fails |
| the verifier expects keys the phase 4D script does not write | unchanged, stated in `REPRODUCE.md` |
| 15 ledger lint errors (rule set of the working branch) | unchanged |
| control table of `docs/ROADMAP.md` and `docs/CLAIMS_AND_CAVEATS.md` contradicted by raw run files that are in no commit | unchanged; the roadmap receives only the unrelated note |
| the verifier exits 0 when files are missing | repaired (exit 1) |

**Brought by the change:**

| item | handling |
|---|---|
| 6 paths quoted in added lines are absent from the tree: `experiments/20260629-phase4c/phase4c_results.json`, `experiments/20260629-phase4d/phase4d_results.json`, `data/phase4a_ensemble_results.json`, `data/phase4a_ml_ood.json`, `reports/RESEARCH_AUDIT_WHOLE_REPO_2026-08-30.md`, `docs/RESULTS_DIGEST_2026-11-17.md` | the text says the four result files are in no commit; the two reports are local |
| the two SHA-1 values in the logs match the files with CRLF line endings, not the committed LF files | stated in the C266 report |
| behaviour change: the verifier now returns a non-zero code and checks more | intended; any outside script relying on exit 0 would see a failure |
| the ledger, pearl registry and roadmap of `main` and of the working branch now differ in the same places | a later merge of the branch needs those conflicts resolved [INFERRED] |

Errors made during the closure and corrected before this build: the claim 24 history said a study's solver
observation could not be checked and named too few affected sizes; its status column was stronger than the
grounds; `REPRODUCE.md` called the verifier structure-only next to its new checks; the audit report still said
that the verifier and the subproject pointers were outside the correction.

## 4. Reviews

All by context-blind agents of the same model family; no human review.

1. First version of the 29-file set: WEAKENED; stale statements corrected.
2. After claim 25 was relabelled: WEAKENED, four items; applied or followed by the relabelling of claim 24.
3. Before commit `e635820`: WEAKENED; this description was stale; applied.
4. At closure, on the claim 24 text and the five added files (2026-11-29): both parts WEAKENED; the label
   "unsupported" held; the change of the verifier cannot turn a failing run into a passing one. Thirteen points,
   all applied. The reviewer ran the solver call on an
   operator rebuilt from the script; that observation is quoted in the registry as theirs and was not re-run.

**Not reviewed after the last review:** the edits that answer it (claim 24 history and status, the paper notice,
`REPRODUCE.md`, the verifier docstring, the pearl note, the method-control section of the template), the later edit of
the audit report's opening note, and the rewritten plan, branch decision and this description.

## 5. What blocks publication

1. The owner's approval for each step that leaves the machine (push, pull request, merge).
2. `main` must still be at the base commit; otherwise the set is rebuilt.
3. Nothing of the closure is committed; the plan uses the patch, so a commit is not required to publish, but the
   local documents that describe the set are then recorded nowhere but on this disk.

Not blocking, decided separately: the outdated items on `main` and the old public branches
(`PUBLIC_BRANCH_DECISION_2026-11-28.md`).

## 6. Manifest (git blob of each file)

| file | blob | source |
|---|---|---|
| `CLAIMS_REGISTRY.md` | `f9ba9bfbd218d1b00b5978da4e1b41614b569217` | changed at closure |
| `PHASE4_GEOMETRY_RECOVERABILITY_SYNTHESIS.md` | `1c28ecc82727effef184ab16be1bb1d2a55eaeaf` | unchanged since e635820 |
| `PHASE4_REPRODUCTION_AUDIT.md` | `72f5c9fd687810b4a88eaedd741871afe10890d8` | unchanged since e635820 |
| `REPRODUCE.md` | `7596fc9110d9f105b025e55b86aaa48495b6d548` | changed at closure |
| `REPRODUCIBILITY_MANIFEST.md` | `34566de95344ff3745e482fdb02c69a43a082931` | unchanged since e635820 |
| `SPECTRAL_RECOVERABILITY_DISCOVERY_CANDIDATE.md` | `7b719a448b11f9800fa0834adc803af1e1279994` | unchanged since e635820 |
| `docs/ROADMAP.md` | `a7528b06c26a57e69e20b55091cdb91e78621e12` | main plus pointer note (in no commit of the branch) |
| `experiments/20260708-phase4e/PHASE4E_MVP_REPORT.md` | `73d57dc791d1fcb294d9469380583293d78275e0` | unchanged since e635820 |
| `experiments/README.md` | `e9d2afc4263da83bca99e7662b1df95dafa5ff08` | unchanged since e635820 |
| `experiments/verify_artifacts.py` | `a8b07d2db960a31e49218d5df05bd729163b684c` | branch version, added at closure |
| `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md` | `793398cb9328e15bba4fe083f0c4f3b1e16a6a5b` | changed at closure |
| `reports/PROJECT_CLAIM_LEDGER_360_ROUND1.md` | `1acaff4607e47fba662eaceea02ca8ca040bbfcb` | unchanged since e635820 |
| `tom_s3_spinor_toy/CLAIM_LEDGER.yaml` | `d4d571c2021b70bd6c8ce47ddb647f56e235a3b6` | main plus pointer note (in no commit of the branch) |
| `tom_s3_spinor_toy/CURRENT_STATE_ROUND111.md` | `8937d365396ef3e2a9fdcb0bc3467bc4e5643647` | branch version, added at closure |
| `tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md` | `d6555d4563e6b7ef8ad9f1f88da8a0ed8276d9e9` | unchanged since e635820 |
| `tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md` | `5c95c886c3497e764b83b543e26470f033526cab` | changed at closure |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/audit_phase4b.py` | `bfb5555ff93cd264556ae7892bdfb0e0299e3f52` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/claim.md` | `2f01811a2a1d4f75e285cdae22792bc1ed7c4eb2` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/decision.md` | `4fbe7a7baafc496424ee47ed781ea49022378616` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/estimand.md` | `d81cc83729f96110a4046327216937a589b1c16e` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_audit_phase4b.txt` | `9cb786bd5a0961e417ab226c02e39b57919ee681` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_result_history.txt` | `b53e6e752b3bf18c7274ef13daeb1a3d718022fd` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_rewrite_commit_diff.txt` | `d62a5e92aa8b1058e783706a0817d12762e8a4fa` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/result_history.py` | `f686b3b33aadf9b43c834250b86c655b2731962a` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/results_audit_phase4b.json` | `9645a666bfe29c46d2459d1b3f10953125147cf6` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/rewrite_commit_diff.py` | `0a561f13b137ef38776eff3423c56a7c3ce88ce6` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/audit_phase4a.py` | `b81770c814ab8bdf801e054f8f57bb88d0a91b96` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/claim.md` | `bb1fb64b2539ac4295cb611fb03bf57bd544c8ac` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/decision.md` | `e11f58f4d1b5479858fa00a1160f36159433a632` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/estimand.md` | `d2e49f91a464e7a33bce07db7b205aa98762c4cc` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/logs/run_audit_phase4a.txt` | `1253e462b32e325f8e349abaefa31e5cce9f0247` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/logs/sha1_before.txt` | `4c118639654515b34789218421b22ed920f95a4a` | unchanged since e635820 |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/results_audit_phase4a.json` | `541161248f9c1b92cc67892319e38e58945a999f` | unchanged since e635820 |
| `tom_s3_spinor_toy/pearl_registry/INDEX.md` | `042e834621b6f099e471afaf88a62a2468328a7f` | main plus pointer note (in no commit of the branch) |

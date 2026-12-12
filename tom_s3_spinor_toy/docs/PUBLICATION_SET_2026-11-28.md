# Final set of the public correction: 38 files (revised 2026-11-29, point fixes)

Companion of `PUBLICATION_PLAN_CLAIM_CORRECTIONS_2026-11-28.md`. Nothing was pushed, merged or branched.
Earlier sets (29 files, tree `7372f282`; 34 files, tree `4f343678`; 38 files, tree `d264e6bc`) are
superseded: their patches must not be applied.

## 1. Identity of the set

| item | value |
|---|---|
| base: `main` on the remote | `40ae3f402bbc829c1bb4a53b5d71d122d7123bbc` (confirmed with `git ls-remote` on 2026-11-29) |
| tree of `main` plus the 38 files | `914c4254e7259ac131234637c5e8b81b88a2e7e6` |
| patch | `.claude/checkpoints/publication_2026-11-29_v3/public_correction_v3.patch` in the repository root: a local, git-ignored file |
| SHA-256 of the patch | `f795c17359dab275111754fb3397c59b9b45ff6a4505c062b9284ee3823850d1` |
| size of the change | 38 files changed, 3191 insertions(+), 30 deletions(-); 19 modified, 19 added |
| content | 29 files as in the 34-file build, 5 changed and 4 added by the point fixes; 7 of the files are `main`'s versions with notes and exist in no commit |

**The patch is the deliverable.** The tree is referenced by no branch and may be pruned by git.

## 2. Checks

| check | result | tree it ran on |
|---|---|---|
| patch on a clean temporary index of `main` | gives the same tree | this tree (`git apply --cached`; not tried in a worktree) |
| lines of `main` no longer present verbatim | `experiments/verify_artifacts.py` (code); two manifest rows reworded; one struck-through line each in the roadmap and the claims document; one pearl row, kept as the start of a longer row | this tree |
| broken Markdown links and absent quoted paths in added lines | none | this tree |
| privacy scan of the one-commit change | 0 findings, 0 warnings | this tree (names and patterns only) |
| the workflow of `main` (identity audit) | 5 passed | this tree, exported with all files in its index |
| the two SHA-1 values of committed files and the two values in the log | recomputed from `main`'s objects; the log values are those of the CRLF form | this tree's files, which are `main`'s |
| control run files of the v0.1.22 series | `main` holds 18 case files, all random Hermitian; a search of all commits found no other file of the series | `main` and all local refs |
| later runs of the same controls | `results/gate4c_projector/results.json` (another measure, 2026-11-05) and an aggregate of the v0.1.22 files are on two public branches, not on `main`; not cited by the set | remote branches |
| `pytest tests/` of the subproject on the exported tree | 2524 passed, 4 skipped, 0 failed | the 34-file tree `4f343678`; **not rerun**: the later changes are Markdown files, and a search found no test that names them |
| `ruff check` on the Python files of the set | no findings | the 34-file tree; no Python file changed since |
| `verify_artifacts.py` | `SOME ARTIFACTS MISSING OR INVALID`, exit code 1, as expected: the phase 4C and 4D result files are in no commit | the 34-file tree; the file has not changed since |
| claim ledger of the set | 123 claims; 15 errors of the working branch's linter before and after the note | unchanged since the 34-file tree |

## 3. Errors: those already there and those brought by the change

**Present on `main` before this change:**

| item | state after the change |
|---|---|
| the readings of parent claims 2 to 9, 12 to 17, 24 and 25 | relabelled with reasons; "unsupported" is not "false" |
| the statement that all negative controls were rejected | marked not supported as recorded in five documents; original lines kept |
| the result files of phases 4C and 4D are in no commit | unchanged and stated; the verifier fails |
| the v0.1.22 run files of the scrambled-geometry and broken-Wilson controls are in no commit | unchanged and stated; the contradiction rests on unpublished files |
| the verifier exits 0 when files are missing | repaired (exit 1) |
| the verifier expects keys the phase 4D script does not write | unchanged, stated in `REPRODUCE.md` |
| 15 ledger lint errors (rule set of the working branch) | unchanged |

**Brought by the change:**

| item | handling |
|---|---|
| mentions of six files that `main` does not have | reworded; none is quoted as a path to open |
| the log of C266 holds checksums of CRLF working copies | the log is unchanged; checksums of the committed files are given in the audit report |
| behaviour change: the verifier returns a non-zero code and checks more | intended |
| the published versions of seven files differ from the working branch's | a later merge may need conflicts resolved [INFERRED] |

## 4. Reviews

All by context-blind agents of the same model family; no human review.

1. to 3. On the 29-file set and commit `e635820`: WEAKENED each time; findings applied.
4. At closure, on the claim 24 text and the five added files: WEAKENED; thirteen points, all applied.

**Not reviewed:** the edits that answer review 4, the later edit of the audit report's opening note, and **all of
the point fixes** (sections 1 to 3 above, the notes on the controls, the reworded paths, the checksum table). A
narrow review of the point fixes was attempted and did not run: the repository's iteration guard had closed the
`reviewer` agent after nine verdicts other than approval and asks for the owner's decision. The facts in the point
fixes were checked with commands by their author.

## 5. What blocks publication

1. The owner's approval for each step that leaves the machine (push, pull request, merge).
2. `main` must still be at the base commit; otherwise the set is rebuilt.

Open for the owner, not technical blockers: committing the point fixes; a review of the unreviewed edits;
publishing the raw control run files; the old public branches.

## 6. Manifest (git blob of each file)

| file | blob | source |
|---|---|---|
| `CLAIMS_REGISTRY.md` | `fe1cc5cb8f6e8a6f9fffd9158ccba470bc6a7899` | changed by the point fixes |
| `PHASE4_GEOMETRY_RECOVERABILITY_SYNTHESIS.md` | `1c28ecc82727effef184ab16be1bb1d2a55eaeaf` | as in the 34-file build |
| `PHASE4_REPRODUCTION_AUDIT.md` | `72f5c9fd687810b4a88eaedd741871afe10890d8` | as in the 34-file build |
| `REPRODUCE.md` | `7596fc9110d9f105b025e55b86aaa48495b6d548` | as in the 34-file build |
| `REPRODUCIBILITY_MANIFEST.md` | `2bf2c437a0e9e44b9a3cc21cbabc2d6adb9006c5` | changed by the point fixes |
| `SPECTRAL_RECOVERABILITY_DISCOVERY_CANDIDATE.md` | `7b719a448b11f9800fa0834adc803af1e1279994` | as in the 34-file build |
| `docs/CLAIMS_AND_CAVEATS.md` | `98ab0c2161cae45814906871bae66f8066bafddc` | added by the point fixes; `main` plus notes, in no commit |
| `docs/ROADMAP.md` | `a2c2571442756a369397553b340acdd42f3e3f81` | changed by the point fixes; `main` plus notes, in no commit |
| `experiments/20260708-phase4e/PHASE4E_MVP_REPORT.md` | `73d57dc791d1fcb294d9469380583293d78275e0` | as in the 34-file build |
| `experiments/README.md` | `e9d2afc4263da83bca99e7662b1df95dafa5ff08` | as in the 34-file build |
| `experiments/verify_artifacts.py` | `a8b07d2db960a31e49218d5df05bd729163b684c` | as in the 34-file build |
| `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md` | `793398cb9328e15bba4fe083f0c4f3b1e16a6a5b` | as in the 34-file build |
| `reports/PROJECT_CLAIM_LEDGER_360_ROUND1.md` | `1acaff4607e47fba662eaceea02ca8ca040bbfcb` | as in the 34-file build |
| `reports/S3_S1_NEGATIVE_CONTROLS_RESULTS_v0.1.22.md` | `db04b0136af92952ba7af1e5d9f4f61cf893df82` | added by the point fixes; `main` plus notes, in no commit |
| `reports/SESSION_REPORT_2026-06-03_04.md` | `191ce92fc24e4b54b63a197d6e3f5c2d22e3a877` | added by the point fixes; `main` plus notes, in no commit |
| `reports/WORK_REPORT_2026-06-04_FINAL.md` | `92ee35d828bb76b301d0c60d00fd04ca633db2ff` | added by the point fixes; `main` plus notes, in no commit |
| `tom_s3_spinor_toy/CLAIM_LEDGER.yaml` | `d4d571c2021b70bd6c8ce47ddb647f56e235a3b6` | as in the 34-file build; `main` plus notes, in no commit |
| `tom_s3_spinor_toy/CURRENT_STATE_ROUND111.md` | `8937d365396ef3e2a9fdcb0bc3467bc4e5643647` | as in the 34-file build |
| `tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md` | `1fe1f126049877b09b6665794cded85dc996dec9` | changed by the point fixes |
| `tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md` | `69adf8f48f07c7d7707668a7c205c5bd5753dca4` | changed by the point fixes |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/audit_phase4b.py` | `bfb5555ff93cd264556ae7892bdfb0e0299e3f52` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/claim.md` | `2f01811a2a1d4f75e285cdae22792bc1ed7c4eb2` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/decision.md` | `4fbe7a7baafc496424ee47ed781ea49022378616` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/estimand.md` | `d81cc83729f96110a4046327216937a589b1c16e` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_audit_phase4b.txt` | `9cb786bd5a0961e417ab226c02e39b57919ee681` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_result_history.txt` | `b53e6e752b3bf18c7274ef13daeb1a3d718022fd` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_rewrite_commit_diff.txt` | `d62a5e92aa8b1058e783706a0817d12762e8a4fa` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/result_history.py` | `f686b3b33aadf9b43c834250b86c655b2731962a` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/results_audit_phase4b.json` | `9645a666bfe29c46d2459d1b3f10953125147cf6` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/rewrite_commit_diff.py` | `0a561f13b137ef38776eff3423c56a7c3ce88ce6` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/audit_phase4a.py` | `b81770c814ab8bdf801e054f8f57bb88d0a91b96` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/claim.md` | `bb1fb64b2539ac4295cb611fb03bf57bd544c8ac` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/decision.md` | `e11f58f4d1b5479858fa00a1160f36159433a632` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/estimand.md` | `d2e49f91a464e7a33bce07db7b205aa98762c4cc` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/logs/run_audit_phase4a.txt` | `1253e462b32e325f8e349abaefa31e5cce9f0247` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/logs/sha1_before.txt` | `4c118639654515b34789218421b22ed920f95a4a` | as in the 34-file build |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/results_audit_phase4a.json` | `541161248f9c1b92cc67892319e38e58945a999f` | as in the 34-file build |
| `tom_s3_spinor_toy/pearl_registry/INDEX.md` | `042e834621b6f099e471afaf88a62a2468328a7f` | as in the 34-file build; `main` plus notes, in no commit |

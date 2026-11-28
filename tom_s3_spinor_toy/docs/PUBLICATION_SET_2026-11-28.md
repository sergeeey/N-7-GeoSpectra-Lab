# Final set of the public correction: 29 files (2026-11-28)

Companion of `PUBLICATION_PLAN_CLAIM_CORRECTIONS_2026-11-28.md`. Nothing was pushed, merged or branched.

## 1. Identity of the set

| item | value |
|---|---|
| base: `main` on the remote | `40ae3f402bbc829c1bb4a53b5d71d122d7123bbc` (confirmed with `git ls-remote`) |
| tree of `main` plus the 29 files | `7372f282c69cc8cbaa1aab757a5549db28667983` |
| change | 29 files changed, 3042 insertions(+), 14 deletions(-) |
| content | 19 files as in `af684ea`; 10 edited afterwards, 8 of them in the commit that updated this file |

## 2. Checks

| check | result | what it ran on |
|---|---|---|
| structure | 10 modified, 19 added, no other status; the ten parent files on `main` equal their state before the correction | this tree |
| original wording | 14 lines of `main` removed or moved, all in `CLAIMS_REGISTRY.md`; each is present, verbatim, in the new file | this tree |
| quoted paths in added lines | no broken Markdown link; 6 quoted paths are absent from the tree: `experiments/20260629-phase4d/phase4d_results.json`, `experiments/20260629-phase4c/phase4c_results.json`, `data/phase4a_ensemble_results.json`, `data/phase4a_ml_ood.json`, `reports/RESEARCH_AUDIT_WHOLE_REPO_2026-08-30.md`, `docs/RESULTS_DIGEST_2026-11-17.md` | this tree |
| file hashes written in the logs | the two SHA-1 values match the files after conversion to CRLF line endings, not the committed LF files; the C266 report says so | this tree |
| private patterns in added lines | none; one registry row that is already on `main` matches a name pattern | this tree |
| privacy scan of the one-commit change | 0 findings, 0 warnings | this tree |
| the workflow of `main` (identity audit) | 5 passed | this tree |
| `verify_artifacts.py` | `SOME ARTIFACTS MISSING OR INVALID` (phase 4C and 4D result files are in no commit); stated in `REPRODUCE.md`; the script is not changed | this tree |
| `pytest tests/` of the subproject | 2585 passed, 1 failed, 4 skipped. The failure is the known one (bare-symbol guard on `scripts/gate4c_projector_ipr.py`; the file is not in the set) | working branch; started before the last Markdown edits, after which the guard and ledger-linter tests were rerun with the same single failure |
| `pytest tests/` of the subproject on an exported candidate | 2524 passed, 4 skipped, 0 failed; `main` the same | earlier tree `0796f9b6`, **not rerun** |
| `ruff check .` | 1017 findings, as before; no Python file changed | working branch |
| parent-root tests | not run: no test there reads or scans a changed file (searched by name and by tree-walking calls for the earlier tree) | earlier tree |

Tests ran on Windows with Python 3.13.2, not on the Linux runner, with two linear algebra threads.

## 3. Reviews

All by context-blind agents of the same model family; no human review.

1. First version of the set: WEAKENED. The stale statements were corrected.
2. After claim 25 was relabelled (tree `d7bc5596`): WEAKENED, four items: the hash sentence of the C266
   report; the unreachable expected output of the artifact verifier; one ground for claim 25 that applies only
   under noise; claim 24 left as verified on grounds that also touch it. The first three were applied then;
   claim 24 was relabelled U afterwards on the owner's instruction.
3. Before the commit (tree `3a4279b5` and the companion documents): WEAKENED. The grounds for claims 24 and
   25 were found to match their scripts. To fix: this description was stale. Optional items were applied. One
   of them led to a further correction made after the review: the claim 24 history no longer says that the
   script takes the lowest eigenvalues, and no longer quotes the unpublished study's comparisons, which used
   values that are not the lowest at N = 4 and N = 8.

**The text as committed after the third review was not reviewed again.**

Not changed, deliberately: the frozen pre-registration files; files outside the 29 that still repeat an old
reading (`PUBLIC_BRANCH_DECISION_2026-11-28.md`, section 3).

## 4. Manifest (git blob of each file)

| file | blob | source |
|---|---|---|
| `CLAIMS_REGISTRY.md` | `60a63a2032388a79a81496e3df71c604101309eb` | edited in the commit that updated this file |
| `PHASE4_GEOMETRY_RECOVERABILITY_SYNTHESIS.md` | `1c28ecc82727effef184ab16be1bb1d2a55eaeaf` | as in `af684ea` |
| `PHASE4_REPRODUCTION_AUDIT.md` | `72f5c9fd687810b4a88eaedd741871afe10890d8` | edited in the commit that updated this file |
| `REPRODUCE.md` | `e46afc957449c82d14f82764204b92c9d3ea715e` | edited in the commit that updated this file |
| `REPRODUCIBILITY_MANIFEST.md` | `34566de95344ff3745e482fdb02c69a43a082931` | edited in the commit that updated this file |
| `SPECTRAL_RECOVERABILITY_DISCOVERY_CANDIDATE.md` | `7b719a448b11f9800fa0834adc803af1e1279994` | as in `af684ea` |
| `experiments/20260708-phase4e/PHASE4E_MVP_REPORT.md` | `73d57dc791d1fcb294d9469380583293d78275e0` | as in `af684ea` |
| `experiments/README.md` | `e9d2afc4263da83bca99e7662b1df95dafa5ff08` | edited in the commit that updated this file |
| `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md` | `891a8b4b63c0ba0b779c76c9def3284a027d6d49` | edited in the commit that updated this file |
| `reports/PROJECT_CLAIM_LEDGER_360_ROUND1.md` | `1acaff4607e47fba662eaceea02ca8ca040bbfcb` | as in `af684ea` |
| `tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md` | `d6555d4563e6b7ef8ad9f1f88da8a0ed8276d9e9` | edited in the commit that updated this file |
| `tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md` | `b20ceed9628dbb5b50baabf2357473e02634e955` | edited in the commit that updated this file |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/audit_phase4b.py` | `bfb5555ff93cd264556ae7892bdfb0e0299e3f52` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/claim.md` | `2f01811a2a1d4f75e285cdae22792bc1ed7c4eb2` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/decision.md` | `4fbe7a7baafc496424ee47ed781ea49022378616` | edited after `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/estimand.md` | `d81cc83729f96110a4046327216937a589b1c16e` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_audit_phase4b.txt` | `9cb786bd5a0961e417ab226c02e39b57919ee681` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_result_history.txt` | `b53e6e752b3bf18c7274ef13daeb1a3d718022fd` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/logs/run_rewrite_commit_diff.txt` | `d62a5e92aa8b1058e783706a0817d12762e8a4fa` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/result_history.py` | `f686b3b33aadf9b43c834250b86c655b2731962a` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/results_audit_phase4b.json` | `9645a666bfe29c46d2459d1b3f10953125147cf6` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit/rewrite_commit_diff.py` | `0a561f13b137ef38776eff3423c56a7c3ce88ce6` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/audit_phase4a.py` | `b81770c814ab8bdf801e054f8f57bb88d0a91b96` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/claim.md` | `bb1fb64b2539ac4295cb611fb03bf57bd544c8ac` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/decision.md` | `e11f58f4d1b5479858fa00a1160f36159433a632` | edited after `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/estimand.md` | `d2e49f91a464e7a33bce07db7b205aa98762c4cc` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/logs/run_audit_phase4a.txt` | `1253e462b32e325f8e349abaefa31e5cce9f0247` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/logs/sha1_before.txt` | `4c118639654515b34789218421b22ed920f95a4a` | as in `af684ea` |
| `tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit/results_audit_phase4a.json` | `541161248f9c1b92cc67892319e38e58945a999f` | as in `af684ea` |

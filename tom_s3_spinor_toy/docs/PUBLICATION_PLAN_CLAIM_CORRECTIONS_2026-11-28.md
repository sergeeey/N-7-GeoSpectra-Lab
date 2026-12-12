# Publication plan: correcting the public recoverability claims (2026-11-28, revised 2026-11-29)

Question: can the wrong public statements be updated without pushing the accumulated research commits?
**Yes.** Nothing has been pushed. Every step that leaves the machine needs the owner's approval.

## 0. Checked facts

| fact | how checked |
|---|---|
| the default branch is `main`, at `40ae3f4` | `git ls-remote --symref origin HEAD` (2026-11-28); head confirmed again 2026-11-29 |
| the change is one patch on top of `main`: 38 files (19 modified, 19 added); tree, patch hash and blobs in `PUBLICATION_SET_2026-11-28.md` | built from a temporary index without a branch; the patch re-applied to a clean index of `main` gives the same tree |
| it contains none of the unpushed commits; 29 files come from the closed correction, 5 were added at closure and 4 by the point fixes | the set list |
| seven files (`docs/ROADMAP.md`, `docs/CLAIMS_AND_CAVEATS.md`, three control reports, the subproject's claim ledger and pearl registry) are `main`'s own versions plus notes, so they exist in no commit | diff against `main` |
| privacy scan of the change: 0 findings, 0 warnings | `pre_push_privacy_guard.py --check --range <main>..<candidate>` |
| the only workflow on `main` (identity audit of the coupling symbol) passes on the changed tree, 5 of 5 | tree exported and the test run locally (Windows, not the CI runner) |
| `main` has no branch protection | GitHub API, 2026-11-28 |
| of the commit hashes cited by added lines of the 29-file correction, seven are in the history of `main`; `061ee03` is not, but is public on three other branches | `git merge-base --is-ancestor` and `git branch -r --contains`, 2026-11-28 |

Pushing the working branch instead would publish all its unpushed commits, and a pull request of it into `main` would
fail that workflow: `test_no_new_ambiguous_lambda_usage` fails on it, on the module docstring of
`scripts/gate4c_projector_ipr.py` (see the repository check). The patch does not include that file.

The scanner reports the visibility of the remote as unknown; the repository is public. The scan matches
names and patterns and does not read meaning.

## 1. What the change contains

- Corrected files of the claim audit: `CLAIMS_REGISTRY.md`, `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md`
  (notices and markers only), `REPRODUCE.md`, `REPRODUCIBILITY_MANIFEST.md`, `experiments/README.md`,
  `experiments/20260708-phase4e/PHASE4E_MVP_REPORT.md`, `PHASE4_GEOMETRY_RECOVERABILITY_SYNTHESIS.md`,
  `PHASE4_REPRODUCTION_AUDIT.md`, `SPECTRAL_RECOVERABILITY_DISCOVERY_CANDIDATE.md`,
  `reports/PROJECT_CLAIM_LEDGER_360_ROUND1.md`.
- The evidence they link to: the two audit reports in `tom_s3_spinor_toy/docs/` and the folders of C264 and
  C266 under `tom_s3_spinor_toy/experiments/`.
- Pointers added at closure: `docs/ROADMAP.md`, `tom_s3_spinor_toy/CLAIM_LEDGER.yaml`,
  `tom_s3_spinor_toy/CURRENT_STATE_ROUND111.md`, `tom_s3_spinor_toy/pearl_registry/INDEX.md`.
- The negative-control statement, marked as not supported as recorded: `docs/CLAIMS_AND_CAVEATS.md`,
  `docs/ROADMAP.md`, `reports/S3_S1_NEGATIVE_CONTROLS_RESULTS_v0.1.22.md`,
  `reports/SESSION_REPORT_2026-06-03_04.md`, `reports/WORK_REPORT_2026-06-04_FINAL.md`.
- `experiments/verify_artifacts.py`: the stricter checks of 2026-09-06 (not on `main` before) and a success
  message that no longer says the subsets are verified. It still fails on the committed files.

Left out: everything else in the unpushed commits, including the claim ledger entries, C265, C267, the closure
checkpoint, the method-control rule in the claim template, the note on where the results were published and the
repository check.

## 2. Steps

In PowerShell, from the repository root. The temporary worktree is `E:/tmp/geospectra_claim_correction`.
The patch is a local, git-ignored file; its hash is in the set list.

1. Refresh and confirm that `main` has not moved from `40ae3f4`. If it has, stop: the set must be rebuilt.

```powershell
git fetch origin main
```

```powershell
git rev-parse origin/main
```

2. Confirm the patch file is the listed one.

```powershell
Get-FileHash -Algorithm SHA256 .claude\checkpoints\publication_2026-11-29_v3\public_correction_v3.patch
```

3. Create the worktree and the branch.

```powershell
git worktree add -b fix/recoverability-claims-correction E:/tmp/geospectra_claim_correction origin/main
```

4. Apply the patch and compare the tree with the set list. **If the tree differs, stop.** The re-application
   check was run on a temporary index (`git apply --cached`), not in a worktree.

```powershell
git -C E:/tmp/geospectra_claim_correction apply --index --whitespace=nowarn "$PWD\.claude\checkpoints\publication_2026-11-29_v3\public_correction_v3.patch"
```

```powershell
git -C E:/tmp/geospectra_claim_correction write-tree
```

5. Commit. Message: `docs: mark parent recoverability claims 2-9, 12-17, 24 and 25 unsupported (C264, C266)`;
   in the body name claim 10 (kept as L2), claim 11 (L3), the negative-control note and the verifier change.

6. Scan again; push only if there is no blocking finding.

```powershell
python $HOME/.claude/hooks/pre_push_privacy_guard.py --check --range origin/main..fix/recoverability-claims-correction
```

7. With the owner's approval: push the branch and open a pull request into `main`.

```powershell
git push -u origin fix/recoverability-claims-correction
```

8. After the workflow passes and the owner approves: merge. Then read the registry and the preprint notice on
   GitHub.
9. Remove the temporary worktree, with the owner's approval, after checking that it has no uncommitted file.

A later push of the working branch stays possible. Its versions of the seven files differ from the published ones,
so merging it into `main` afterwards may need conflicts resolved by hand in those files [INFERRED].

## 3. What this does not repair

- **Other public branches keep the uncorrected preprint:** see `PUBLIC_BRANCH_DECISION_2026-11-28.md`.
- **Other outdated statements stay on `main`:** section 3 of that file.
- The old versions remain in the history and in existing clones.
- The preprint text itself is unchanged; rewriting or withdrawing it is a separate decision.
- The workflow on `main` does not run the test suites, so it says nothing about them.

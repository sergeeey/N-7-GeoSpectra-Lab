# Publication plan: correcting the public recoverability claims (2026-11-28)

Question: can the wrong public statements be updated without pushing the accumulated research commits?
**Yes.** Nothing has been pushed. Every step that leaves the machine needs the owner's approval.

## 0. Checked facts

| fact | how checked |
|---|---|
| the default branch is `main`, at `40ae3f4` | `git ls-remote --symref origin HEAD` |
| the ten corrected files that exist on `main` are identical there to their versions before the correction, so copying the corrected versions adds only the correction | blob comparison with `ef5cfee` |
| a one-commit change of 29 files (10 modified, 19 added) on top of `main` can be assembled; line counts and the tree of the current version are in `PUBLICATION_SET_2026-11-28.md` | built as a commit object without a branch, from a temporary index |
| privacy scan of that change: 0 findings, 0 warnings | `pre_push_privacy_guard.py --check --range origin/main..<commit>` |
| privacy scan of the 19 commits unpushed at that time (198 files; more since), for comparison: 0 findings, 1 warning, a false positive (a `@` operator in Python code read as an e-mail address) | `pre_push_privacy_guard.py --check` |
| the only workflow on `main` (identity audit of the coupling symbol) passes on the changed tree, 5 of 5, as it does on `main` itself | both trees exported and the test run locally (Windows, not the CI runner) |
| `main` has no branch protection | GitHub API |
| of the commit hashes cited by added lines, seven are in the history of `main`; `061ee03` is not, but is public on three other branches; none is unpublished | `git merge-base --is-ancestor` and `git branch -r --contains` |

Pushing the working branch instead would publish all its unpushed commits, and a pull request of it into `main` would
fail that workflow: `test_no_new_ambiguous_lambda_usage` fails on it, on the module docstring of
`scripts/gate4c_projector_ipr.py` (see the repository check). The minimal change does not include that file.

The scanner reports the visibility of the remote as unknown; the repository is public. The scan matches
names and patterns and does not read meaning.

## 1. What the minimal change contains

- Ten corrected files: `CLAIMS_REGISTRY.md`, `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md` (notices and
  markers only), `REPRODUCE.md`, `REPRODUCIBILITY_MANIFEST.md`, `experiments/README.md`,
  `experiments/20260708-phase4e/PHASE4E_MVP_REPORT.md`, `PHASE4_GEOMETRY_RECOVERABILITY_SYNTHESIS.md`,
  `PHASE4_REPRODUCTION_AUDIT.md`, `SPECTRAL_RECOVERABILITY_DISCOVERY_CANDIDATE.md`,
  `reports/PROJECT_CLAIM_LEDGER_360_ROUND1.md`.
- The evidence they link to: the two audit reports `tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md`
  and `PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md`, and the folders of C264 and C266 under
  `tom_s3_spinor_toy/experiments/`.

Left out: the claim ledger and state files of the subproject, the note on where the results were published,
the repository check, C265, C267 and everything else in the unpushed commits.
`reports/RESEARCH_AUDIT_WHOLE_REPO_2026-08-30.md` is not on `main`; including it would publish a whole new
report, so it stays out.

No Markdown link added by the change is broken. Six paths quoted as text are absent from `main`: four
result files that exist in no commit (the audit and the registry say so), the whole-repository report above
and `docs/RESULTS_DIGEST_2026-11-17.md` of the subproject.

## 2. Steps

In PowerShell, from the repository root. The temporary worktree is `E:/tmp/geospectra_claim_correction`.

1. Refresh and confirm that `main` has not moved from `40ae3f4`; if it has, repeat the blob comparison.

```powershell
git fetch origin main
```

```powershell
git rev-parse origin/main
```

2. Create the worktree and the branch.

```powershell
git worktree add -b fix/recoverability-claims-correction E:/tmp/geospectra_claim_correction origin/main
```

3. Copy the files from the source commit. Some of the 29 files were edited after `af684ea` (dated notes, the
   findings of the reviews and claims 24 and 25). `docs/PUBLICATION_SET_2026-11-28.md` lists the exact blob of every
   file and marks the edited ones. The source is the latest commit that touched that list: take its hash with
   the first command, put it in place of `SOURCE` in the second and compare the blobs with the list. **If the
   blobs differ, stop:** the edits are then not committed yet.

```powershell
git log --format=%H -1 -- tom_s3_spinor_toy/docs/PUBLICATION_SET_2026-11-28.md
```

```powershell
git -C E:/tmp/geospectra_claim_correction checkout SOURCE -- CLAIMS_REGISTRY.md PHASE4_GEOMETRY_RECOVERABILITY_SYNTHESIS.md PHASE4_REPRODUCTION_AUDIT.md REPRODUCE.md REPRODUCIBILITY_MANIFEST.md SPECTRAL_RECOVERABILITY_DISCOVERY_CANDIDATE.md experiments/20260708-phase4e/PHASE4E_MVP_REPORT.md experiments/README.md paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md reports/PROJECT_CLAIM_LEDGER_360_ROUND1.md tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md tom_s3_spinor_toy/experiments/20261128-c264-parent-claims-audit tom_s3_spinor_toy/experiments/20261128-c266-claims-2-11-audit
```

4. Commit. Message: `docs: mark parent recoverability claims 2-17, 24 and 25 as unsupported or weakened (C264, C266)`.

5. Scan again; push only if there is no blocking finding.

```powershell
python $HOME/.claude/hooks/pre_push_privacy_guard.py --check --range origin/main..fix/recoverability-claims-correction
```

6. With the owner's approval: push the branch and open a pull request into `main`.

```powershell
git push -u origin fix/recoverability-claims-correction
```

7. After the workflow passes and the owner approves: merge. Then read the registry and the preprint notice on
   GitHub.
8. Remove the temporary worktree, with the owner's approval, after checking that it has no uncommitted file.

A later push of the working branch stays possible: once the edits of step 3 are committed there, these files
are byte-identical in both histories.

## 3. What this does not repair

- **Other public branches keep the uncorrected preprint:** `audit/c219-g94-evidence-2026-10-26`,
  `c123-c137-ob1-pipeline-batch`, `feature/results-log-v11`, `fix/code-review-15-findings` and
  `salvage/tom-line-20261123`; `phase4-recoverability-benchmark` carries an older registry. Choices for the
  owner: leave them (visitors see `main` by default), or add a short notice commit to each. Deleting
  branches is not proposed.
- The old versions remain in the history and in existing clones.
- The preprint text itself is unchanged; rewriting or withdrawing it is a separate decision.
- The workflow on `main` does not run the test suites, so it says nothing about them.

# Public branches that carry outdated recoverability statements: decision paper (2026-11-28)

Nothing was pushed, merged, deleted or edited on any remote branch. Facts were read with `git ls-remote`,
local objects and the GitHub API. Every action below needs the owner's approval.

## 0. Recommendation

1. Publish the correction on `main` first (`PUBLICATION_PLAN_CLAIM_CORRECTIONS_2026-11-28.md`).
2. Do nothing on the two branches with open pull requests and on the working branch: they receive the
   corrected files from `main` or from the next push.
3. Add one short notice file on each of the three old branches, pointing to the corrected registry on
   `main`. Delete none of them.

The cost of step 3 is three small commits and pushes. Leaving those branches as they are is defensible: the
repository opens on `main` by default. The choice is the owner's.

## 1. Facts

The repository is public, 0 forks when checked; no tag contains the preprint commit b78a44c.

| branch | last commit | against `main` | outdated files | open PR | commits on no other public branch | local worktree |
|---|---|---|---|---|---|---|
| `main` | 2026-09-01 | | 10 | | | |
| `audit/c219-g94-evidence-2026-10-26` | 2026-10-26 | 3 ahead, 0 behind | 10, same as `main` (API) | #9 | not counted (objects not local) | none |
| `c123-c137-ob1-pipeline-batch` | 2026-11-14 | 167 ahead, 0 behind | 10 as on `main`, plus the whole-repository report | #8 | not counted | none |
| `salvage/tom-line-20261123` (public copy) | 2026-11-23 | 180 ahead, 0 behind | 10 as on `main`, plus the whole-repository report | none | not counted | the primary copy, which has further local commits |
| `feature/results-log-v11` | 2026-07-07 | diverged | preprint, registry (own version) and 6 others | none | 27 | none |
| `fix/code-review-15-findings` | 2026-07-02 | diverged | preprint as on `main`; own versions of the registry and one summary; 4 others | none | 1 | none |
| `phase4-recoverability-benchmark` | 2026-06-29 | diverged | older registry, summaries, experiments index; no preprint | none | 2 | `E:/tmp/phase4_recoverability_benchmark` |

## 2. Per branch

| branch | what happens if nothing is done | options | recommended |
|---|---|---|---|
| `audit/c219-...` (PR #9) | shows the old files until merged or updated; merging it after the correction does not bring them back (it did not change them) | nothing; or merge `main` into it | nothing |
| `c123-c137-...` (PR #8) | the same; its own addition is the whole-repository report, which repeats the closed status of the track and would reach `main` with the merge | nothing; before merging PR #8 add the notice to that report | note in the PR before merging |
| `salvage/...` | public copy stays old until the next push, which publishes all local commits including the correction | push later as its own decision | nothing now |
| `feature/results-log-v11` | old preprint and registry stay readable | nothing; notice file; delete | notice file. Deleting would lose 27 commits |
| `fix/code-review-15-findings` | the same | nothing; notice file; delete | notice file. Deleting would lose 1 commit |
| `phase4-recoverability-benchmark` | old summaries stay readable | nothing; notice file; delete | notice file, from a separate worktree: the existing one is not to be touched without checking its state |

`061ee03`, cited by the correction, is public only on the three old branches; the correction now also names
`8c9c933`, the same patch on `main`. Local backup tags that hold an earlier version of the preprint commit are
not on the remote (`git ls-remote --tags`).

Suggested notice (file `NOTICE_RECOVERABILITY_2026-11-28.md` at the root of the branch):

> The recoverability results on this branch (registry claims 2 to 17, 24 and 25, and the preprint "When geometry
> becomes unrecoverable") were re-examined: claims 2 to 9, 12 to 17, 24 and 25 are not supported by the tests that
> produced them, claim 10 remains as a weaker negative observation and claim 11 has no script. "Unsupported"
> does not mean that these geometries cannot be told apart. See `CLAIMS_REGISTRY.md` and its status history
> on the `main` branch.

The notice must be pushed only after the correction is on `main`; until then it would point to an uncorrected
registry.

## 3. What stays outdated on `main` after the 29-file change

| file | what it still says | why left out |
|---|---|---|
| `experiments/verify_artifacts.py` | prints that all subsets are verified (it checks structure only) | a code change, not part of the audit record |
| `tom_s3_spinor_toy/CLAIM_LEDGER.yaml` | a note that the track has closed verdicts | copying the local ledger would publish every later row |
| `tom_s3_spinor_toy/CURRENT_STATE_ROUND111.md` | repeats the closed status | the local version differs by much more than the note |
| `tom_s3_spinor_toy/pearl_registry/INDEX.md` (a row on information erasure at W >= 15) | builds on the readings of claims 13 and 14, with no pointer to the audit | not part of the audit record; found by the review of 2026-11-28 |
| `docs/ROADMAP.md` | names a cross-geometry transfer protocol "established (Phase 4D)" as a precondition | a planning text; the same review's question |

A one-line note edited against `main`'s own version of each is a separate small decision. History, existing
clones and releases are not changed by any option.

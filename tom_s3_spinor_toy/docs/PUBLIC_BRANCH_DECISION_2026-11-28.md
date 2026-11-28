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

## 3. What stays outdated on `main` after the 34-file change (revised 2026-11-29)

The five files first listed here (the artifact verifier, the subproject's claim ledger, state document and pearl
registry, the roadmap) received pointers and are now in the set. Two statements of the first version of this
section were wrong and were found by running the commands: on `main` the verifier does **not** report success on
the committed files (it prints that artifacts are missing, but exits with code 0), and the local state document
differs from `main` only by the note, not by much more.

| item on `main` | what it says | state of knowledge | why not changed here |
|---|---|---|---|
| `docs/ROADMAP.md` (control table) and `docs/CLAIMS_AND_CAVEATS.md` (line 58), with four reports of v0.1.22 to v0.1.24 | negative controls "correctly rejected", below 16% of the ring reference; control C "CONFIRMED" | contradicted: a local correction of 2026-11-05 and a recomputation of 2026-11-29 from the local raw files give the broken-Wilson control about 1.9 to 2.3 times the ring value | outside this cycle; the raw run files are git-ignored and in no commit, so a published correction would cite evidence a reader cannot open |
| claims 19 to 22 and `experiments/physics_rescue_track.py` | wording broader than the four tested instances | a local change of 2026-09-06 narrows it | these claims were not audited in this cycle |
| `experiments/20260708-phase4e/PHASE4E_V2B_REPORT.md` | "All geometries: RECOVERABLE even at W=20" | not audited | not audited |
| state documents of the subproject (open blockers, status report, ledger) | the state of about July to August | the working branch is far ahead | publishing the research branch is a separate decision |

The local correction of the control table first stated 12 reference values per size; the file read on 2026-11-29
holds 6, and the local text was corrected (it is not part of the set). History, existing clones and releases are
not changed by any option.

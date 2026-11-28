# Review of the stage A results (2026-11-28)

Reviewer: one context-blind skeptic agent of the same model family (the reviewer cycle cap is closed).
Input: the frozen protocol, code, result files, raw fingerprints and the first text of `decision.md`.

**Verdict: WEAKENED.** The numbers of sections 1, 2 and 4 match the files; the statuses and row O6 follow the
protocol. No finding changes a status or the gate.

| # | finding | handling |
|---|---|---|
| 1 | the text omitted that the extrapolation interval, with the reference uncertainty only, lies inside the tolerance | added, together with what that interval leaves out (the study's interval with the fit uncertainty reaches -17.8%) |
| 2 | the raw per-graph measure is almost entirely a common offset that D_shape removes | replaced by the z-scored measure, recomputed in `recheck_stage_a.py` |
| 3 | the independence of the recomputation could not be seen from the folder | script added to the folder; wording limited to the point half-points |
| 4 | the section 6 table omitted Wa and K60, and only Wa isolates the coupling | rows and note added |
| 5 | statements about "the diagonal part" lacked scope (M1 is the diagonal of the window block) | reworded |
| 6 | Wa is only about 2.5 times cheaper; timing sample is narrow | added |
| 7 to 9 | second-seed margin of M2e, "median size", m1 lower than in stage 3 | added |

The corrected text was not reviewed again. Not checked by the reviewer: the bootstrap intervals, the
generation of the fingerprints and the eigenvalues of the blocks, `r9_run.py` and `r9_checks.py` line by line.

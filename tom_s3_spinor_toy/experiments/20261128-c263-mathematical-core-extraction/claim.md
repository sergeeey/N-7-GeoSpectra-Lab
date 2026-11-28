# C263 claim — extraction of the standalone mathematical content

**Date:** 2026-11-28
**FL tier:** Full
**Question type:** descriptive (what mathematics is in the project and what its status is).
**Mode:** reading only at this stage. No large computation, no change of repository structure, no edit
of the preprint, no search for mechanisms producing a target spectrum.
**Registration status:** criteria written before the candidate files were opened; the project's
history was already partly known to the reader, so this is not a blind selection.

## Question

Which accumulated results keep a mathematical meaning if the original physical architecture is dropped
entirely, what exactly do they assume and prove, and which of them could carry a publication?

## Criteria for a core result

- **M1** the statement can be written without any Standard Model notion;
- **M2** a proof or an exact computation is recorded in the repository (numerics alone are marked as
  numerical);
- **M3** the premises and the domain of validity can be stated completely.

## Classes (one per result)

| class | meaning |
|---|---|
| KNOWN | a textbook or literature statement, or an immediate special case |
| APPLICATION | known theorem applied to an object where the reader found no earlier statement; not a novelty claim |
| COMPUTATION | explicit computed data (spectra, ranks, coefficients) not found in the sources checked |
| CANDIDATE | a general statement that may be new; stays unestablished until a literature check |

No result is called new. "Not found" always carries the list of searches.

## Publication candidate

All of: M1 to M3; a class other than KNOWN; a bounded literature check with no covering source; a
reproducible check; content beyond a one-line consequence of a standard theorem.

## Zero-mode question (separate item)

Describe which maps from the space of geometric zero modes to a finite space of states exist under
stated group actions, and which hypotheses each map would need. No map is postulated.

## Kill criteria

| id | condition | consequence |
|---|---|---|
| K1 | a covering literature source is found | class becomes KNOWN |
| K2 | a proof uses a premise taken from the target physics | the result is excluded or restated without it |
| K3 | reading the recorded proof shows a gap | downgrade, state the gap |
| K4 | no result meets the publication criteria | report an empty list |

## What this will NOT mean

1. Not that any listed result is new.
2. Not a verification of recorded computations that are not rerun.
3. Nothing about the separate correspondence line, which is read-only here.

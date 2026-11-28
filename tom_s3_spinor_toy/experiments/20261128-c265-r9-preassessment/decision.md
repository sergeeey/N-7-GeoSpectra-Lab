# Decision C265 — preliminary assessment of the noisy-graph-spectrum study

Ledger: C265_R9_STATUS_UNDETERMINED_PROTOCOL_NOT_PASSED_WEAKENED

**Verdict: assessment recorded, status of R9 undetermined.** Review WEAKENED on the assessment and
FALSIFIED for the first experiment design; the design was rewritten and **not reviewed again**.
Document: `docs/R9_PREASSESSMENT_2026-11-28.md`. No computation was run for this task.

## Kill criteria

- K1 not fired: no theorem found that predicts the threshold in the study's regime (bounded search).
- K2 not fired: no numerical dependence on the legacy pipeline.
- K3 not decided: an experiment is proposed; its cost is not estimated.

## Review findings and responses

| finding | response |
|---|---|
| the proposed simple-spectrum controls are not simple | accepted: boxes with incommensurate sides, untested |
| the first-order model passes at the proposed main size | accepted: main size moved to where it failed |
| decision table incomplete | rows added, order of checks fixed |
| margin growth is a competing explanation of the exponent | accepted, stated |
| theorem remark on degeneracy was cut short | completed |

## Limits

One reader; bounded literature search; the new design has no review; derivations are hypotheses.

## Correction (2026-11-28, after commit ef5cfee)

The pre-assessment omitted that the 60-mode mixing model passed at N = 1156 and N = 2304 on fresh seeds
(-2.6%, +5.7%), that a two-point power law did as well, and the stage 4 result on the extent of mixing.
See the correction block at the top of the document. Status stays undetermined; the open question is
narrower than stated.

# C264 claim — credibility audit of parent registry claims 12 to 14 and the recoverability paper

**Date:** 2026-11-28
**FL tier:** Full
**Question type:** descriptive (do the committed data and code support the written statements).
**Mode:** audit only. Nothing in the parent repository is corrected. The committed result file is not
overwritten: functions are taken from the committed script without running its main block.
**Registration status:** NOT blind. The script, the committed JSON and the 2026-10-15 rerun report were
read before this file. The predictions below were written before the new control runs.

## Statements under test

- S12: "Phase 4B flat-vs-curved 100%" (registry 12).
- S13: "Phase 4B curved degrades 33-67%" (registry 13).
- S14: "Phase 4B curved erased 0%" (registry 14).
- P1 to P4: the paper's method description; its table; the three regimes; the reading "geometry
  fingerprints remain recoverable / become erased under disorder".

## Verdict vocabulary

CONFIRMED / CONFIRMED-AS-NUMBER-ONLY (the number is in the data, the reading is not supported) /
CONTRADICTED / NEEDS-WEAKENING / UNTESTABLE.

## New controls and predictions (written before running)

| id | control | prediction | kill: if wrong |
|---|---|---|---|
| Q1 | rerun of the committed functions, three original seeds | at least 33 of 36 labels agree | the audit cannot speak about the committed numbers |
| Q2 | Laplacians replaced by zero matrices of the same sizes (noise only), same seeds | for W >= 15 the labels agree with the committed ones in at least 75% of cells | the size-and-noise explanation is rejected |
| Q3 | curved pair with independent noise for the two members | at W = 25 and 30 the rate of "different" is higher than with shared noise | shared noise is not what produces "erased" |
| Q4 | same-geometry pairs (two samples of one manifold), committed rule | called "different" in at least half of the cases for 1 <= W <= 12 | the rule has specificity; the 100% rates mean more than assumed |
| Q5 | which eigenvalues the fingerprint uses for W > 0 | in most cases they are not the 15 lowest eigenvalues | the description in the paper stands on this point |
| Q6 | clean pair, both operators multiplied by one constant | the rule's verdict can change with the constant | the metric is scale-free after all |

Seeds for controls: 10 per cell. A rate over 10 trials is reported as a count, with no interval claimed.

## What this will NOT mean

1. Not that spectra cannot separate these manifolds (the 2026-10-15 study measures that with another design).
2. Nothing about registry claims other than those listed and those found to share the same functions.
3. No correction of any file of the parent repository.

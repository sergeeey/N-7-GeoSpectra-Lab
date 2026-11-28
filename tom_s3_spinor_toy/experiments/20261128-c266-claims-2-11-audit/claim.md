# C266 claim — audit of parent registry claims 2 to 11

**Date:** 2026-11-28
**FL tier:** Full
**Question type:** descriptive.
**Mode:** check only. No parent file is edited for claims 2 to 11 in this round. Functions are taken
from the committed scripts by parsing them; no committed script is run and nothing is written outside
this folder.
**Registration status:** NOT blind: the four scripts, the committed result files and their history were
read before this file. Predictions were written before the controls ran.

## Predictions

| id | control | prediction |
|---|---|---|
| P1 | ensemble rules recomputed with the committed parameters | "spectral density" and "all" rates over different pairs within 5 points of 99.2% and 76.5% |
| P2 | the same rules on two independent samples of one geometry with independent noise | "spectral density" calls them distinct in at least 80% of cases |
| P3 | which pairs of the classifier designs are identical matrices | identical exactly when the label is "same" |
| P4 | classifier trained on clean pairs, committed design | accuracy per W within 10 points of 100, 100, 98, 62.5% |
| P5 | the same classifier on independent same-geometry pairs | labels them "same" in at most 20% of cases |

A failed prediction is reported as failed; it is not replaced.

## Verdict vocabulary

As in C264: CONFIRMED-AS-NUMBER-ONLY, CONTRADICTED, NOT REPRODUCIBLE, NOT MEASURED BY THE TEST,
NOT VERIFIABLE FROM COMMITTED FILES.

## What this will NOT mean

1. Not that these geometries cannot be told apart.
2. No correction of registry entries 2 to 11.

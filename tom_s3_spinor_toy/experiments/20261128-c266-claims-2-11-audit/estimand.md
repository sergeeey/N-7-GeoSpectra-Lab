# C266 estimand

Question type: descriptive.

| attribute | value |
|---|---|
| population | registry claims 2 to 11 and the committed scripts and result files they cite |
| intervention | none (audit); the added control is a second sample with independent noise |
| comparator | the committed values, and for "same" pairs the committed construction (one matrix, one seed) |
| endpoint | per claim: recomputed value and one verdict of the fixed vocabulary; per control: the registered rate |
| summary measure | counts and proportions |
| MCID | a recomputed value counts as reproduced when it is within the registered tolerance (5 points for the ensemble rates, 10 points for classifier accuracy) |
| ICE | fingerprint not computable (fewer than three positive eigenvalues): the pair is dropped by the committed function; counts are reported (while-active strategy) |

Statement: we describe, for registry claims 2 to 11, whether the committed files and a recomputation
support the recorded value and reading, and how the committed rules behave on independent samples of one
geometry.

Design detectability: not applicable to the file and code facts (deterministic lookups). The control
proportions rest on at most 10 noise seeds per cell; they are reported as counts without a null claim.

Does not mean: (1) the geometries are indistinguishable; (2) any statement about other claims; (3) any
causal statement about why a particular run gave a particular value.

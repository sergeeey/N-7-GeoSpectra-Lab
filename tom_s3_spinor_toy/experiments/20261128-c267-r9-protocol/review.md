# C267 protocol reviews (before any calibration or validation data)

Reviewer: a context-blind skeptic agent of the same model family as the author. Rounds 2 and 3 used one
reviewer; round 1 used another. This is weaker than a different model or a person.

| round | version | verdict | main findings |
|---|---|---|---|
| 1 | 1 | WEAKENED | the primary contrast was nearly fixed by nested subspaces and seen data; one outcome claimed a necessity already contradicted; point-value thresholds; analysis did not verify frozen files; stage B not locked |
| 2 | 2 | pass with required fixes | censored bootstrap replicates dropped from the deciding tail; a never-crossing model read as uninformative; calibration rule not enforced by the locks |
| 3 | 3 | **PASS** (manifest d38a4c13a2543c28) | all earlier required fixes confirmed; remaining points minor |

## Open minor points, accepted as limitations (changing them would need a new review)

1. The "better than extrapolation" figure can favour a block when the reference half-point is undefined
   (that size is then uninformative anyway); the "both sizes" combination is not computed.
2. The change of error between sizes is not a bound when a point is censored.
3. A censored point estimate does not by itself force an undetermined status.
4. The calibration file is not protected against hand editing between stage A and stage B.
5. **A failed calibration is terminal**: it is deterministic, and the same-class split check has about a
   1% false-alarm chance.
6. Two docstrings still say "v2".
7. The same-class split is a sanity check only; the replication rule "or intervals overlap" admits a ratio
   up to about 1.28.
8. `literature_check.md` was not reviewed and is not frozen.

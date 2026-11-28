# C266 decision

Ledger: C266_PARENT_RECOVERABILITY_CLAIMS_2_9_TESTS_DO_NOT_SUPPORT_READINGS_WEAKENED

**Status:** audit of registry claims 2 to 11 completed. The audit changed nothing; corrections were applied
afterwards, on 2026-11-28, with the owner's approval.
**Report:** [docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md](../../docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md)
**Review:** one context-blind agent of the same model family: pass with required fixes (WEAKENED) on
the first version. Main errors found: claim 10 was described as using independent samples (no committed
test does); the 1.000 of claim 8 comes from a test run at W = 0 only; two parent notes extended
"not supported" to claims 1, 10 and 11. Fixed; the corrected text was not reviewed again.

## Predictions

P1 to P4 held (P4 narrowly at W = 10). **P5 failed**: the classifier labelled independent same-geometry
pairs "same" in 30 of 107 cases pooled, above the registered 20%, with strong variation between noise
levels. It is not replaced.

## Verdicts

2, 3: CONFIRMED-AS-NUMBER-ONLY. 4, 5, 6: NOT MEASURED BY THE TEST (5 and 6 within the registered
tolerance, quoted values not matched exactly). 7, 9: NOT REPRODUCIBLE. 8: the preprint's "at W = 20" is
CONTRADICTED; the 1.000 is not measured under noise. 10: exact value not reproducible, the reading about
independent noise seeds not contradicted. 11: NOT VERIFIABLE FROM COMMITTED FILES.

## Kill analysis

Killed: the readings "geometry is recognised" attached to claims 2 to 9 by these tests.
Not killed: that some method recognises these geometries; the 2026-10-15 study (not published here) reports separation of
S^3 x S^1 from S^2 x S^2 by a different design.
Done on approval: the handling in section 5 of the report.

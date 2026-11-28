# Decision C263 — mathematical core extraction, stage 1

**Verdict: reading stage recorded; no publication candidate meets the criteria** (K4). Document:
`docs/MATHEMATICAL_CORE_2026-11-28.md`.

**Status: completed audit (stage 1). Independent mathematical novelty is not established.**
**Review verdict: WEAKENED.**

Ledger: C263_MATH_CORE_AUDIT_COMPLETED_NO_INDEPENDENT_NOVELTY_ESTABLISHED

## Kill criteria

- **K1 fired.** R2 became KNOWN (Chamseddine and Connes, arXiv:0812.0165, equations 28 to 31), and the
  S^6 index family is classical.
- **K2 fired** for one phrase: the comparison of the C21 sign with observed chirality is dropped.
- **K3 fired** for R3: several recorded steps rest on finite models or inferred unboundedness. Its
  reduction to a standard doubling is this reading's own argument, so no source covers it yet: the
  comparison with the doubling literature is pending and R3 stays APPLICATION, on hold.
- **K4 fired:** the publication list is empty under the criteria; a ranked list of distances is given.

## Checks

`check_s6_index_bott.py` 6/6 (an algebraic identity plus the cited theorem; sign not tested);
`check_s3_torsion_poisson.py` (Gaussian only, no error bound). Both written after the reading.
No recorded computation was rerun.

## Review and its limits

One context-blind skeptic of the same model family: WEAKENED on the first version. Accepted:

| finding | response |
|---|---|
| the index script cannot fail on convention questions | wording narrowed; signed statements left open |
| R2 is an immediate special case | reclassified |
| R3 reduces to a standard doubling | reduction written, status on hold |
| zero-mode section omitted the natural evaluation map | rewritten: it lands in the fibre of the operator's own bundle |
| proposed C23 note read as a failure of existence | reworded |
| factorisation, not curvature, is behind C252; half-point is relative; index three only for irreducible twists | corrected |

The reviewer's remark that the 32-state table is essentially the fibre was not adopted as stated: the
zero mode lives in the fibre of the twisted bundle on S^6, the table in the fibre of the product spinor
bundle. The corrected text was not reviewed again. The survey of the parent repository was delegated;
three of its claims were re-checked. An advisor model with the session history steered the checks and
is not an independent review.

## What this result does NOT mean

1. Not that any listed result is new, nor that none of the project's material could become publishable.
2. Not a verification of recorded computations.
3. No edit of the preprint, registry, ledger or any earlier decision.
4. Nothing about the separate correspondence line.

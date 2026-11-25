# Decision C253 — chirality on S^3 x S^6 beyond the C252 premises

**Verdict:** candidate A: the index formula is reproduced numerically for the converged cases
(SUPPORTED, QUALIFIED). The pre-registered PASS is **not discriminating**: its rule is now known to
certify wrong indices, so the support rests on the higher-cutoff study (partly post hoc). This verifies known
mathematics on a model that is not a 13D Lorentz-covariant theory. Candidates B and C: not tested.

Ledger: C253_SUBELLIPTIC_S3_OPERATOR_HAS_NONZERO_INDEX_OUTSIDE_ELLIPTIC_VANISHING_ALTERNATIVE_MODEL

## Level 1 — screening result (strict continuations)

For a closed internal manifold of odd dimension, an elliptic *differential* internal operator has
index zero, for any bundles (see `source_register.md`; the equivariant version for a connected
group is [INFERRED]). So no strict continuation (13D, closed S^3 x S^6, elliptic differential
internal operator: other spinor content, torsion, flux, twisted bundles, warping, kinks) gives a net
integer number of chiral zero modes. A mod-2 invariant under a reality condition is not examined.
This extends C252 in the integer-index direction; it is a textbook theorem applied, not a new one.

## Level 2 — three candidates, by the dropped hypothesis

| | drops | class | status |
|---|---|---|---|
| A: Heisenberg-elliptic operator on the Hopf contact structure of S^3 | ellipticity | alternative model | tested (below) |
| B: extra circle, S^3 x S^1 x S^6, winding background | odd dimension | admissible extension (14D) | not tested; K-theoretically the same data as A (Baum-van Erp cycle on X x S^1) |
| C: orientation-reversing quotient or boundary on S^3 | closedness | admissible extension | orientation-reversing quotient screened [INFERRED]: no massless bulk modes on the round S^3; general boundary conditions not screened |

## Level 3 — check of candidate A

P = Delta_H + (beta + alpha g)(iT) on S^3. Predicted |index| = number of odd integers inside the
disc (centre beta, radius |alpha|).

1. Pre-registered run (`claim.md`, J = 8, 12, 16): 10/10 cases match, including the discriminating
   ones (same sign for +-1; 2 rather than 0 for two enclosed integers; 0 for winding around no odd
   integer; sign flip for g^dagger; 0 for both elliptic controls). `logs/run_subelliptic_index_s3.txt`.
2. Blind skeptic (independent monomial discretisation, no sector restriction): reproduced P3, P5,
   P7, E8; found off-table cases where the pre-registered rule gives a wrong index and marks it
   conclusive (finite-cutoff counts below a fixed 1e-3 are only lower bounds on each kernel, and
   their difference is not a bound).
3. Convergence study (`addendum_convergence.md`, written before the run; `logs/run_conv.txt`):
   (1, 0.5) 1; (0, 2) with g^2: 4 from J = 40; (2, 1.5): 2 from J = 28; (1.6, 0.5): 0; (2, 0.5): 0.
   (0, 3.5) was UNRESOLVED at J = 72 under the written rule (a pair still falling, 3.1e-3); an
   extension to J = 80 and 96, decided after seeing that, gives 4 (`logs/run_q7_extension.txt`).
   All these agree with the formula. H_formula (a stable other integer) was not observed. The study
   looks only at charge sectors |Q| <= 11/2; the others are assumed empty (spot-checked by the
   skeptic at small J only). The table cases (-1, 0.5), (0, 2), (3, 0.5), g^dagger and the controls
   come from the pre-registered J <= 16 run only and were not re-converged.
4. Not resolved: complex beta cases (1 + 0.6i, 1 + 0.8i) reported by the skeptic as still moving;
   the project script uses a plain transpose for P^dagger and is valid for real beta, alpha only.

## Charges of the zero modes (`scripts/zero_mode_charges.py`, `logs/run_zero_mode_charges.txt`)

The background g leaves one conjugation U(1) (charge Q = q + m - a) of the operator. Net charges of
ker P minus ker P^dagger: (1, 0.5): {+1/2}, sum Q^3 = 1/8; (2, 1.5): {+1/2, +3/2}, sum Q = 2, sum Q^3 = 7/2;
(0, 3.5) and (0, 2) with g^2: charges symmetric in +-Q, both sums 0. So for (1, 0.5) (sum Q = 1/2) and (2, 1.5) the
zero modes of P alone carry sum Q and sum Q^3 different from 0; **this would have to be cancelled
elsewhere if this U(1) were gauged** (other charged fields, Green-Schwarz terms and the S^6 factor
are not included; whether it is gauged is not established). Where the sums vanish, the charges pair
as q and -q: this U(1), the only symmetry identified, allows a fermion-number-violating mass, so it
does not protect the index.

## Candidate C, orientation-reversing quotient screened from known facts [INFERRED, nothing run]

An orbifold spectrum is the invariant subspace of the covering spectrum: a projection removes modes
and never adds them. The round S^3 Dirac operator has no kernel and D^2 on the product is at least
(3/2)^2, so an orientation-reversing quotient of the round untwisted S^3 gives no massless bulk
fermion at all. The interval counterexample works because the circle has a zero mode. C stays alive
only (a) with an S^3 factor that has a kernel first (torsion family with zero-mode crossings; then
the reflection must preserve that torsion, which maps t to 1 - t under orientation reversal and is
unchecked), or (b) with new fields localised on the fixed S^2 (alternative model). A Pin lift of the
reflection acting on Gamma^a = gamma5 (x) g^a is also unchecked.

## Physical status of A

The 4D mass term is psi_R^dagger (P / Lambda) psi_L + h.c.: P is second order, so a new mass scale
Lambda is needed. Chirality comes from this structure, P on one chirality and P^dagger on the other;
it is the point where the C252 rank argument is escaped (the index of an infinite-dimensional
non-elliptic operator).

## Reproduction

`python -I scripts/subelliptic_index_s3.py` (writes `results_c253.json`);
`python -I scripts/convergence_sparse.py` (J = 16 to 72, `logs/run_conv.txt`; the path line for
`-I` was added after the first run, same output);
Q7 extension: import `convergence_sparse`, set `CUTOFFS = (80, 96)`, call `main(['Q7'])`;
`python -I scripts/zero_mode_charges.py`. Skeptic code and logs: `scripts/skeptic/`,
`logs/skeptic/` (changes to its files: a first line `# ruff: noqa`, and the import path of two
scripts; sha256 prefixes of the originals: indep_index 5484b6c794e0, run_checks 4ed0e2b31432,
sector_run 332d49404e62, trend 7c2f3ebae07f, sector3_only 641da7807ee1, sector3_trend 239b058af323).

## Skeptic concerns

- Decision rule can certify a wrong index → **Accepted**. The 10 pre-registered cases passed under a
  rule that mislabels other cases as conclusive (Q1, Q6b, Q8 at J = 16 in `logs/run_conv.txt`); their
  agreement is therefore weaker evidence than it looked. Replaced by the higher-cutoff study.
- Q7 unresolved at J = 40 → **Resolved** by the extension (post hoc choice of cutoffs, labelled).
- P^dagger transpose → **Accepted limitation** (real parameters only).
- "Cobordism invariance" remark for candidate C false → **Accepted**, corrected in `candidates.md`.
- Reality conditions: mod-2 invariant not excluded → **Accepted**, caveat added.
- Equivariant vanishing is [INFERRED] → unchanged.

Pre-commit review (same skeptic, narrow pass): NEEDS_WORK with five wording points (separate the
not re-converged cases; state the anomaly as a statement about the zero modes alone; say the
symmetric cases are unprotected; limit the C screen to the quotient; state the sector
assumption). All five applied.

## Kill analysis and what survived

Nothing was killed in level 3. Killed in level 1: strict continuations, only for the integer
index. The claim "any elliptic operator is excluded" does not cover non-differential, non-local,
non-compact or boundary cases.

## What this result does NOT mean

1. Not three generations: any non-negative integer is reachable by choosing (beta, alpha); the
   number is a free topological input.
2. gamma(x) is a new matrix field with a winding number; no equation of motion or stability.
3. A second-order hypoelliptic internal operator is not a 13D Lorentz-covariant Dirac action;
   quantum consistency, anomalies and induced 4D Lorentz violation are not examined.
4. The index formula is Baum-van Erp's; the numerics reproduce it. Novelty of the physics use:
   ceiling "closely related" (short inline search only).
5. The product with the twisted S^6 operator (index multiplies) was not computed.
6. Nothing about Tom Lawrence's theory; nothing for sending.

## Next test, if the line is continued

Either (a) candidate C with a torsion-family kernel on S^3, or (b) candidate B on S^3 x S^1.

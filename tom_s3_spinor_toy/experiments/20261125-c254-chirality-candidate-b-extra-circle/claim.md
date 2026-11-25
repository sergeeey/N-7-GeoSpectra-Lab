# C254 claim — candidate B of C253: extra circle, M4 x S^3 x S^1 x S^6 (14D, one chirality)

Written 2026-11-25, BEFORE any run of the scripts in this folder (author's assertion; no external
timestamp). Owner's constraint: light computation, one process at a time, no parallel agents.

## L0 and Zero-Signal gate

- Question type: **descriptive** (index of a defined operator; algebraic consistency conditions).
- Entities: (B1) the Dirac operator on S^3 x S^1 with an SU(2) background winding once around;
  (B2) a single 14D Weyl multiplet as the parent field.
- Predicates and observables: below.

## Method for B1 (exact, no cutoff)

Index on the mapping torus S^3 x S^1 = spectral flow of the S^3 family D(tau), tau in [0,1], with
connection tau rho(g^-1 dg), g the tautological SU(2) map, rho the spin-t representation
(textbook theorem, not re-proved here). In the invariant frame, in the Peter-Weyl block of spin k:
D(tau) = A + tau B, A = 4 s.K + 3/2, B = 4 s.t (s spin 1/2, K spin k, t spin t). Each block is a
finite matrix and is exact; multiplicity 2k+1. Crossings are the real roots tau in (0,1) of
det(A + tau B) = 0; each counts with the signature of B on the null space.

Locality: |A| >= 2k + 1/2 and ||B|| <= 2(t+1), so no crossing exists for k > t + 3/4.

## Predictions

| case | gauge representation | predicted |flow| |
|---|---|---|
| Z0 | coupling switched off | 0 |
| T0 | t = 0 | 0 |
| T1 | t = 1/2 | 1 |
| T2 | t = 1 | 4 |
| T3 | t = 3/2 | 10 |
| R2 | 1/2 + 1/2 | 2 |

|flow| = Dynkin index (2/3) t(t+1)(2t+1), not the dimension 2t+1. All nonzero cases have one
common sign (the sign itself is a convention).

**Controls.** H1: spec A = {2k+3/2 (2k+2 states per gauge state), -(2k+1/2) (2k states)}.
H2: in every block-summed representation D(1) is isospectral to D(0), multiplicities included
(gauge equivalence). H3 (must fail): with t replaced by -t (not a representation) H2 must be
violated for t > 0. Failure of H1 or H2, or success of H2 under H3, means the harness is invalid
and says nothing about B.

**Kill criterion B1:** with valid harness, any |flow| differing from the table, a crossing at
k > t + 3/4, or a degenerate crossing (zero form of B on the null space) => B1 FAILED.

## B2: parent consistency

- B2a: charge conjugation preserves Weyl chirality in signature (1,13) (controls: flips in (1,3)
  and (1,11), preserves in (1,9)). Checked with explicit matrices.
- B2b: the degree-16 part of the A-roof genus is not identically zero, so a single Weyl multiplet of
  dimension N has a pure gravitational anomaly proportional to N, for any gauge background.
- Consequence tested as logic, not as numerics: cancellation needs fields of both chiralities; adding
  the same representation with the opposite chirality gives a 14D Dirac field (vectorlike again).
- **Kill criterion B2:** B2a fails, or the degree-16 coefficient vanishes => the anomaly obstruction
  claimed here is FAILED.

## What this will NOT mean

1. Not three generations: the winding number and the S^6 index are free inputs.
2. The S^6 factor is not computed here. Untwisted round S^6 has no harmonic spinor, so the product
   index is zero without an S^6 twist (repository claim C1_S6_INDEX_1 is cited, not rechecked).
3. The winding SU(2) background is a new field; no equation of motion or stability.
4. The index mathematics is textbook (instanton zero modes); novelty ceiling: known.
5. No claim that anomaly cancellation is impossible, or possible, with several multiplets or
   Green-Schwarz-type fields.
6. Nothing about Tom Lawrence's theory; nothing for sending.

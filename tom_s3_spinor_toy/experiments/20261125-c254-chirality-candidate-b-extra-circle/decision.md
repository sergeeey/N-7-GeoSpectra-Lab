# Decision C254 — candidate B (M4 x S^3 x S^1 x S^6, 14D)

**Verdict:** SCAFFOLD_ONLY. The minimal form of B fails: a single 14D Weyl spin-1/2 multiplet has
a gravitational anomaly. The index mechanism is reproduced, but it is known mathematics and does not
make B a viable architecture. Anomaly-free completions: OPEN, not examined.

Ledger: C254_SINGLE_14D_WEYL_ON_S3_S1_S6_ANOMALOUS_INDEX_MECHANISM_REPRODUCED

Null result row: `null_results/INDEX.md`, C254-14dSingleWeylParent (copy in
`null_results/C254-single-14d-weyl-multiplet-parent.md`). One context-blind same-model skeptic pass before the
commit (see "Review"); no human review.

## B1 — index on S^3 x S^1 (`scripts/flow_b1.py`, `logs/run_flow_b1.txt`, `results_b1.json`)

Exact Peter-Weyl blocks, no truncation error; locality bound excludes crossings at k > t + 3/4.
Single thread, under 1 s.

| case | gauge rep | flow | predicted |flow| | crossings (k: tau, count with multiplicity) |
|---|---|---|---|---|
| Z0 | coupling off | 0 | 0 | none |
| T0 | t = 0 | 0 | 0 | none |
| T1 | 1/2 | -1 | 1 | 0: 0.5, 1 |
| T2 | 1 | -4 | 4 | 0: 0.375, 2; 1/2: 0.625, 2 |
| T3 | 3/2 | -10 | 10 | 0: 0.3, 3; 1/2: 0.5, 4; 1: 0.7, 3 |
| R2 | 1/2 + 1/2 | -2 | 2 | 0: 0.5, 2 |

Harness: H1 and H2 hold in all cases; H3 (t replaced by -t) violates H2 whenever t > 0, so the
gauge-equivalence control can fail. No degenerate crossing. One common sign (-1, a convention; it
is not compared with the sign of candidate A, whose conventions differ).

The identification flow = index on the mapping torus is a textbook theorem [MEMORY], not re-proved.
So |index| of the S^3 x S^1 factor equals the Dynkin index of the background, as predicted.

## B2 — parent field (`scripts/parent_b2.py`, `logs/run_parent_b2.txt`)

- B2a: with explicit matrices, conjugation preserves Weyl chirality in signature (1,13) and (1,9),
  flips it in (1,3) and (1,11).
- B2b: the degree-16 A-roof coefficient on one curvature root is 127/154828800, not zero.
- Source: Bilal, "Lectures on Anomalies", arXiv:0802.0634v1, section 11.2: purely gravitational
  anomalies of chiral spin-1/2 fields exist in d = 4k+2 (passage read via text search)
  [VERIFIED-opened]. 14 = 4*3 + 2.

Consequence [INFERRED]: a single Weyl multiplet of dimension N has a gravitational anomaly
proportional to N, whatever gauge background is chosen. Cancelling it with spin-1/2 fields alone
needs equal numbers of both chiralities. The same representation with the opposite chirality (or its
conjugate, which by B2a is the same thing) gives a 14D Dirac field, and the 4D zero modes pair up
again: vectorlike, the C252 situation.

What is still possible and NOT examined:
- opposite-chirality fields in different representations, with the even characters ch_0 to ch_8 of
  the difference vanishing while the internal index stays nonzero (for the charges that survive);
- Green-Schwarz-type terms, spin-3/2 or self-dual form fields;
- anomaly inflow (boundary, defect or orbifold settings).

## Product with S^6

For a product background the zero modes factorise, so the net count is (index on S^3 x S^1) times
(index on S^6) [INFERRED, algebra, not computed here]. Untwisted round S^6 gives 0 (positive scalar
curvature). The repository claim C1_S6_INDEX_1 (index 1 for the twist by S^-) is cited, not
rechecked. In 14D that twist needs its own gauge background on S^6 (another input), and the G72 audit
lists the per-channel bundles E_v, E_s, E_c in one action as unknown / not proved. Both integers are
inputs of the background.

## A remark on what "chiral" means here [INFERRED]

By B2a a 14D Weyl field in R and its conjugate in R-bar are one field, while the internal index
changes sign under this relabelling. So the bare count "L minus R" is meaningful only relative to a
charge that survives the background (the phase of the complex field, or a residual gauge group).
Without such a charge, 4D Weyl modes can pair through a Majorana mass. The T1 zero mode has
(s+t)^2 = 0 on its null vector, with k = 0 (`scripts/t1_zero_mode.py`, not pre-registered). Hence
[INFERRED] protection has to come from the field's phase or from the S^6 sector; neither was
examined for anomalies. The link between the crossing vector and the 4D zero mode rests on the
symmetries that commute with the whole family. For t = 1/2 a symplectic Majorana-Weyl condition
(14D Weyl and the doublet are both pseudo-real) may be possible; it would remove the phase and halve
the anomaly without removing it [INFERRED, not checked].

## Compared with candidate A (C253)

| | A (subelliptic operator) | B (extra circle) |
|---|---|---|
| Lorentz-covariant parent | no | yes |
| nonzero index | S^3 operator, converged cases | S^3 x S^1 factor only; full 10D index not computed |
| chirality input | a second-order anisotropic operator | one 14D chirality, which is anomalous alone |
| free integers | background (beta, alpha) | winding number and S^6 twist |
| open obstruction | quantum consistency of a non-covariant action | anomaly cancellation |

## Kill analysis

Killed, and only this: the minimal 14D model with one Weyl spin-1/2 field (any gauge
representation, one chirality) and no compensating sector (no further fermions, Green-Schwarz
terms, spin-3/2 or form fields, inflow), with 14D diffeomorphism invariance required.
Candidate B as a whole is NOT closed.
Not killed: the index mechanism; B with a completed fermion or form-field content; candidate C.

## What this result does NOT mean

1. Not three generations, not a derivation of any integer.
2. Not a proof that no anomaly-free chiral completion exists.
3. No equation of motion or stability for the winding background.
4. Textbook mathematics (instanton zero modes, anomaly in 4k+2); novelty: known.
5. Nothing about Tom Lawrence's theory; nothing for sending.

## Next test, if continued

[INFERRED] Cancelling the local anomalies with spin-1/2 fields alone constrains only the even
characters ch_0, ch_2, ..., ch_8 of V = R+ - R-. The sharp question: R+ (+) R+bar NOT isomorphic to
R- (+) R-bar (isomorphism is the vectorlike case), even characters of V zero up to degree 8, odd
characters free, and a nonzero charge-protected internal index. Matching finitely many even traces
does not fix the contents even for U(1): R+ = charges {n : Thue-Morse(n-1) = 0, n <= 512}, R- =
minus the complementary set has all even power sums of degree 0 to 8 equal and all odd ones
different (`scripts/review_checks.py`). The constraint is rather that the bundle on
S^3 x S^1 x S^6 must have a nonzero odd part: H^2 = 0 there, so U(1) bundles are trivial and a
factor with nontrivial odd characters on S^6 (SU(3) type or larger) is needed. Choosing a content to
obtain a wanted number of generations is excluded.

## Review

Context-blind same-model skeptic, NEEDS_WORK, applied: table cell limited to the S^3 x S^1 factor;
next-test condition limited to even traces and its false rank argument removed; controls
reworded; protection remark qualified; exclusions extended. The skeptic also ran t = 5/2 (flow -35,
Dynkin index 35). Controls Z0 and T0 have B = 0 identically and cannot fail. A sharper control,
added after review: with the coupling multiplied by 0.9, 0.5 or -1 the isospectral check H2 fails
for t = 1/2, 1, 3/2, with factor 1 it holds (`logs/run_review_checks.txt`). H1 does not test the
multiplicity 2k+1, which is an input. These fixes were not re-reviewed.

## Reproduction

`python -I scripts/flow_b1.py` and `python -I scripts/parent_b2.py` from this folder
(runs were made with OMP_NUM_THREADS=1).
The zero-mode follow-up imports `flow_b1`, so under `-I` put `scripts/` on `sys.path` first
(`logs/run_t1_zero_mode.txt`).

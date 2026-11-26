# Decision C256 — Dai-Freed (global) anomaly of the C255 witness

**Verdict:** on spin 15-manifolds with SU(2) x SU(3) x U(1) bundles (this product global form) the
witness has no Dai-Freed anomaly: alpha_V = 1 [INFERRED: analytic argument; its algebraic inputs are
checked exactly].

Ledger: C256_DAI_FREED_TRIVIAL_FOR_C255_WITNESS_SPIN_TIMES_PRODUCT_GROUP_ANALYTIC

## Argument and its premises

**0. Spin bordism.** I16 = 0 (C255), so alpha_V = exp(-2 pi i etabar_V) is a bordism invariant on
Omega_15^Spin(BG) (Garcia-Etxebarria and Montero, arXiv:1808.00009v3, section 3: with local
anomalies cancelled the eta invariant is a bordism invariant [VERIFIED-opened, search excerpt]).
H_odd(BG; Q) = 0 and the rational spin bordism of a point sits in degrees 0 mod 4, so this group is
torsion: alpha_V could only have been a root of unity. The group itself is not computed, and not
needed.

**1. Conjugation.** In Euclidean dimension 15 there is B with B conj(gamma_a) B^-1 = -gamma_a. Then
B.K intertwines the Dirac operator coupled to y with the one coupled to ybar, with equal spectra,
so etabar(y) = etabar(ybar), including kernels. etabar is additive in virtual representations, so
alpha_x = 1 for x = y - ybar. In the permutation basis of irreducible representations every virtual
x with xbar = -x has this form. The same fact in 14D terms (not an independent route): y with one chirality plus ybar with the
other is a Dirac field in y, which admits a gauge-invariant mass.

**2. Filtration.** Let x in R(G) have ch_j(x) = 0 as invariant polynomials for all j <= 8.
- BG has a CW structure with even cells only (BU(1), BSU(2); BSU(3) is simply connected with free
  even homology, so a minimal cell structure applies [MEMORY: Hatcher, Prop. 4C.1; not opened]). So its 15-skeleton is its 14-skeleton X.
- K^0(X) is torsion-free and ch is injective on it, so the virtual bundle x vanishes on X.
- alpha_x depends neither on the metric nor on the G-connection: ch_j(x) = 0 as invariant
  polynomials for j <= 8, so every transgression term of degree <= 15, for a change of connection
  or of metric, vanishes identically (APS variation formula [MEMORY], mod Z).
- A map from a closed spin Y^15 to BG deforms into X, because all cells of (BG, X) have dimension
  at least 16. Embed X in some R^M, take a regular neighbourhood N (H^odd(N; R) = 0) and any
  connection on the G-bundle over it; by the previous point the choice does not matter. The bundles
  E+ and E- are stably isomorphic over N.
- The difference of the two etabar values is the integral over Y of Ahat times the transgression
  form. Its components of degree <= 15 satisfy d CS_(2j-1) = ch_j(E+) - ch_j(E-) = 0 as forms for
  j <= 8, so they are closed on N, hence exact; Ahat is closed; the integral vanishes. A different
  choice of isomorphism changes it by an integer (an index).
Hence alpha_x = 1.

**3. Decomposition.** w = v . P(s) with v = L - L^-1, s = L + L^-1 - 2, P with integer coefficients.
sum q = sum q^3 = 0 gives P(0) = P'(0) = 0; here P = 105 s^2 + 350 s^3 + ... + s^8. With a = [2] - 2:

    V = a (3 - 3[1]) w  +  3 a (w - 105 v s^2)  +  315 a v s^2.

The first two terms start at ch_9 (step 2). The third is anti-self-conjugate (step 1). So
alpha_V = 1.

## Script (`scripts/dai_freed_inputs.py`, `logs/run_dai_freed_inputs.txt`, `results_c256.json`)

All 13 checks hold: the identity of step 3 as characters and its equality with the C255 content;
c = 105, P(0) = P'(0) = 0; ch_j = 0 for j <= 8 on the first two terms (25 random integer points)
and ch_9 nonzero on the first; anti-self-conjugacy of the third; the intertwiner of dimension 15
(signs by dimension: 9: (+1,+1), 11: (-1,-1), 13: (+1,-1), 15: (-1,+1), as (e, B conj B)). Controls: charges that are not anomaly-free break step 2; one SU(2) doublet
(Witten's case) is not certified. The latter is weak: the doublet is refused only because ch_0 is
nonzero, and Witten's anomaly lives in dimension 5, where the sign of step 1 is opposite.

Steps 1 and 2 are mathematical arguments; the script checks their inputs, not the arguments.

## Generalisation [INFERRED]

Steps 1-3 use only sum q = sum q^3 = 0 for the U(1) charges, with c = sum q^5 / 120. So no content
a . 3 . w of this form has a Dai-Freed anomaly in this setting. It is shown for H = U(1) only, not
for the general H of C255.

## Consequence

The test did not remove the witness and restricts nothing about B, k4 or k6. No new selection
principle was found, so candidate B goes to research reserve (`parked/C253-B-extra-circle.md`), as
decided by the owner before the outcome was known.

## What this result does NOT mean

1. Not a statement about other global forms of G (quotients), Spin-G structures, or unoriented
   (Pin) backgrounds.
2. Not a proof of quantum consistency: no equations of motion, no stability, a non-renormalisable
   14D gauge theory.
3. No prediction and no selection.
4. Weyl fields are taken as full complex fields. A 14D Weyl field in a pseudo-real representation
   could be halved by a symplectic reality condition; that case (a square root of alpha) is not covered.
5. Standard tools; no literature search for this statement; no human review.

## Review

One context-blind same-model skeptic pass: LGTM with wording fixes (confirmed: it could not break
alpha_V = 1). Applied: independence of metric and connection stated; the thickening step rewritten;
a source named for the cell structure; the Dirac-mass remark no longer called independent; the
doublet control weakened; the reality caveat added. Its extra parity test on S^1 x (S^2)^7 does
not discriminate (any term with the factor a is even there) and is not counted as support. These
fixes were not re-reviewed.

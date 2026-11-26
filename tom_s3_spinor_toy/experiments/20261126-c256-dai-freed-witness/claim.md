# C256 claim — Dai-Freed (global) anomaly of the C255 witness

Written 2026-11-26, BEFORE any run of the script in this folder (author's assertion; no external
timestamp). The argument below was derived on paper first; the script checks its algebraic inputs.
Bounded task set by the owner: one analytic check, no large numerics.

## L0 and Zero-Signal gate

- Question type: **descriptive** (a bordism invariant of a defined fermion content).
- Entity: C255 witness, G = SU(2) x SU(3) x U(1) (exactly this global form), V = a . 3 . w with
  a = [2] - 2, w = sum over q in B of (L^q - L^-q), spin 15-manifolds with G-bundles.
- Predicate: alpha_V(Y) = exp(-2 pi i etabar_V(Y)) equals 1 for every closed spin Y with G-bundle.
- Observable: the steps below; any failing step kills the argument.

## Argument

0. I16 = 0 (C255), so alpha_V is a bordism invariant of Omega_15^Spin(BG)
   (Garcia-Etxebarria and Montero, arXiv:1808.00009). alpha is multiplicative in virtual reps.
1. In dimension 15 there is a matrix B with B conj(gamma_a) B^-1 = -gamma_a, so the antiunitary
   B.K maps D(y) to D(ybar) with the same spectrum: etabar(y) = etabar(ybar) (the sign of
   B conj(B) is not used). Hence alpha_x = 1 exactly for every x = y - ybar, and every virtual rep
   with xbar = -x is of this form. Second route: y with one chirality plus ybar with the other is a
   14D Dirac field in y, which has a gauge-invariant mass.
2. Filtration: if x in R(G) has ch_j(x) = 0 for all j <= 8, then alpha_x = 1. Reason: x vanishes in
   K-theory on the 15-skeleton of BG, which equals the 14-skeleton because BG has a cell structure
   with even cells only; Y maps into it; the two connections differ by a transgression whose
   components of degree <= 15 are closed there, and odd cohomology of that skeleton is zero.
3. w = v . P(s) with v = L - L^-1, s = L + L^-1 - 2, P in Z[s]. Cubic and mixed 4D anomaly freedom
   (sum q = sum q^3 = 0) gives P = s^2 . (c + s . Q(s)), c = sum q^5 / 120 = 105.
4. V = a . (3 - 3[1]) . w  +  3 . a . (w - c v s^2)  +  3c . a . v . s^2.
   The first two terms have ch_j = 0 for j <= 8 (step 2); the third is anti-self-conjugate (step 1).
   Therefore alpha_V = 1.

## Checks in the script (exact arithmetic)

K1: identity of step 4 as characters; c = 105 and P(0) = P'(0) = 0.
K2: ch_j = 0, j <= 8, for the first two terms; the third term has weights odd under conjugation.
K3: in Euclidean dimension 15 there is B with B conj(gamma_a) B^-1 = -gamma_a for all a; control:
    dimension 13 admits only +gamma_a. (Dimensions 9 and 11 are printed for information.)
C-W: the same method must NOT certify one SU(2) doublet (the 4D Witten anomaly case): it is
    self-conjugate and ch_0 is nonzero, so neither step applies.
(K3 and C-W amended before the first run.)
C-: with B_bad = {1, 5, -7, -8, 8} (not anomaly-free) the filtration of the second term fails.

**Kill criterion:** any of K1-K3 fails, or the control passes when it should fail => the argument is
not established and the witness's global anomaly stays UNKNOWN.

## What this will NOT mean

1. Only this global form of G and this structure (Spin x G). Quotient groups, Spin-G structures,
   unoriented (Pin) backgrounds are not covered.
2. No computation of the bordism group itself; it is not needed and not claimed to vanish.
3. No selection of B: the same steps apply to every U(1) content with sum q = sum q^3 = 0.
4. No equations of motion, stability, or any prediction.
5. Novelty: standard tools; no literature search for this statement.

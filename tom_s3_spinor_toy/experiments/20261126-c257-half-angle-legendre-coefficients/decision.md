# Decision C257 — Legendre coefficients of the two half-angle functions on S^2

**Verdict:** the closed forms hold. Derivation analytic; finite l checked exactly and numerically.

Ledger: C257_HALF_ANGLE_LEGENDRE_COEFFICIENTS_CLOSED_FORM_AND_RELATION

## Statement

Unit S^2, x = cos(theta), w = sqrt(1+x), harmonics with the Condon-Shortley phase
(McMurry (4.45), whose factor (-1)^m is included; read from the page image):

    Y_l0 = sqrt((2l+1)/(4 pi)) P_l                                        (l >= 0)
    Y_l1 = -sqrt((2l+1)/(4 pi l(l+1))) sqrt(1-x^2) P_l' e^{i phi}         (l >= 1)

    cos(theta/2)             = sum_{l>=0} c_l0 Y_l0      (L^2)
    e^{i phi} sin(theta/2)   = sum_{l>=1} c_l1 Y_l1      (L^2)

    c_l0 = 4 (-1)^(l+1) sqrt(pi) / (sqrt(2l+1) (4l(l+1)-3))
    c_l1 = -2 sqrt(l(l+1)) c_l0 = 8 (-1)^l sqrt(pi l(l+1)) / (sqrt(2l+1) (4l(l+1)-3))

## Derivation

1. J_l = int P_l / w dx. For |t| < 1, int P_l (1-2xt+t^2)^(-1/2) dx = 2 t^l/(2l+1) (term by term,
   orthogonality). For -1 < t <= -1/2, 1-2xt+t^2 = (1+t)^2 + 2|t|(1+x) >= 1+x and |P_l| <= 1, so
   1/w dominates the integrand; as t -> -1+ the left side tends to J_l/sqrt(2). Hence
   J_l = (-1)^l 2 sqrt(2)/(2l+1).
2. I_l = int P_l w dx. ((1-x^2) w')' = -3w/4 + 1/(2w). Integrate P_l times this on [-1+eps, 1] by
   parts twice and let eps -> 0. End terms (1-x^2) w' P_l = (1-x) w P_l / 2 and (1-x^2) w P_l' vanish
   at both ends. With the Legendre equation: -l(l+1) I_l = -3 I_l/4 + J_l/2, so
   I_l = -2 J_l/((2l-1)(2l+3)) for every l >= 0.
3. c_l0 = sqrt(pi(2l+1)/2) I_l. c_l1 = -sqrt(pi(2l+1)/(2l(l+1))) Q_l with Q_l = int (1-x) w P_l' dx.
   Since (1-x) w = 2 (1-x^2) w', one integration by parts (end term 2(1-x^2) w P_l' vanishes) and the
   Legendre equation give Q_l = 2 l(l+1) I_l.

## Checks

- `scripts/exact_check.py` (`logs/run_exact_check.txt`, `results_c257.json`): l = 0..40 in exact
  rational arithmetic (rational multiples of sqrt(2) and sqrt(pi)): derivative identity, Legendre
  equation, J_l, the step-2 relation, I_l, both norms, Q_l, both closed forms, l = 0 values; the
  opposite sign of c_l1 is rejected.
- `scripts/numeric_check.py` (`logs/run_numeric_check.txt`): l = 0..30 against direct quadrature,
  including the generating-function integral at two values of t and the comparison of Y_l1 with the
  Condon-Shortley associated Legendre function of scipy.
- One context-blind same-model review re-derived every step by hand (limit, end terms,
  normalisation, phase, l = 0, relation between the two sets) and found no wrong formula.

The limit t -> -1 and the vanishing of the end terms for general l rest on the analytic derivation
and that review, not on the scripts.

## What this result does NOT mean

1. Nothing about how these functions transform under rotations, about invariant subspaces, or about
   any space of field states.
2. L^2 convergence only; the second function is discontinuous at theta = pi.
3. Standard Legendre analysis; no novelty claimed.
4. Independence is limited to one same-model review; no human has re-derived the steps.

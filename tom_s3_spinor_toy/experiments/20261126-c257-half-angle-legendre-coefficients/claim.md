# C257 claim — Legendre coefficients of the two half-angle functions on S^2

Recorded 2026-11-26. NOT pre-registered: the closed forms were used earlier without a ledger entry
and the derivation preceded these checks.

## L0 and Zero-Signal gate

- Question type: **descriptive** (identities between defined functions).
- Entities: f_minus = cos(theta/2), f_plus = e^{i phi} sin(theta/2) on the unit S^2; spherical
  harmonics Y_l0, Y_l1 with the Condon-Shortley phase.
- Predicate: f_minus = sum_{l>=0} c_l0 Y_l0 and f_plus = sum_{l>=1} c_l1 Y_l1 in L^2, with
  c_l0 = 4 (-1)^(l+1) sqrt(pi) / (sqrt(2l+1) (4l(l+1)-3)),  c_l1 = -2 sqrt(l(l+1)) c_l0.
- Observable: exact rational identities for finite l, numerical integrals, and a step-by-step
  analytic derivation.

## Kill criterion

Any identity of the derivation failing for some l, a mismatch with direct integrals, or the negative
control (opposite sign of c_l1) passing.

## What this result will NOT mean

1. Nothing about how these functions transform under rotations, about invariant subspaces, or about
   any space of field states.
2. Convergence is claimed in L^2 only (f_plus is discontinuous at theta = pi).
3. Standard Legendre analysis; no novelty claimed.

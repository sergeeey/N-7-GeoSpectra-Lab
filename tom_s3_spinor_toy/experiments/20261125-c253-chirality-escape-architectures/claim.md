# C253 claim — nonzero index of a subelliptic internal operator on S^3 (candidate A)

Pre-registered 2026-11-25, written BEFORE any run of the script in this folder (author's
assertion; no external timestamp).

## L0 and Zero-Signal gate

- Question type: **descriptive** (mathematical: index of a defined operator). No causal wording.
- Entity: P_gamma = Delta_H (x) I_2 + gamma(x) (i T) on L^2(S^3, C^2), S^3 = SU(2), contact
  structure of the Hopf fibration, left-invariant frame, gamma(x) = beta I + alpha g(x), g the
  tautological SU(2) matrix (degree 1).
- Falsifiable predicate: index P_gamma = dim ker P - dim ker P^dagger takes the values below.
- Measurable outcome: counts of near-zero singular values of exact rectangular truncations.

## Convention

Peter-Weyl basis e^j_{am} (j half-integer or integer); Delta_H e = (j(j+1) - m^2) e,
(i T) e = m e. For constant gamma a zero mode needs j(j+1) - m^2 + gamma m = 0, so the
non-Fredholm values are asymptotically gamma = +-1, +-3, ... (the odd integers).

## Prediction (from the literature, not from output)

Baum-van Erp, arXiv:1107.1741, Example 2.7.2, on S^3: index P_gamma = sum over odd k of
beta_Bott(gamma - k I). Here gamma - k I = (beta - k) I + alpha g has degree 1 if
|k - beta| < |alpha| and 0 otherwise. Hence |index| = number of odd integers strictly inside the
disc of centre beta and radius |alpha|; the overall sign is a convention.

| case | beta | alpha | map | predicted |index| | relative sign |
|---|---|---|---|---|---|
| N0 | 0 | 0 | g | 0 | |
| N1 | 0.5 | 0 | g (constant gamma) | 0 | |
| N2 | 0 | 0.5 | g (winds around 0, no odd integer inside) | 0 | |
| P3 | 1 | 0.5 | g | 1 | reference sign s |
| P4 | -1 | 0.5 | g | 1 | s (because (-1)^{n+1} = +1 for n = 1) |
| P5 | 0 | 2 | g | 2 | s |
| P6 | 3 | 0.5 | g | 1 | s |
| P7 | 1 | 0.5 | g^dagger | 1 | -s |
| E8 | 1 | 0.5 | g, Delta_H replaced by the full (elliptic) Casimir j(j+1) | 0 | |
| E9 | 0 | 2 | g, same elliptic replacement | 0 | |

## Method

Domain levels j <= J, codomain j <= J + 1/2: multiplication by g raises j by at most 1/2, so the
rectangular matrix is the exact restriction of the operator (nothing is projected away). The same
for P^dagger. Block-diagonal in the conserved charge Q = q + m - a (q the C^2 index).
J = 8, 12, 16.

## Decision rule

- A singular value counts as zero if it is below 1e-3 at J = 16 and does not grow with J; the
  next one must exceed 1e-2 at J = 16. Otherwise the case is INCONCLUSIVE.
- Harness control (must pass first): multiplication by g is an isometry from j <= J into
  j <= J + 1/2 (error < 1e-10).
- **Kill criterion:** if E8 or E9 gives a nonzero index, the method is invalid. If any of P3-P7
  disagrees at a conclusive count, the claim is FAILED for this implementation.

## What this result will NOT mean

1. Not a derivation of three generations: any non-negative integer is reachable by choosing the
   region of (beta, alpha); the integer is a free topological input.
2. gamma(x) is a new background field; no equation of motion or stability is addressed.
3. P_gamma is not a 13D Lorentz-covariant Dirac operator: this is an alternative, anisotropic
   model, and it is not claimed to be physically consistent at the quantum level.
4. The mathematics (index formula) is known; a numerical confirmation is not a new theorem.
5. Nothing about Tom Lawrence's theory.
6. The product with the twisted S^6 operator (index multiplies) is not tested here.

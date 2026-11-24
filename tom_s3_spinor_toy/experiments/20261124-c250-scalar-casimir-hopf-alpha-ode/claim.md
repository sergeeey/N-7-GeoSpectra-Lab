# Claim C250: Casimir equation for a separable scalar on S^3 in Hopf coordinates

**Date:** 2026-11-24
**FL tier:** Micro-plus (one exact script, own derivation)
**Question type:** [x] descriptive (an operator identity)

## Claim

On the unit S^3 with g = da^2 + sin^2 a dth^2 + cos^2 a dtt^2, take the first-order generators of
SU(2)_R and SU(2)_L whose vector parts are Killing fields of g (checked), and the separable scalar
phi = A(a) exp(i[mR(th + tt) + mL(th - tt)]). Then:

1. J_R^2 phi = J_L^2 phi identically, so a separable scalar can only carry j_L = j_R.
2. J^2 phi = j(j+1) phi is equivalent to
   A'' + (cot a - tan a) A' = [(mR + mL)^2 / sin^2 a + (mR - mL)^2 / cos^2 a - 4 j(j+1)] A,
   and the bracket equals ((mR + mL) cot a - (mR - mL) tan a)^2 + 4 mR^2 - 4 j(j+1).
3. The first-derivative term (cot a - tan a) A' = 2 cot(2a) A' cannot be dropped: for the
   harmonic x4 = cos a cos tt (j = 1/2) the equation without it leaves cos(2a)/cos a.
   With B = sqrt(sin a cos a) A the equation becomes B'' = [V - 1 - 1/sin^2(2a)] B, where V is
   the bracket of item 2.

## What this does NOT mean

- Not a statement about any document of the correspondent; the comparison with his slides is a
  private note (correspondence/), not part of this claim.
- Not new: Laplacian and Casimirs on S^3 in Hopf coordinates are standard.
- Not a spinor result; C249 covers the spinor (Kosmann) case.

## Kill criterion

Any of the 30 checks failing (29 symbolic; the negative control's non-zero residual is shown at
three numeric points and printed in closed form), or the negative control (equation without A') passing on x4.

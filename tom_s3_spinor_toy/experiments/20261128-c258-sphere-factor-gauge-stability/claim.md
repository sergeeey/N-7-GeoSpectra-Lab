# C258 claim — weak stability on a round sphere factor as an exclusion principle

> **Superseded in scope and wording by `decision.md` (status WEAKENED).** The sentence that the
> C255 multiplicity is zero and the words "exclusion principle" are withdrawn (see K3 there). The
> text below is kept as the record of what was claimed before review.

**Date:** 2026-11-28
**FL tier:** Full
**Question type:** descriptive (mathematical). No causal or predictive wording.
**Registration status:** NOT pre-registered in the strict sense. The theorem on spheres is published
(1979) and both derivations of the product version below were worked out in the session before this
file was written. The checks in "Checks planned" are written before they are run.

## Prior Result Gate

1. Exact claim: see "Claim".
2. `decision.md` and ledger search (stability, Yang-Mills, tachyon, Bourguignon, Randjbar, instanton):
   no entry on second variation of a gauge background on the S^6 factor.
3. Round claims and scripts: C126 (Yang-Mills second variation on S^3 at flat connections; n = 3,
   outside this statement, no conflict). C175 (Charbonneau-Harland: deformation space 0; rigidity of
   the instanton equation, not second variation of an energy). G43-B5/G48 (bundle existence and
   slope or HYM stability; a different notion). `PARENT_ACTION_GATE.md` F7: "not checked at all".
4. `null_results/INDEX.md`, `parked/INDEX.md`: no matching row.
5. `git log --all --grep` for the same words: none. Parent repository and research catalogue: only
   C126. Branch-by-branch content search: not done.
6. Primary sources: Bourguignon, Lawson, Simons, PNAS 76 (1979) 1550, abstract opened ("Any
   Yang-Mills field on S^n, n >= 5, is unstable"; stable examples exist on quotients S^n/Gamma).
   Full proof (Commun. Math. Phys. 79 (1981) 189) not opened.
7. **Status:** NEW in this project; the underlying mathematics is old.

## Setting

Space M x S^n, product metric, M a closed Riemannian manifold, S^n the round unit sphere, n >= 5.
Non-compact space-time directions: the background is static and independent of them, with no field
strength along them, so E is the energy per unit volume. Compact gauge group, positive invariant
metric on its Lie algebra. Gauge energy

    E[A] = integral ( c_MM |F_MM|^2 + c_MS |F_MS|^2 + c_SS |F_SS|^2 )

with metric-built coefficients, c_SS, c_MS > 0 (they may depend on the point of M; c_MS may be a
positive matrix in M indices). No other field couples to the gauge fluctuation at second order.
Gravity fluctuations are not included.

## Claim

Every weakly stable critical point of E has F_MS = F_SS = 0. Hence every Chern-Weil integral that
needs a leg on S^n vanishes; on K = S^3 x S^1 x S^6 the index of the Dirac operator coupled to any
representation of such a background is zero, so the C255 multiplicity 2 k4 k6 is zero.

Argument. For the conformal gradient fields V_a = grad x_a (a = 1..n+1), the flow phi_t acts on S^n
only and phi_t^* g_S = h^(-2) g_S, h = cosh t + x_a sinh t (or with the opposite sign of t).
Naturality: E_g[phi^* A] = E_{phi_* g}[A]. The weights are h^(-k) with k = n for |F_MM|^2, n - 2 for
|F_MS|^2, n - 4 for |F_SS|^2. Sum over a of the second t-derivative at 0 of h^(-k) equals k(k - n).
So

    sum_a d^2 E / dt^2 = integral ( 0 * |F_MM|^2 - 2(n-2) c_MS |F_MS|^2 - 4(n-4) c_SS |F_SS|^2 ).

At a critical point this is a sum of second variations of E along the 1-forms i_{V_a} F. It is
negative unless F_MS = F_SS = 0.

## Estimand

See `estimand.md`.

## Kill criteria (fixed before the checks)

| id | condition | consequence |
|---|---|---|
| K1 | the identity sum_a d^2 h^(-k) = k(k - n), or the conformal factor h^(-2), fails | claim FAILED |
| K2 | a term that the stated principle does not forbid makes a background with k6 != 0 weakly stable | not a selection principle; keep only as a conditional statement |
| K3 | the C255 class already requires a field or coupling that violates the setting | the exclusion does not apply to C255 |

## Checks planned

| # | check | negative control (must fail or give the opposite sign) |
|---|---|---|
| T1 | symbolic second derivative of h^(-k), averaged with <x_a^2> = 1/(n+1), n = 5, 6, 7 | k = n - 4 at n = 3 must give a positive sum, n = 4 zero |
| T2 | numeric pull-back metric of the explicit dilation of S^6 equals h^(-2) g | factor h^(-1) must not match |
| T3 | finite deformation: E(t)/E(0) for constant |F_SS| on S^6, direct quadrature, below 1 for t != 0 | the same with the S^3 weight must exceed 1 |
| T4 | K2 probe: spectrum of beta -> *(omega ^ beta) on 2-forms of R^6; form |beta|^2 + *(omega ^ beta ^ beta) is positive semidefinite with kernel su(3) | opposite sign of the added term must give an indefinite form |
| T5 | K2 probe: Re Omega ^ beta = Im Omega ^ beta = 0 on that kernel (the instanton solves both Euler-Lagrange equations) | a generic 2-form must not satisfy it |

## What this result will NOT mean

1. No statement about gravity-coupled fluctuations, warped or non-round metrics, quotients or
   orbifolds of S^n, higher-derivative gauge terms, or fields coupling quadratically to F.
2. No statement about chirality produced by a geometric (spin-connection or torsion) coupling that is
   not an independent gauge field.
3. Not a selection of any representation, group or number of generations.
4. No novelty claim: sphere instability is a 1979 theorem; the product form is very likely known.
5. Nothing about the theory discussed in the separate correspondence line.

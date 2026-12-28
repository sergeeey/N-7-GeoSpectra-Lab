# W1: recheck of the G54-F / G55 stabilisation potential (registry goal W1)

Date: 2026-12-20. Written before the script was run.
Question type: descriptive (deterministic classical field theory). No `estimand.md`: no population, sample or effect size.

## Premises (pinned here; the G54 files do not state them)

- D = 13 = 4 + 3 + 6, metric `g4 + rho3^2 dOmega(S^3) + rho6^2 dOmega(S^6)`, round unit spheres.
- Action `S = int sqrt(-G) (R - |F3|^2/2 - |F6|^2/2)`, units M13 = 1. No dilaton, no 13D cosmological
  constant, no Casimir term, no non-perturbative term.
- Flux `f_p = Q_p / vol_p`; charges Q3, Q6 as in G54-A / G55 (q = 1 by default).
- 4D Einstein frame: the 4D Planck mass is held fixed, `g4 = (V0/V) g_E`, V = vol3 * vol6.
  External reference for the direction of the rescaling: Carroll, Geddes, Hoffman, Wald,
  hep-th/0110149, eqs. (27), (28), (36) [DOCS].

## Claims and kill criteria

| id | claim | killed if |
|---|---|---|
| C1 | `V_E = (V0^2/V) U`, `U = -R3 - R6 + f3^2/2 + f6^2/2`, i.e. integrated energy times `V^-2`. The project's G54-F/G55 use `V^-1`. | solutions of the 13D field equations are not stationary points of this `V_E`, or they are also stationary points of the `V^-1` version |
| C2 | G54-F's "no minimum on the path rho3 = 0.986 rho6^2, 0.7..1.5" survives the correct frame with curvature included | a local minimum in that interval |
| C3 | G55's "no stationary point in (rho3, rho6); fluxes decouple" is FALSE once curvature is included: a stationary point exists for q3 = q6 = 1 | no solution of the 13D equations and of grad V_E = 0 |
| C4 | For `V = f/rho^p`, `f = 1 - exp(lam (1/rho*^2 - 1/rho^2))`, the minimum has `rho^2/rho*^2 = (p+2)/p` to leading order; so G66's `7/6` comes from p = 12 (`V^-1`), and p = 24 gives `13/12`, rho_min near 1.135 | numerical minimum disagrees |
| C5 | G62's potential plus the curvature term has no local minimum in rho6 in [1.0, 1.3], in either convention | such a minimum exists |

The expected values in C4 are derived analytically above, before the run; they are not fitted.

## Controls

- Known answer: single sphere `M4 x S^q` with q-form flux, q = 2..7. The radius from the D-dimensional
  field equations must be stationary for `V^-2` and not for `V^-1` (negative control).
- Kinetic normalisation: the radion of AdS4 x S^7 must give `m^2 L^2 = 18` [MEMORY: known
  Freund-Rubin breathing mode; used only as a control].

## Stability, if stationary points exist

Homogeneous modes only: `M^2 = (1/2) G^-1 d^2(Vc)`, `G_ij = n_i delta_ij + n_i n_j / 2` in `ln rho_i`,
compared with the AdS4 bound `m^2 L^2 >= -9/4`. This says nothing about l >= 1 modes: the strategic
audit of 2026-12-15 (section 4) already reports an l = 2 tachyon for the near-flat case.

## Out of scope

The correct 4D one-loop term (C219: zeta(-1/2) is the static energy, not the Coleman-Weinberg one);
the origin and volume scaling of the non-perturbative term; KK modes; physical units.

# W1 decision: stabilisation in G54-F, G55 and dependents

> **2026-12-25:** this record refers to the G28 coupling formula or the ratio 15/(16π). That formula is **not established** (the volume rule is assumed, not derived).

> Written before the public update of 2026-12-24. Statements below that texts still carry the old claims, or that nothing is committed, refer to 2026-12-20.

Date: 2026-12-20. Script: `w1_einstein_frame.py`, output `results_w1.json`, log `log_w1.txt`.
Premises and kill criteria: `claim.md`. Nothing here is committed.

## Status of W1: Accepted by the owner 2026-12-20. Computed; blind review WEAKENED (C2, C5 narrower than written), corrections applied, not re-reviewed

The reviewer saw only `claim.md`, the script and its output, re-derived the potential, stress tensor,
kinetic matrix and breathing mass, and checked the whole family with its own gradient.

Scope added after the review:
- C2 is a statement about the one-parameter path only (the path itself was derived without curvature).
- C3: the solution is unique and exists for every Q3, Q6 > 0, because `Q6 / Q3^(5/2)` depends on t alone
  and decreases strictly from infinity to 0; homogeneous `m^2 L^2` lies in 10.0..40.0 on the whole family
  [VERIFIED-tool, `family_stability`, added after the review]. At unit charges the radii (0.13, 0.35 in
  M13 = 1) are sub-Planckian, so the classical action is not reliable there; larger charges are needed.
- C5 holds under the project's own normalisation: the G62 bracket is read as an integrated energy in the
  same units as the curvature (as G58 added them). If the exponential term scaled differently with the
  volume, or flux and non-perturbative terms carried a separate normalisation of order 1e5 or more
  relative to curvature, C5 and the value p = 24 would not follow. Neither is declared anywhere in G62.
- C4: `lambda / rho*^2` is about 0.28, so `(p+2)/p` is leading order; the numerical minima are the facts.

| claim | result |
|---|---|
| C1 frame factor is `V^-2`, not `V^-1` | holds [VERIFIED-tool]: single sphere q = 2..7, the field-equation radius is stationary for `V^-2` (rel. gradient <= 4e-11) and not for `V^-1` (rel. gradient = q) |
| C2 no minimum on rho3 = 0.986 rho6^2 in 0.7..1.5 | holds: none with or without curvature; one at rho6 = 0.361 outside the interval (G58 had 0.337 with `V^-1`) |
| C3 G55 "no stationary point in (rho3, rho6)" | FALSE once curvature is included: for q3 = q6 = 1, rho3 = 0.1344, rho6 = 0.3473; a solution also exists for the six other sampled charge pairs |
| C4 `kappa^2 = 7/6` comes from the power p = 12 | holds: p = 12 gives rho_min = 1.17906, p = 24 gives 1.13499 (13/12 to leading order) |
| C5 G62 potential plus curvature has no minimum near 1.1 | holds: the only minimum on 0.05..5 is at 0.336 (`V^-1`) or 0.305 (`V^-2`) |

The two derivations (13D field equations; reduced potential) agree: `R4 = 2 V_E` to 7e-13.

Breathing mode, derived by hand and reproduced numerically: for AdS4 x S^q with one q-form flux,
`m^2 L^2 = 18` for every q.

## The two-flux solutions

With `t = f6^2 / f3^2` the field equations give (at f3^2 = 1)
`2/rho3^2 = (9 - 5t)/22`, `5/rho6^2 = (3t - 1)/11`, `R4 = -(4 + 10t)/11`, so `1/3 < t < 9/5`.
Hence `|R4| rho3^2 > 4` and `|R4| rho6^2 > 25`: the AdS4 radius `L^2 = 12/|R4|` satisfies
`L^2 < 3 rho3^2` and `L^2 < 0.48 rho6^2`. There is no scale separation anywhere in the family.

Homogeneous radion modes are positive (`m^2 L^2` = 12.0 and 36.6 for unit charges; 10.0..40.0 on the family).
Modes with l >= 1 are NOT checked. The l = 2 tachyon of the strategic audit (section 4) was found for
the near-flat case with a 13D cosmological constant; these solutions are outside that class, so it
neither applies nor is excluded. These solutions are not shown to be stable.

## Changed claims (old records are kept)

| where | old statement | status after W1 |
|---|---|---|
| G54-F claim, decision, test | `V_EH = X / V_int` | wrong factor: `V_E` is proportional to `X / V_int^2`. The G54-A decision had the direction right (`g^E = V_int g^string`) |
| G54-F verdict | no minimum on the constrained path in 0.7..1.5 | survives |
| G55 | fluxes decouple, no 2D minimum, runaway | withdrawn: the potential has no curvature term and the wrong frame factor |
| G56, G57 | non-perturbative minimum at rho6* ~ 1.09 | rho* itself is a spectral (Casimir) input and is not tested here; the potential built on it inherits both defects |
| G58 | minimum of curvature + flux at rho6 ~ 0.337 | 0.361 with `V^-2` |
| G59 | charge ratio f0_SM/f0 ~ 15400 | computed with `V^-1`; not recomputed |
| G62, G63, G64, preprint eq. (G62), abstract, README | rho6_min = 1.179 | not supported as derived: in the G62 ansatz at its own normalisation (unit charge) `V^-2` alone moves it to 1.135 (reading the bracket as a string-frame energy), and with the curvature term there is no minimum near it |
| G66, preprint Prop. kappa, G90 | `kappa^2 = (n+1)/n`, n = dim S^6 | withdrawn: the number is (p+2)/p with p the power of rho6 in this potential; p = 12 matched 2 dim S^6 only through the path and the `V^-1` factor |
| G62, G82, G91 | m_mod/m_KK = 2.02 %, 0.198 %, 0.25 % | evaluated at a minimum that is absent once curvature is included; not recomputed |
| preprint "Dine-Seiberg runaway in rho3" | follows from `V_total` alone | a statement about the ansatz potential only; with curvature and two fluxes there are stationary points |

Also touched and not re-derived: experiments that take rho6_min = 1.179 as input
(g70, g74a, g82, g88, g92..g94, g103..g106, round49, round63, c219).

Separately, "zero-fit" does not describe G62 on its own inputs: `A_NP = V_FLUX exp(lambda/rho*^2)`
is chosen so that f(rho*) = 0, lambda = 1/3 is a choice (FREE_COUPLING_PARAMETER), and the path
`rho3 = 0.986 rho6^2` comes from matching g2^2/g3^2.

## What this does not establish

- No statement about stability beyond l = 0, about flux quantisation, or about physical units.
- The volume scaling of the non-perturbative term is a modelling input; a different term could give a
  minimum, but that would be a new input.
- The Casimir term is left as it was: zeta(-1/2) is not the 4D one-loop term (C219).
- The action has no dilaton. The G54 files say "10D string frame" for a 13D product and do not fix
  the field content; with a dilaton or a 13D cosmological constant the numbers change.

## Kill analysis

Killed: the `V^-1` potential; G55's runaway; the G66 reading of 7/6; rho6_min = 1.179 as a zero-fit
prediction of the G62 ansatz.
Not killed: a stationary point at that radius. The classical equations have one exactly at rho6 = 1.179,
rho3 = 0.986 rho6^2, for Q3 = 177, Q6 = 369 (units M13 = 1), with no exponential term and no lambda
[VERIFIED-tool, `solution_at_published_radius`, residual 2e-15]; R4 = -20.1, so L = 0.77 < rho6. It is
one member of the family, selected by the choice of charges, and predicts nothing.
Not killed: the Freund-Rubin ansatz; existence of AdS4 x S^3 x S^6 solutions (they exist, without scale
separation); the G61/G57 inputs as separate statements.

## Not done, needs the owner

Public texts (preprint, abstract, README, status report, gates tracker) still carry the old statements.
Proposed wording is in `proposed_public_text.md`.

## Acceptance and public texts (2026-12-20)

Accepted by the owner 2026-12-20. The proposed wording was applied to `preprint.tex` (abstract, moduli section, open problems),
`preprint_abstract.md`, `README.md`, `RESEARCH_STATUS_REPORT.md` and `THEOREM_PACK.md`, and
`preprint.tex` lines 406-407 were corrected to the G28 spectator volumes. This replaces the
"Not done, needs the owner" statement above about public texts. `docs/gates_tracker.md` is
unchanged. Nothing is committed.

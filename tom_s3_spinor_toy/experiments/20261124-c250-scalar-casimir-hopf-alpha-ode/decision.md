# Decision C250

**Verdict:** PROMOTE as a recorded identity (truth_status PROVED; finding_status QUALIFIED:
standard mathematics, kept as a reference for reading the correspondent's alpha-equations).

Ledger: C250_SEPARABLE_SCALAR_CASIMIR_ON_S3_HOPF_HAS_FIRST_DERIVATIVE_TERM_AND_FORCES_JL_EQ_JR

## Evidence

- `scripts/scalar_casimir_alpha_ode.py`, run 2026-11-24 with `python -I`: exit 0, "30 checks passed",
  ALL_PASS; the script lists the checks that passed only by the numeric fallback: one, the
  negative control (its residual cos(2a)/cos(a) is also printed in closed form) (`logs/run_scalar_casimir_alpha_ode.txt`).
- Checks: six Killing equations (L_X g = 0), su(2) + su(2) brackets (6) and cross commutators (9),
  J_R^2 = J_L^2 on the ansatz, the alpha-equation, the bracket identity, cot - tan = 2 cot 2a.
- Positive control: x4 = cos a cos tt gives J_R^2 = 3/4 and satisfies the full equation.
- Negative control: the same equation without A' fails on x4, residual cos(2a)/cos(a).
- Liouville form: no B' term and B'' = [V - 1 - 1/sin^2(2a)] B, checked symbolically with t = tan(a/2).

## Method limit

Revised after the skeptic review: the bracket identity (general mR, mL, j), cot - tan = 2 cot 2a
and the Liouville potential are now checked symbolically with t = tan(a/2) (rat0); before, the
first was checked at one pair of values and the other two only numerically or not at all.

`is0()` calls sympy.simplify first and falls back to three numeric points (tolerance 1e-12) when
simplify does not return 0; so some checks are numeric at three points, not symbolic. A first
draft gave two false "False" lines from plain simplify on cot - tan = 2 cot 2a; that is why the
fallback exists.

## Provenance and independence

Written and run by the same model family in this session; no human review; no independent
reimplementation. The content is textbook-level, so the risk is in transcription, which the
Killing and bracket checks guard.

## Skeptic (context-blind, 2026-11-24)

CONFIRMED-REAL. Independent rational-parametrisation checks: Killing equations, J_R^2 = J_L^2 for
general mR, mL, J_R^2 = -Delta/4 on the ansatz and J_L^2 + J_R^2 = -Delta/2 on a non-separable
test function, the Liouville potential 1 + 1/sin^2(2a); the equation without A' fails on five
harmonics (and with the opposite sign of A' as well). Wording concerns: "30 exact" overstated,
the potential value was printed but not asserted, "adds" ambiguous in sign. All three fixed
(Mitigated): symbolic rat0 checks added, wording changed, numeric-only checks listed by the script.

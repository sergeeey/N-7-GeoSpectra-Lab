# Decision C258 — weak stability on a round sphere factor

**Status: WEAKENED** (context-blind review: the core identity survives, the first wording was wider
than the argument).

**Exact scope.** Product M x S^n with M closed, S^n the round unit sphere, n >= 5, static
background; gauge energy quadratic in F, coefficient tensors built from the sphere metric and volume
form only, c_SS, c_MS > 0; no other field coupled to F at second order; no gravity fluctuations.

**What holds inside that scope.** Every weakly stable critical point has no gauge field strength
along S^n, so backgrounds on S^3 x S^1 x S^6 with k6 != 0 are not weakly stable. Old mathematics
(sphere instability, 1979); the product form is [INFERRED: two derivations, numeric checks].

**Outside that scope nothing is excluded.** This is not a restriction on bosonic actions in general:
actions with a G-structure coupling, higher powers of F, further fields, gravity fluctuations or a
different internal metric are not covered.

**Use as a selection principle: does not qualify on its own.** The restriction is removed by adding
structure that weak stability does not itself forbid (the task's kill rule), and nothing in this
study fixes the assumptions that would exclude it. Parked with a revival condition, not rejected.

Ledger: C258_ROUND_SPHERE_FACTOR_WEAK_STABILITY_EXCLUDES_FLUX_ONLY_FOR_METRIC_BUILT_QUADRATIC_GAUGE_ENERGY

## Setting (amends `claim.md` after review)

M x S^n, product metric, M closed, S^n round, n >= 5, static background. Gauge energy **quadratic in
F only**, coefficient tensors built from g_S and vol_S **only** (no G-structure form such as omega,
Omega, phi or a contact form), c_SS, c_MS > 0. No other field coupled to F at second order. No
gravity fluctuations.

## Statement and argument

Sum over the n+1 conformal gradient fields of the second variation along i_{V_a} F:

    sum_a Hess = - 2(n-2) integral c_MS |F_MS|^2 - 4(n-4) integral c_SS |F_SS|^2 .

Negative unless F_MS = F_SS = 0; at a critical point a negative direction is not pure gauge. If both
vanish and S^n is simply connected, the connection is pulled back from M, no characteristic form has
a leg along S^n, and the Dirac index coupled to any representation vanishes on S^3 x S^1 x S^6
(this does not need A-hat = 1).

## Evidence

| check | what it shows | independent? |
|---|---|---|
| `claim.md`, pull-back argument | all three weights | first derivation |
| second-variation operator with the Weitzenbock formula (worked in session, no script) | coefficients 4-n (SS) and 2-n (MS) | second derivation, same author |
| `scripts/skeptic/indep.py` (skeptic, rerun by the author) | straight-line Hessian of the Levi-Civita connection, n = 3..7: -4(n-4)\|F\|^2, deviation <= 9e-15 | yes, SS weight only; the MS weight is checked by metric scaling only |
| `scripts/checks_c258.py` T1-T3 | arithmetic of the weights, finite deformation | T1 and T3 share the hand-entered weights; only T2 (conformal factor) is independent |
| T4, T5 | the added term below | pointwise algebra |

## What removes the restriction (K2 probe)

On nearly-Kahler S^6 = G2/SU(3) (its metric is the round one: the isotropy representation is
irreducible [INFERRED]) the functional |F|^2 - *(omega ^ tr F ^ F), anti-Hermitian F, omega^3/6 = vol,
is pointwise 2|F_6|^2 + 3|F_1|^2 >= 0 and vanishes on instantons. The canonical connection is an
instanton with c3 = 2 (cited: G33, C255), so it is a global minimum of that functional, hence weakly
stable, while it is unstable for |F|^2 alone. Harland and Noelle (arXiv:1109.3552) show that
instantons on such manifolds also solve the Yang-Mills equation. Shown only at coefficient ratio 1;
other ratios not examined. Quartic terms act the same way when large: (|F_SS|^2)^2 contributes
+8(8-n) to the sum, so at n = 6 the sum stays negative only while that quartic energy is below half
of the quadratic one [INFERRED].

This probe is on the S^6 factor only: no completion of the coupling on the product (for example
with the volume form of M) was constructed, and no product background with k4 != 0 was tested.

## Kill analysis

- **K1** (identity or conformal factor wrong): not fired.
- **K2** (a term the stated principle does not forbid restores stability): **fired** for the
  principle "weak stability". In a generally covariant 14D action omega cannot be a fixed tensor: the
  term needs a field whose background supplies it, such as a 3-form flux H proportional to Re Omega
  with a Chern-Simons coupling, as in heterotic backgrounds [INFERRED, not constructed in 14D].
  Weak stability says nothing against adding such a field. The words "metric-built coefficients" in
  `claim.md` forbid the term only by assumption, and they were written after the coupling had been
  pointed out to the author (a second reason under the task's rules). The programme's S^6
  construction already uses the nearly-Kahler structure, as geometry, not as a dynamical field.
- **K3** (C255 needs a coupling outside the setting): not shown. C255 fixes no bosonic action and
  excludes Green-Schwarz counterterms from its premises; putting its background into this setting is
  a completion chosen here.

Not supported: "weak stability alone selects against flux on S^6" and any reading of C258 as a
selection principle by itself. Standing: the conditional statement; the instability of nonflat gauge
backgrounds for |F|^2 on round S^6.

**Revival condition:** a field content and class of actions, fixed by a statement made independently
of this result, that admits no coupling of the kind in the K2 probe.

## Relaxation map

| assumption | remove or change | effect |
|---|---|---|
| no G-structure tensor | allow omega on S^6 | stability restored at ratio 1 |
| quadratic in F | allow large quartic terms | sum can become positive for n < 8 |
| no other fields | form field coupled to the Chern-Simons form | the covariant way to get the omega term [INFERRED, not constructed] |
| fixed metric | gravity fluctuations | not examined |
| round product metric | squashed or warped | not examined |
| smooth S^n | orbifold or quotient | stable fields exist on S^n/Gamma (source abstract) |

## Open question (not decided here)

Does the programme's stated field content include, or exclude, a field whose vacuum value is the
nearly-Kahler torsion 3-form? The torsionful canonical connection used for the S^6 Dirac operator is
geometry; whether any dynamical field carries that 3-form has to be read from the documents.

## Skeptic concerns (context-blind pass, verdict WEAKENED)

- Core identity could not be broken; independent Hessian check agrees → **Accepted**, rerun.
- Quartic terms evade → **Mitigated**: setting says quadratic only; condition above.
- G-structure couplings evade → **Accepted**; decides the selection-principle question. The skeptic's n = 7 analogue
  (G2 form) is reproduced numerically; the n = 5 contact case is unverified.
- T1 controls and T3 are not independent → **Accepted limitation** (table above).
- Omega term shown only at ratio 1; sign needs the Lie-algebra convention → **Accepted**, stated.
- "C255 multiplicity is zero" overstated → **Mitigated**: reworded, K3 added.
- "A-hat = 1" not needed → **Accepted**.

The wording changes in this file were not re-reviewed.

## What this result does NOT mean

1. Not a selection of content, group or number of generations. Inside the setting it removes the
   chiral index altogether; it predicts nothing.
2. Not an exclusion of C255 or candidate B as such: only of their completion by this gauge sector.
3. Nothing about gravity-coupled stability, or about chirality from geometric (torsion) couplings.
4. No novelty claim.
5. Nothing about the theory discussed in the separate correspondence line.

## Lesson for the search

A variational or stability principle is only as selective as the action it is applied to. The action
of the bosonic sector is the free input; a next candidate must fix it from something stated first.

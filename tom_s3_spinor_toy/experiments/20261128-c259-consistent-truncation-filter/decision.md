# Decision C259 — consistency of a reduction as a filter on field content

**Verdict: REJECT as a selection principle** (the pre-registered kill table: K2 and K4 fired). The
conditional statement S1 stands as known mathematics inside its class.

Ledger: C259_CONSISTENT_REDUCTION_RESTRICTS_TRUNCATIONS_NOT_ARCHITECTURES_CONTROL_MODEL

**S1, with its scope.** Control model (13D Einstein-Hilbert plus L, not adopted by the programme);
Dirac field zero; 4D metric block independent of y and of field strengths; internal metric depending
on x only through retained scalars; gauge fields in a subalgebra of the isometry algebra of the
vacuum. Then the projection onto so(7) vanishes and the retained algebra lies in one su(2) on S^3.
It says nothing about non-isometry gauge fields or about the other candidate sources of a gauge
connection listed in the field-content audit.

## Kept and excluded fields in the control model

| kept set | consistent? | excluded fields that are sourced |
|---|---|---|
| 4D metric, radius of S^3, radius of S^6 | yes (invariant under SO(4) x SO(7); Duff-Pope) | none |
| plus one su(2) on S^3 | yes only if the full left-invariant S^3 metric is kept | with radii only: the five squashing scalars |
| plus both su(2) factors of so(4) | no | modes in the degree-two harmonics of S^3 of type (1,1), scalar and spin-two |
| plus any element of so(7) on S^6 | no | modes in the degree-two harmonics of S^6 (symmetric traceless, 27 of SO(7)), scalar and spin-two |

For S^6 the symmetric criterion alone only fails to certify (the transitive groups SO(7) and G2 have
trivial commutant); the exclusion comes from the necessary condition M_IJ = const. Once the squashing
scalars move, the other S^3 vector fields are isometries of the vacuum only.

## Kill analysis

- **K0 fired.** Exact consistency is a property of an ansatz and is not demanded by the action. The
  sourced massive modes enter at second order in F and can be integrated out as an expansion in 4D
  amplitude and energy over the Kaluza-Klein mass; for the degree-two spin-two modes m^2/H^2 = 12
  (S^3) and 42/5 (S^6).
- **K1 not fired.**
- **K2 fired.** A singlet truncation is always consistent, so the bare demand excludes no manifold.
  It restricts content only once one says which gauge fields a 4D description must carry exactly.
- **K3 open in the control model.** For gravity plus a 3-form and a dilaton, Cvetic-Lu-Pope keep all
  of SO(4) on S^3 (a^2 = 8/(D-2) = 8/11 at D = 13), also with a particular dilaton-dependent
  potential term; a constant L is not among their cases, so whether added fields lift S1 here is not
  shown. Without a dilaton their condition 2D - 4 = (p-1)(D-p-1) has no solution at D = 13. For S^6
  in 13D their list has no case (S^3 and S^10 only), within one p-form plus dilaton and keeping all
  of SO(7).
- **K4 fired** (next section).
- **Hohm-Samtleben:** needs the field content and duality structure of exceptional field theory (11D,
  IIB). The declared content has neither: fails the first screen.

## Branch considered after review, and rejected

"A 4D description must be an exact reduction, because the control model has no scale separation"
(assumption A, written after the analysis). Rejected: not predictable before the result (AOG-1); its
premise is false as stated, since m^2/H^2 is 12 and 42/5 for the modes in question and the amplitude
expansion exists anyway; keeping finitely many massive modes is a third option outside the class; and
asking for given gauge fields to be exact is the naming of fields that K2 describes.

## Fermion origin of a 3-form (steps 4 and 5)

1. In the control model torsion vanishes, so no fermion bilinear sources a 3-form. The one declared
   route is the first-order (Einstein-Cartan) formalism, a separate choice: C134.
2. Algebra: a 13D Dirac field has a nonzero three-form bilinear in general. On the certified S^6
   zero modes the all-S^6 components, the ones that could carry Re Omega, vanish mode by mode (C134
   table, row 3 x S^6, 20 components: three S^6 gamma matrices anticommute with Gamma_7).
3. The massive tower of D_S6 carries both Gamma_7 chiralities, so the row does not cover it. There a
   nonzero value needs a condensate, whose magnitude is an assumption. C137 analysed the S^3-torsion
   channel (4D chirality) and found no independent source for a condensate magnitude and no Majorana
   condition in Cl(1,12); it did not analyse the S^6 three-form in the tower.
4. Symmetry remark [INFERRED, standard]: in a state invariant under SO(7) the expectation value of a
   three-form along S^6 vanishes, since there is no invariant 3-form on R^6 under SO(6).
5. Chatzistavrakidis-Lechtenfeld-Popov obtain such solutions on AdS4 times nearly-Kahler spaces in
   10D heterotic supergravity with super-Yang-Mills (graviton, B, dilaton, gauge field, gravitino,
   dilatino, gaugino), with the gauge field taken to be a generalised instanton, a chosen tangent
   connection, and the stated assumption that gaugino and dilatino bilinears have vacuum values. The
   equations then fix scales in units of alpha'; they do not derive the condensate.

K4: closed on the certified zero modes; elsewhere the freedom passes to an assumed condensate.

## What is killed, what is not

Killed: "the demand of consistent reduction limits the admissible field content of the programme
independently of a target", as a selection principle; "the declared fermions supply the 3-form" on
the certified zero modes.
Not killed: S1 inside its class; an independent reason for exact consistency; theories with enlarged
field content (nothing selected or excluded there); a condensate in the massive tower (not computed).

**Revival condition:** a reason, stated before looking at which fields it removes, why the sourced
massive modes are inadmissible, that does not name the gauge fields to be kept, with an action
adopted independently.

## Relaxation map

| assumption | change | effect |
|---|---|---|
| exact consistency demanded | effective theory with modes integrated out | no exclusion |
| gravity and L only | 3-form, dilaton, potential | known S^3 cases keep SO(4); constant L and S^6 not covered |
| 4D block independent of F | allow it | equals integrating out |
| all invariant fields or radii | keep finitely many massive modes | not examined |
| second-order formalism | Einstein-Cartan | C134, rejected on certified zero modes |

## Review

Not pre-registered. Checks: `scripts/checks_c259.py`, log `logs/run_checks_c259.txt` (the linear
algebra, the diagonal generators and the two mass ratios); the field-equation step is a hand
argument. A reviewer model with the session history proposed assumption A; a context-blind skeptic
agent, standing in for the reviewer agent whose cycle cap is closed, returned WEAKENED against that
version, and its findings are applied here. These final edits were not re-reviewed.

## What this result does NOT mean

1. Not that S^3 x S^6 or any Kaluza-Klein architecture is inconsistent.
2. Not a restriction on the 4D gauge group of an effective theory.
3. Nothing about non-isometry gauge fields, warped vacua or enlarged field content.
4. No selection of content, group or number of generations; no novelty.
5. Nothing about the separate correspondence line.

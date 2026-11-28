# C260 claim — compatibility of an interacting massless spin-3/2 field above eleven dimensions

> **Amended after review; read `decision.md`.** The statement below FAILED K1 as worded: Choi's
> twelve-dimensional supergravity (one time, a compact direction, no twelve-dimensional Lorentz
> invariance) falls inside class W. The amended class adds local Lorentz invariance in D
> dimensions and is restricted to D = 12, 13, 14. The text below is the original.

**Date:** 2026-11-28
**FL tier:** Full
**Question type:** descriptive (what follows for a class of theories from stated compatibility
conditions). No causal or predictive wording.
**Registration status:** written before the checks and the verdict; NOT pre-registered in the strict
sense, since the argument was sketched during source reading.

## Source of the demand (stated before analysis)

Compatibility of field equations: a massless spin-3/2 field propagates correctly only with a local
fermionic gauge invariance, which must survive the coupling to a dynamical metric. This demand does
not come from any spectrum, group or number of generations.

## Prior Result Gate

1. Ledger, `null_results`, `parked`: no entry deciding the spin-3/2 route. C254 and C255 leave
   "spin-3/2 fields" open as an anomaly-compensating completion; C255 says the consistency of such
   fields was not examined.
2. Already recorded: the preprint and C132 state that standard supergravity stops at eleven
   dimensions, so "no standard 13D supergravity" is not new in this project.
3. G31 is about a Rarita-Schwinger-type zero-mode count on S^3, a different question.
4. **Status:** the 14D application is NEW in this project; the underlying results are old.

## Sources and how they were opened

| source | opened | what is taken |
|---|---|---|
| Grisaru, Pendleton, Phys. Lett. B (1977), DOI 10.1016/0370-2693(77)90383-5 | abstract (INSPIRE 118771) | massless spin 3/2 with non-vanishing low-energy couplings needs massless spin-2 partners and supersymmetry (four-dimensional soft-limit result) |
| Boulanger, Esole, arXiv:gr-qc/0110072 | abstract | four-dimensional uniqueness of consistent deformations under locality and Poincare invariance |
| Nahm, DOI 10.1016/0550-3213(78)90218-3 | abstract only; it does not state the dimension bound | classification of supersymmetries |
| Choi, arXiv:1504.00602 | abstract | supergravity respects a maximum of 32 real supercharges |
| Troncoso, Zanelli, arXiv:hep-th/9807029 | abstract | locally supersymmetric Chern-Simons theories of anti-de Sitter type in odd dimensions; Lagrangians constructed for D = 5, 7, 11 |
| C137 (this project) | decision | no Majorana condition in Cl(1,12) |

## Class and statement

**Class W.** Local theory in D >= 12 with one time direction, finitely many fields of spin at most
two, two-derivative linearised kinetic terms (Fierz-Pauli and Rarita-Schwinger) about its vacuum,
and at least one massless spin-3/2 field with non-vanishing low-energy couplings to a dynamical
metric.

**S (to be judged).** W is empty. Hence, for the D = 14 anomaly-compensation routes left open by
C254 and C255, an interacting massless spin-3/2 completion inside W is excluded.

Chain: (L1) the gauge variation of the minimally coupled Rarita-Schwinger term is proportional to
the Einstein tensor, so it can only be cancelled by a variation of the metric, that is by local
supersymmetry; (L2) in D >= 12 with one time the smallest set of real supercharges exceeds 32, so a
supersymmetric multiplet contains spin above two.

## Kill criteria (fixed before the checks)

| id | condition | consequence |
|---|---|---|
| K1 | a link of the chain fails, or a theory inside W is known | S FAILED |
| K2 | the same statement is already recorded in the project | restatement |
| K3 | the restriction is removed by adding structure the demand does not forbid | not a selection principle on its own |
| K4 | the excluded theories were never admissible in the programme | vacuous |
| K5 | the conclusion depends on the choice of parent action | report as action-dependent |

## Checks planned

`scripts/check_rs_identity.py`: for random algebraic curvature tensors, gamma^{abc} R_{bcde}
gamma^{de} is proportional to G^a_e gamma^e (D = 4, 5, 6, 7), with a negative control (a tensor
violating the first Bianchi identity must break it). Counting of real spinor components for D = 12,
13, 14.

## What this will NOT mean

1. Nothing about theories with two time directions, infinite towers or higher spins, massive
   spin-3/2 fields, non-local or topological gravitino actions, or Chern-Simons supergravities.
2. The anomaly-free spin-1/2 class of C255 stays as free as before; nothing is selected.
3. No novelty: known results of 1977-1998.
4. Nothing about the separate correspondence line.

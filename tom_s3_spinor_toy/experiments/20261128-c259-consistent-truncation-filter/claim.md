# C259 claim — dynamical consistency of a reduction as a filter on field content

**Date:** 2026-11-28
**FL tier:** Full
**Question type:** descriptive (mathematical: what a defined model implies under a stated demand).
**Registration status:** NOT pre-registered. The prior-work gate, the source reading and the algebra
below were done in the session before this file was written. Algebra checks (`scripts/checks_c259.py`) were run afterwards, at a
reviewer's request.

## Hypothesis (owner's wording, translated)

The demand of a consistent dynamical reduction can limit the admissible field content independently
of the target fermion spectrum.

**Success:** an independent condition that excludes a previously admissible architecture, or forces
part of the field content. **Rejection:** the condition only moves the freedom to new choices.

## Control model (a control, not a proposed solution of the programme)

13D metric on M4 x S^3 x S^6 with S = integral sqrt(-g) (R - 2L), L > 0, second-order formalism (no
torsion). Optional minimally coupled Dirac field. Facts reused from
`docs/FIELD_CONTENT_AUDIT_2026-11-28.md` (sections 7-8), not re-derived: a round product solution
needs equal Einstein constants (rho6^2/rho3^2 = 5/2), M4 is de Sitter, the product has a linearly
unstable mode.

## Prior Result Gate

1. Claim: above.
2. Search of `experiments/*/{claim,decision}.md`, ledger, `null_results`, `parked`,
   `PARENT_ACTION_GATE.md`, `OPEN_BLOCKERS.md`, pearl registry, `docs/`, preprint, with word-bounded
   terms: no hit for consistent truncation / consistent reduction / sphere reduction, DeWitt
   reduction, symmetric criticality, Palais, Cvetic, Duff. Research catalogue: no hit.
3. Nearest prior work: the coset space dimensional reduction family (a symmetric ansatz of the
   Duff-Pope kind): gate F6 cites it; C211 computed one term of its Einstein-Yang-Mills potential on
   G2/SU(3); G69 used it as a branching cross-check. None of them asks what consistency excludes.
4. Fermion route: C134 (torsion sourced by fermion bilinears, all 84 internal components) and C137
   (condensate version, no Majorana condition in Cl(1,12)).
5. `git log --all --grep`: no related round.
6. **Status:** NEW as a selection test in this project. The mathematics is old (below).

## Sources and how they were opened

| source | opened | what is taken |
|---|---|---|
| Duff, Pope, Nucl. Phys. B (1985), DOI 10.1016/0550-3213(85)90140-3 | abstract (INSPIRE 215691) | sufficient, not necessary: keep all fields invariant under a transitive subgroup of the isometry group |
| Duff, Nilsson, Pope et al., Phys. Lett. B (1984), DOI 10.1016/0370-2693(84)91558-2 | abstract (INSPIRE 203750) | the standard ansatz for massless gauge fields is in general inconsistent |
| Cvetic, Lu, Pope, arXiv:hep-th/0003286 | abstract, introduction, section 2 (eqs. 2, 4, 7, single-SU(2) remark), end of section 7 and conclusions | keeping all SO(n+1) fields on S^n, theory = gravity + one p-form (+ dilaton): only special cases; pure gravity excluded; a dilaton-dependent potential term is compatible with the S^3 case |
| Hohm, Samtleben, arXiv:1410.8145, DOI 10.1007/JHEP01(2015)131 | abstract, first part of introduction | consistent truncations from twist matrices in exceptional field theory (11D and IIB) |
| Chatzistavrakidis, Lechtenfeld, Popov, arXiv:1202.1278, DOI 10.1007/JHEP04(2012)114 | introduction, field equations, condensate passages, summary | 10D heterotic supergravity with super-Yang-Mills; H identified with torsion; condensates assumed |

## Statement to be judged

**S1 (conditional, control model; wording tightened after review).** Take reductions with the Dirac
field set to zero, whose 4D metric block does not depend on y or on field strengths, whose internal
metric depends on x only through retained scalars, and whose gauge fields A^I belong to a subalgebra
h of the isometry algebra of the vacuum. Such a reduction is consistent only if g(K_I, K_J) is
constant on the internal space for all I, J in h. Hence the projection of h onto so(7) vanishes and
h lies in one su(2) factor of so(4); one su(2) is attained.

**S2 (the hypothesis).** S1, or the demand of consistency in general, excludes an architecture or
forces content without naming the target.

## Argument for S1

The (mu nu) field equation of the ansatz at the vacuum value of the scalars is

    R4_{mu nu} - (1/2) M_IJ(y) F^I_{mu rho} F^J_nu^rho = (2L/11) g4_{mu nu},   M_IJ = g_mn K_I^m K_J^n .

At a chosen point take the retained scalars at their vacuum values with vanishing first derivatives
and second derivatives proportional to g4; scalar terms are then proportional to g4_{mu nu}. The
traceless part of F^I_{mu rho} F^J_nu^rho is arbitrary 4D data and does not vanish for generic F, so
M_IJ must be constant. On the unit sphere S^n a Killing field is K_A(x) = A x with A in so(n+1), and
M_AB = x^T A^T B x is constant iff the symmetric part of A^T B is a multiple of the identity.
- n = 6: A^T A = c 1 on R^7 forces c = 0, because an antisymmetric 7 x 7 matrix is singular. So no
  nonzero Killing field qualifies (equivalently each vanishes somewhere).
- n = 3: write A = A_+ + A_- (self-dual and anti-self-dual, commuting). A^T A is a multiple of 1 iff
  one of the two vanishes. A linear subspace of this union lies in one of the factors.
- A generator with parts on both factors has |A x|^2 + |B z|^2, constant only if both terms are, so
  B = 0. Pairs with one field on each factor are orthogonal in the product metric.
- Attained: keep all fields invariant under one SU(2) on S^3 and under SO(7) on S^6 (Duff-Pope):
  the 4D metric, three gauge fields of the other SU(2), six left-invariant metric scalars of S^3 and
  the S^6 radius.

## Kill criteria

| id | condition | consequence |
|---|---|---|
| K0 | the demand of exact consistency does not follow from the action; the 4D effective theory exists without it | not an independent condition |
| K1 | the algebra of S1 fails | S1 FAILED |
| K2 | consistency alone excludes no architecture (some consistent truncation always exists), so forcing content needs the fields to be kept named in advance | target-dependent: REJECT |
| K3 | the restriction is removed by adding fields that the demand does not forbid | REJECT (freedom moves to the added fields) |
| K4 | the fermion route to a 3-form needs a vanishing bilinear, an assumed condensate or added content | the route is closed or REJECT |

## What this will NOT mean

1. Nothing about the physical viability of any architecture: an inconsistent truncation is not an
   inconsistent theory.
2. S1 does not cover theories with form fields, dilatons or condensates, warped vacua, ansatze that
   depend on field strengths, or non-isometry gauge fields.
3. No selection of a number of generations; no novelty (known since 1984-2000).
4. Nothing about the separate correspondence line.

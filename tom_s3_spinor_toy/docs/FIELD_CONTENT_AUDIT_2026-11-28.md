# Field content and parent action: reading audit (2026-11-28)

Reading only: no computation, no new field, no existing file changed by this audit. Question type:
descriptive (what the documents state). One reader, not independently reviewed. Where it says
more than `SELECTION_SEARCH_LOG.md` (the "not screened" rows and the next question), this note is
the later one; the log was left unchanged.

Read: `preprint.tex` (lines 96-485, 975-1160, 1420-1664), `PARENT_ACTION_GATE.md` (F1-F3, part of
F4, F5-F7), `README.md` (parts), `docs/NORTH_STAR.md`, `docs/RESEARCH_TASK_2026-11-26_*`,
`docs/CYCLE_C252_C256_CLOSURE.md`, and the gate files cited below. Not read: most numbered rounds,
the rest of the gate file, the claim files and scripts of the cited gates except those lines, the external preprint the programme builds on, any correspondence.
"Not stated" means not found in what was read.

Marks: **STATED** (a document says it), **FORCED** (follows from a stated structure by standard
geometry, [INFERRED]), **ADDED** (separate assumption), **NOT STATED**.

## 1. Declared content (question 1)

| item | mark | source and limit |
|---|---|---|
| product ansatz M4 x S^3 x S^6, 13 dimensions | STATED | gate F1; preprint 190-193. S^3 x S^1 x S^6 (14D, C254-C256) is a separate architecture, not adopted |
| equations or action for the metric | NOT STATED | gate F6: no complete set; one partial candidate, later rejected (C134, C207) |
| gauge fields are components of the spin connection; no independent bundle | STATED | preprint 1459-1461, 1610-1611; mechanism 183-188, 261-264 |
| a spinor on S^3 x S^6 | STATED, type unclear | preprint 292-297 counts a 4-component S^3 factor, `g28_inner_fluctuation.py:31` uses 2. A single complex 13D Dirac field is premise P1 of C252; whether it is forced is open |
| twisted operator D_S6 tensor S^- | operator STATED | preprint 478-483. The 13D field that carries the S^- index is NOT STATED; preprint 1445-1466 says no parent action gives the twist |
| finite triple A_F, H_F, D_F; Higgs bidoublet; 4 Yukawas | ADDED | preprint 348-352: "reconstructed to match the known CCM structure". README's comparison table says the algebra is "Not postulated": the two disagree |
| three channels distinguished by Spin(8) fibre symmetry | ADDED | preprint 112-118; README status line calls it a postulate |
| 3-form flux on S^3 | ADDED, scalar level only | preprint 995-998 (by supergravity analogy); round75 line 25: no component 3-form is written |
| 6-form flux on S^6 | ADDED, moduli sector | G55 decision: single-flux system F6 on S^6, F3 on S^3 added to it; G54-A places the flux energy on S^6 (see section 5) |
| potential with free lambda; Casimir energy; wrapped D2 instanton | ADDED | preprint 1002-1006, 1546-1558; G92 |

## 2. What geometry and symmetry force (question 2)

Given a metric on the stated product:

- FORCED: the Levi-Civita connection, the spin structure (the internal space is simply connected)
  and the Dirac operator on spinors; the metric components as 4D fields, including the two radii.
- FORCED under a standard Kaluza-Klein reduction of the round product: massless vectors from Killing
  fields, SO(4) x SO(7) (6 + 21). The preprint takes the algebra from the isometry group (276-279)
  but keeps only SU(3) from the S^6 side; what removes the other 13 directions of so(7) is NOT
  STATED.
- NOT forced: the nearly-Kahler structure (J, omega, Re/Im Omega) on S^6. The round metric has
  SO(7) symmetry; choosing G2 inside it is a further choice (family SO(7)/G2) [INFERRED, standard].
  Its torsion 3-form (C212) is then fixed by the choice. It is geometry of a chosen connection, not
  a field with its own equation.
- NOT forced: the torsion parameter t on S^3 (OB1, parked).

## 3. The gauge connection is not identified

| source of "the gauge field" | where | group on the S^6 side |
|---|---|---|
| isometries of the product | preprint 276-279 | SO(7), SU(3) kept |
| holonomy / structure group of T^{1,0}S^6 | preprint 275-276 | SU(3) |
| Levi-Civita spin connection of S^6 | G10 decision line 12 | SO(6) ~ SU(4) |
| inner fluctuation D -> D + A, internal components | G28 script line 23; its caveat "Not 4D" | SU(3) inside SO(6) |
| finite algebra A_F | preprint 346-352 | from M_3(C) |

These are different objects with different dynamics, and no document chooses between them. G97 finds
no SU(4) among the isometries; U(1)_{B-L} is not derived.

Consequence for C258 [INFERRED]: its setting varies a gauge field independently of the metric. The
preprint states there is no independent bundle (1459-1461). C258 therefore applies to architectures
with an independent gauge sector (C255, candidate B, a coset-reduction ansatz), not to that stated
mechanism, where the S^6 background is the connection of the geometry and its stability is a
gravitational question that C258 excludes. A finite-triple reading would again give independent
gauge fields, which is the same gap. The C258 status is unchanged.

## 4. Can an existing field produce the stabilising 3-form on S^6? (question 4)

**No declared field does so.**

| candidate | why not |
|---|---|
| Freund-Rubin 3-form of the programme | it lives on S^3; b3(S^6) = 0 and the only degree-3 class of the product is that of S^3 (preprint 1121-1125) |
| any source-free form field | closed and co-closed on compact S^6 implies zero. Re Omega = d(omega)/3 is closed but not co-closed (standard nearly-Kahler identities) [INFERRED]. A nonzero value needs a source: a Chern-Simons coupling, a mass term or a condensate; none is declared. Scope: static product background |
| intrinsic torsion of the nearly-Kahler connection | determined by the chosen structure; no coupling of it to an independent gauge field is declared (and no such field is declared) |
| 6-form flux F6 on S^6 (G54-A, G55) | top degree on S^6, proportional to its volume form: it cannot supply Re Omega, and its dual along S^6 is a function [INFERRED] |
| Einstein-Cartan torsion | algebraic, zero in vacuum; that construction is rejected (C134, C207) |
| flux of heterotic type with an anomaly Bianchi identity | not in the content; supergravity is used by analogy only (preprint 995-998) |

The documents neither include nor exclude such a field, because they give no closed field list. The
C258 revival condition is therefore not met.

## 5. Interactions: principle or repair (question 5)

Stated principles: Kaluza-Klein reduction on a product with the spin connection as gauge potential;
Dirac operators on the factors; one use of the spectral action Tr f(D^2/Lambda^2) for gauge kinetic
terms (preprint 375-377, G28). The spectral action is not declared as the parent action, and neither
D nor f is fixed (D_LC, the S^3 family D(t), the twisted S^6 operator and D_F all occur).

| addition | obstacle it addresses | how the documents describe it |
|---|---|---|
| torsion t on S^3 | no zero mode of the full operator (KT-8) | "fitted, not derived" territory; no selecting principle (preprint 1534-1544) |
| twist by S^- | untwisted index vanishes | "selected because its index is computable and nonzero" (1464-1466) |
| Spin(8) fibre symmetry | channels are G2-equivalent | external input |
| D_F Yukawas | equal geometric Yukawas | needed for mass hierarchy (980-982) |
| V_np with lambda | modulus stabilisation | lambda free |
| extra bosonic Casimir energy | S^3 runaway | "net bosonic" contribution assumed (G92) |
| wrapped D2 instanton | S^3 runaway | requires g_s >~ 1; not fixed |
| extra S^1, independent gauge group, flux integers | chirality (C253-C256) | inputs; predict nothing |

Three discrepancies met while reading (reading level, nothing rerun):

1. Coupling ratio. The preprint writes g2^2 ~ 1/Vol(S^3), g3^2 ~ 1/Vol(S^6) (378-379), which gives
   the inverse of its own formula; G28 has each coupling set by the volume of the other factor
   (noted before in round75). G28's computed constants give 15/(16 pi), while its printed summary
   lines 159 and 188 show 4 pi^3/45 and 15/(32 pi) where the code's own constants give 16 pi^3/45
   and 15/(16 pi). Its caveat on a factor-2 trace normalisation (decision line 56) was not found in
   the preprint section.
2. Radius. The preprint still uses rho6* = 1.090 (1052-1055); C219 found that value to be a fit
   artifact (exact 1.1541).
3. Placement of the Freund-Rubin flux. The preprint calls it a 3-form flux on S^3 (995-998); G54-A
   and G55 treat the single flux as living on S^6 (G55 then adds F3 on S^3).

## 6. What could be removed (question 6)

**Gap: no list of mandatory properties was found.** Working list taken from `NORTH_STAR.md`
(definedness, status of each link, no inserted answer, prediction, reproducibility; stages: derive
Standard Model structure, recover Dirac/Weyl and gauge interactions). This choice is the reader's
and needs the owner's confirmation. [INFERRED] throughout:

| structure | removable? | what is lost |
|---|---|---|
| moduli sector (flux, V_np, Casimir, instanton) | yes, no derived link depends on it | radius numbers that depend on a free lambda and an outdated rho6* |
| coupling-ratio number | yes | a convention-dependent comparison |
| Spin(8) postulate and three channels | yes | the conjectured count; under the selection task it cannot serve as input |
| finite triple | as a derivation yes; as an input it stays | the Higgs and Yukawa description |
| S^- twist | no 4D result depends on it | the factor-level index; the full operator has no zero mode either way |
| S^3 factor | no | the only stated source of SU(2)_L x SU(2)_R, although it causes KT-8 |
| metric, spinor, one gauge source | no | the programme itself |

## 7. Frozen until the owner changes it

**Content that may be used:** a metric on M4 x S^3 x S^6, its connections, a spinor field (type
still to be fixed). No independent gauge bundle and no new field. Both fluxes of the moduli sector
(3-form on S^3, 6-form on S^6) are added inputs and are left out unless the owner reinstates them;
no form field along S^6 is therefore in the frozen content.

**Class of actions: not defined by the existing architecture.** No computation whose result depends
on an action (stability, vacuum equations, selection) should start before the gaps below are filled
by a statement made before that computation.

| gap | missing axiom |
|---|---|
| G1 | an action functional or field equations (gate F6, F7) |
| G2 | the fermion field: representation, chirality, reality; the field carrying the S^- index |
| G3 | which connection is the gauge field |
| G4 | a closed list of form and torsion fields |
| G5 | the list of mandatory properties |
| G6 | 13D product or another architecture |

G1 and G3 come first: together they decide whether a gauge-sector stability statement means anything.
Two minimal choices, neither adopted here: (a) Einstein-Hilbert (with a cosmological term) plus
Dirac; (b) the spectral action of one named operator D. Under (a) the product of spheres needs the
cosmological term or fluxes to solve the equations (compare C207 for the vacuum case; with the term
alone the 4D curvature is fixed to the same positive constant [INFERRED]), and section 8
shows the solution set is large.

Choice (a) is not neutral [INFERRED]: a product solution needs the same Einstein constant on every
factor, so for round spheres 2/rho3^2 = 5/rho6^2, that is rho6^2/rho3^2 = 5/2. The programme moves
along rho3 proportional to rho6^2; the two agree at one radius at most. Section 8 adds that this
product is linearly unstable under (a) without further fields.

## 8. Directions not examined before: first screen

| direction | source, and how it was opened | takes as input | screen |
|---|---|---|---|
| reconstruction of the manifold | Connes, arXiv:0810.2088, abstract | a commutative spectral triple satisfying the axioms; returns the manifold, a Dirac-type operator and metric | fails: the geometry is the input. Related earlier work: C41-C58 (a toy doubled triple fails orientability and duality axioms) |
| reconstruction of the gauge group | Doplicher-Roberts, Commun. Math. Phys. 131 (1990) 51; secondary summaries only | the category of superselection sectors; returns a compact group and field algebra | fails: representation content is the input |
| natural first-order operators | Branson, J. Funct. Anal. 151 (1997) 334, abstract | irreducible SO(n)/Spin(n) bundles; classifies elliptic systems of Stein-Weiss gradients | fails: the bundle is chosen first. It limits the operator once content is fixed |
| moduli of Einstein metrics | theorem of Bohm (1998) as stated in Verger, arXiv:2608.25865 (2026 preprint); original not opened | the Einstein equation | for k, l >= 2, k + l <= 8 there are infinitely many non-isometric Einstein metrics on S^(k+1) x S^l with constant k + l; S^3 x S^6 is (2, 6). So that equation, if adopted, would not single out the round product. The same preprint finds the sequences increasingly unstable |
| moduli of nearly-Kahler structures | Foscolo, Haskins, arXiv:1501.07838, abstract | the nearly-Kahler condition | an inhomogeneous structure exists on S^6: G2/SU(3) needs homogeneity as an added assumption |
| moduli of the canonical instanton | C175 (earlier) | the instanton equation | no deformations |

No candidate passes the first screen. The moduli results are negative information: more backgrounds
satisfy the natural conditions than the programme assumes.

A remark on gravitational stability [INFERRED, hand check, not a registered claim]. On a product of
Einstein factors with the same constant L > 0 and dimensions n1, n2, the tensor h = n2 g1 - n1 g2 is
traceless and parallel, hence transverse. With the curvature action normalised so that it maps g to
Ric, it maps h to L h, and the Lichnerowicz operator gives rough Laplacian (0) + 2 L h - 2 L h = 0.
Linear stability of an Einstein metric under the Einstein-Hilbert action asks for at least 2 L on
such tensors, so the product is unstable. As a selection principle it has the same weakness as C258:
fluxes or other fields that a stability demand does not forbid can lift the mode, and the statement
depends on the action (gap G1). Standard mathematics; no novelty.

## 9. What this audit does not establish

- That no document anywhere supplies the missing statements: the reading was partial.
- That any listed structure is wrong; marks describe how a statement enters, not its truth.
- Any selection of fields, group or number of generations; any novelty.
- Anything about the separate correspondence line.

# Recorded mathematics usable without the original physical hypothesis (2026-11-28)

Question: which recorded results can be used by someone who accepts none of the project's physical
hypotheses (product space as the physical internal space, channel count, gauge reading, selection of
parameters)? Reading of ledger statements and the C263 classification; **no computation was rerun**.
Question type: descriptive.

**Limits that apply to every row.** No novelty is claimed or established (C263). Checks and reviews were
made by one model family; no human review. "Usable" means the premises are mathematical, not that the
result is publishable, complete or important. Conventions and the "does not imply" lines of each ledger
entry (`CLAIM_LEDGER.yaml`) travel with the result.

Check types: **formal** (proof assistant), **exact** (symbolic arithmetic), **numeric**, **argument**
(hand derivation or quoted theorem).

## A. Premises contain no physical hypothesis of this project

Split by the line of work in which a result was computed, because the two lines are kept apart. Being
listed here says nothing about any physical construction of either line, and no row of A1 is evidence
for the own architecture or the other way round. The attribution follows the results digest and ledger
wording [INFERRED].

### A1. Computed for questions of the separate correspondence line

Mathematics only. Whether any of it answers a question there, or matches a convention used there, is
not stated by this table.

| id | statement in one line | check | limit to carry |
|---|---|---|---|
| C179 | single-valued functions on S^n under pull-back cannot carry a spinor representation | argument and numeric | textbook; spinor fields exist as sections |
| C185 | Dirac operator on the round S^2 built from the metric, spectrum +-(n+1) | exact | textbook |
| C180, C189, C227 | a first-order operator on C^2-valued functions on S^3, its spectrum and the Levi-Civita shift -3/2 | exact and argument | multiplicities for all spins rest on a hand derivation beyond spin 3 |
| C220, C201 | norms and ladder coefficients of l = 1 harmonics; an intertwiner test calibrated on a control | exact | the test was not shown to reject inequivalent representations by design |
| C221, C244, C245 | when ladder operators with spin weight close on half-integer labels; the extra term as a third Euler-angle derivative | exact and numeric | match with the standard spin-weighted ladder rests on a secondary source |
| C222 | scalar functions carry only integer spin under rotation; spin-1/2 invariant subspaces under the total action form a CP^1 family | exact and numeric | selects no subspace |
| C223, C226, C232, C242, C243 | Hopf map identities: fibres, frame, vector projection, charges, transpose and inversion on SU(2) | exact and numeric | several depend on a stated convention |
| C224 | in two defined models an odd function is not a constant-coefficient superposition of two odd composites in the sense stated | exact and numeric | no field algebra, no statistics |
| C225, C229, C248 | differential generators of three readings of an SU(2) action; a phase in a component as a change of matrix basis | exact | which reading to use is a choice |
| C228, C230 | a doublet is not invariant under one named operator; for equivariant first-order operators it is preserved iff b + d = 0 | exact | completeness shown on the spin-1/2 block only |
| C231 | dimension n + 1 of a CR kernel on S^3 at charge n | exact | computed for n <= 4 |
| C246 | reduction of the S^3 operator to S^2 on circle-invariant spinors | numeric | partial; published reduction only partly read |
| C249, C250 | Kosmann derivative and Casimir operators on S^3 in Hopf coordinates; a separable scalar carries only equal left and right spin | exact and numeric | standard material |
| C257 | closed Legendre coefficients of two half-angle functions | exact | L2 convergence only |

### A2. Computed within the own GeoSpectra work

| id | statement in one line | check | limit to carry |
|---|---|---|---|
| C199 | an equivariant isomorphism forces equal Hom-space dimensions | formal | the general principle only |
| C38, C44, C55 | on the torsion family of S^3: kernels as the two halves of a Spin(4) spinor, a symmetry of the spectrum, inversion flips the operator | exact and numeric | known structure |
| C13, C177 | scalar curvature of that family; its spectral action has a minimum at the midpoint for the tested regulators | exact and numeric | three regulators; large-cutoff statement is known (C263 R2) |
| C167 | holonomy of the two flat frames on lens spaces | exact | holonomy only, no kernel computed |
| C183 | a representation condition on the four homogeneous nearly-Kahler six-manifolds | argument; exact on a torus proxy | torus-weight proxy |
| C175 | the canonical instanton on G2/SU(3) has no deformations | quoted theorem | not our result |
| C219 (heat coefficient entry) | one heat coefficient of the S^6 spinor operator in closed form | argument and numeric | corrects a fitted value used elsewhere |

## B. Mathematical, but the object was chosen by the architecture

Usable as worked examples; the choice that picked the object is not justified by the result.

| id | statement | check | limit |
|---|---|---|---|
| C1, C2, C21, C141 | index and kernel of invariant twisted operators on S^6 | argument and exact | classical (Bott, Slebarski; C263 R1); overall sign is a convention |
| C7 | no SU(4) subgroup among the isometries of the product in the stated framework | argument | the entry speaks of the gauge algebra, but so(6) lies in so(7) (C262 section 2.4): use the group statement only |
| C252 | equal left and right counts under five premises | argument and numeric | premises sufficient, not shown necessary |
| C253 | zero index of elliptic operators on the odd internal space; a subelliptic example with nonzero index | textbook; numeric | example not covariant; reproduces known theory |
| C255, C256 | anomaly polynomial and a global invariant for one chosen content | exact; argument | premises of the argument listed as unverified |
| C43 to C60 | a doubled triple over SU(2) built with inversion | mixed | may coincide with the standard doubling; compare literature first (C263 R3) |

## C. Computational findings and test design

| item | content | where | limit |
|---|---|---|---|
| noise half-point of spectral discrimination between sampled manifolds | scales with the spectral scale and grows with sample size | local study of 2026-10-15, **not in this repository** (C263 R9) | several registered hypotheses refuted; no mechanism established |
| C267 stage A | which approximations reproduce that half-point at N = 1156 | this repository | one size; no advantage over a two-point extrapolation shown |
| test design | a "same" pair must be two independent samples; a distance must be on common bins; check what the solver returns | audits C264, C266 and the re-assessments of claims 24 and 25 | method lessons, not results |

## What this list does not do

It does not connect any row to a physical prediction, does not rank results, and does not show that the
omitted ledger entries are unusable: entries not read for this note are simply not classified.

# Open foundations G1 and G3: map of the solution space (2026-11-28)

G1: no action functional or field equations are fixed. G3: no document says which connection is the
four-dimensional gauge field. This note maps the choices; **it chooses none**. Own GeoSpectra line only.

Reading only: no computation, no new experiment, no external search. Question type: descriptive. One
reader; sources are the project documents named below, most external items seen at abstract level or
second hand. Marks: IDs point to ledger entries or gate records; **[INFERRED]** is this reader's argument,
not machine checked; **[MEMORY]** is recalled and not checked against a source.

Sources: `FIELD_CONTENT_AUDIT` (FCA), `THEORY_SPACE_AUDIT` (TSA), `BLIND_RECONSTRUCTION_AUDIT` (C262),
`MATHEMATICAL_CORE` (C263), `CYCLE_C252_C256_CLOSURE`, `SELECTION_SEARCH_LOG`, both screens of
2026-11-28 (all dated 2026-11-28, in `docs/`).

## 0. How to read the map

**Nothing here proves that no solution exists.** An exclusion holds only inside its listed premises.

| status | meaning |
|---|---|
| EXCLUSION (conditional) | a stated argument or theorem rules something out under the listed premises |
| EXAMINED | computed or read for this combination in a stated class, with a record |
| SCREENED | looked at once, abstract or summary level |
| NOT SCREENED | not looked at; says nothing either way |
| UNDEFINED | the combination does not yet name a mathematical object; a definition would have to be supplied first |

"Not found" means not found in the sources above.

## 1. The two axes

**Action classes (TSA stage 2).** A1 Einstein-Hilbert with cosmological term plus chosen matter. A2
Einstein-Cartan. A3 local covariant of higher order (Lovelock and beyond). A4 spectral action of a named
operator and algebra. **A0, outside these four (NOT SCREENED):** supergravity-type actions with form
fields and Chern-Simons or anomaly terms (the preprint uses supergravity by analogy only), induced or
non-local actions, equations without an action, other dimensions or signatures.

**Gauge sources (FCA section 3).** B1 isometries of the product. B2 holonomy or structure group of
T^{1,0}S^6, SU(3). B3 Levi-Civita spin connection of S^6, so(6). B4 inner fluctuations D -> D + A. B5 the
finite algebra. **B6, outside the declared 13D content:** an independent gauge bundle.

## 2. What each source requires and forces before any action is chosen

| source | premises needed to make it a 4D gauge field | what follows | limits already recorded |
|---|---|---|---|
| B1 | mixed metric components and an action (C262: hidden premise) | round product: so(4) + so(7), 6 + 21 vectors | keeping only su(3) from the S^6 side needs a breaking condition (not stated); no SU(4) subgroup among the isometries (C7; its wording says "gauge algebra", while C262 section 2.4 notes that the algebra so(6) lies in so(7): only the group statement is secure, [CONFLICTING] in the record); for the untwisted operator and an isometric action the index vanishes as a representation (Atiyah-Hirzebruch [MEMORY]; secondary source arXiv:2506.09126 opened under C252) |
| B2 | a fluctuation ansatz for the structure along spacetime: **not defined** in any document read | on the background, the algebra su(3) | the nearly-Kahler structure is a choice (family SO(7)/G2 on the round metric [INFERRED]); inhomogeneous structures exist (Foscolo-Haskins, SCREENED) |
| B3 | the same: **not defined** | on the background, so(6), isomorphic to su(4) | the algebra lies in so(7) while the group Spin(6) is not a subgroup of SO(7) (C262 section 2.4); two embeddings closed (rounds 108, 109) |
| B4 | a spectral triple; components along spacetime | internal components only in the recorded computation (G28: su(3) inside so(6), "not 4D") | depends on the algebra chosen |
| B5 | the finite triple as input | the gauge algebra read from it | stated to be reconstructed to match the target (circular, C262 section 2.1); a classification selects it only under extra premises (Chamseddine-Connes, SCREENED), with the number of generations still an input |
| B6 | the bundle, its group and its flux integers as inputs | whatever is chosen | in the 14D class found, local anomaly cancellation leaves content free (C255, C256) |

B1 to B3 and B5 are different objects with different dynamics; whether two of them can be identified in
one construction is NOT SCREENED.

## 3. The matrix

Each cell: what the pair gives; recorded constraints; what is open.

| | B1 isometries | B2 structure group | B3 spin connection | B4 inner fluctuation | B5 finite algebra |
|---|---|---|---|---|---|
| **A1** | Standard reduction applies [MEMORY]. A product solution needs equal Einstein constants (rho6^2/rho3^2 = 5/2 for round spheres) and is linearly unstable without further fields (FCA 7-8, hand check [INFERRED]). C259: exact unwarped truncations keep at most one su(2) (control model). Open: warped products, other Einstein metrics (Bohm sequences, SCREENED second hand), added fields | UNDEFINED until a fluctuation ansatz is given; its dynamics would come from the metric sector [INFERRED] | UNDEFINED, same | UNDEFINED in this class: no spectral triple [INFERRED] | amounts to adding gauge fields by hand (B6); C258 applies to a quadratic, metric-only gauge energy on a round sphere factor (conditional) |
| **A2** | Torsion is algebraic and vanishes in vacuum in the minimal case; that vacuum construction is rejected (C134, C207); no source for a fermion condensate (C137). Open: non-minimal couplings and torsion terms with their own dynamics (C124 lists invariants; C132) | UNDEFINED; the connection is independent here, so an ansatz could be posed. NOT SCREENED | UNDEFINED; here the spin connection is a field of the theory, so this is the nearest class for B3 [INFERRED]. NOT SCREENED | UNDEFINED in this class | as A1/B5 |
| **A3** | Lovelock k = 0..6 in D = 13, seven constants [INFERRED, standard; original not opened]; no 13D Lorentz Chern-Simons form (C124). Open: vacua, radius relation and stability of the product for k >= 2 (NOT SCREENED); higher derivatives beyond Lovelock (C261: a stability demand selects nothing unless the action is declared fundamental) | UNDEFINED | UNDEFINED | UNDEFINED in this class | as A1/B5 |
| **A4** | The expansion contains Einstein and curvature-squared terms (Chamseddine-Connes, SCREENED). Mixed metric components were not included in any recorded computation: NOT SCREENED | UNDEFINED unless the algebra generates this connection | UNDEFINED, same | EXAMINED in part: internal fields only (G28); the coupling ratio obtained depends on trace normalisation, spinor count and radii (C262 section 2.5). Fluctuations along spacetime: NOT SCREENED | the standard almost-commutative setting gives 4D gauge fields from the finite part [MEMORY]; here the algebra is an input and two statements about the first-order condition conflict (C262 section 2.1). A 13D parent for it is not given |

B6 with any action: A1 or A3 with an independent gauge sector is the setting of C255 and C258. No other
combination with B6 was screened.

## 4. Results that do not depend on the choice

| result | what it does not depend on | premises it does depend on |
|---|---|---|
| zero net index for any elliptic differential operator on the internal space (C253, part 1; textbook) | action; which connection or bundle enters the operator | smooth closed 9-dimensional internal space, elliptic differential operator; the equivariant form is [INFERRED] |
| statement S1: the conjugation preserves the kernel (screen note) | action | untwisted Levi-Civita Dirac operator, dim K = 1 mod 4; not reviewed |
| natural metric field equations satisfying the Helmholtz conditions come from a natural Lagrangian unless n = 3 mod 4 (Anderson, read through a survey) | which action | equations natural and metric only; says nothing about which one |
| a single 14D Weyl spin-1/2 field is gravitationally anomalous (C254) | action without compensating terms | 14D, that content only |

Not in this list, because they depend on a choice: equal left and right counts (C252: one premise is the
same gauge action on both, a G3-type statement); no zero mode on the round product (KT-8: Levi-Civita on
S^3, twist pulled back from S^6); C258, C259, C260 (stated action classes or premises).

## 5. Unexplored or half-explored routes

| route | what must be stated before it can be posed | status |
|---|---|---|
| warped products | warp ansatz and action | NOT SCREENED |
| non-round Einstein metrics on S^3 x S^6 | A1 and a reason to pick one | SCREENED (second hand); more backgrounds, not fewer |
| inhomogeneous nearly-Kahler S^6 | which structure and why | SCREENED (abstract) |
| Lovelock terms k >= 2 on the product | the seven constants or a rule for them | NOT SCREENED |
| spectral action of the twisted operator, of the torsion family, or with mixed components | the operator, the algebra, the test function | NOT SCREENED (skew-torsion literature: titles only) |
| sourced form field on S^6 | the field and its coupling | EXAMINED: no declared field supplies it (FCA 4); the list of fields is open (G4) |
| compensating sectors (Green-Schwarz, inflow), self-dual forms, spin-3/2 | the sector | spin-3/2 EXAMINED conditionally (C260, weakened); others NOT SCREENED |
| gauge fields from non-isometric directions (arXiv:2506.09126) | the deformation and its dynamics | SCREENED: the chiral mechanism there needs even dimension; massive-field content in 9 dimensions NOT SCREENED |
| boundary, singularity or orientation-reversing quotient on S^3 (candidate C of C253) | the space | NOT SCREENED beyond an inference for the round quotient |
| non-elliptic (subelliptic) internal operator (candidate A) | a covariant 13D origin | EXAMINED as a non-covariant example (C253) |
| extra circle, 14D (candidate B) | a principle fixing content and integers | in reserve |
| composite gauge field from a coset structure (an H-connection on G/H as a field) | the sigma-model fields and action | NOT SCREENED |
| reality conditions in 13 Lorentzian dimensions (symplectic Majorana) | the condition and field doubling | recorded as not computed (C137) |
| a different internal space | a selection rule not using the target | NOT SCREENED |

## 6. What each choice would unlock, and what needs the owner

| choice | unlocks | does not settle |
|---|---|---|
| G1 alone | vacuum equations and stability on a stated background; whether C258 or C259 apply | which fields are 4D gauge fields |
| G3 alone | the gauge algebra and the representation of zero modes | dynamics, couplings, vacuum |
| G1 and G3 together | whether a 4D gauge theory exists in the construction at all | the fermion field (G2), the field list (G4), required properties (G5), architecture (G6) |

G2 and G6 sit upstream: a chirality or counting statement made after fixing G1 and G3 still depends on the
fermion field and the dimension.

**Decisions only the owner can make:** which (action, gauge source) cell, if any, to define; whether the
finite algebra may remain an input; whether an independent bundle is admitted; the list of mandatory
properties (G5). Under the selection task none may be justified by the spectrum to be obtained.

**Derivable without those decisions:** section 4; the screens of section 5 as reading tasks; writing down,
for one cell, the missing definition that makes it a mathematical object (cells marked UNDEFINED).

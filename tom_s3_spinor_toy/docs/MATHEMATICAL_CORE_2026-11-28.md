# Mathematical core extraction, stage 1 (C263, 2026-11-28)

Reading stage. No recorded computation was rerun; two new small checks were added. No file of the
project was edited. No result is called new. Criteria: `experiments/20261128-c263-mathematical-core-extraction/claim.md`.
[INFERRED] marks an argument made here and not machine-checked.

## 0. Result in brief

1. **No result meets all publication criteria today** (K4): none is at once beyond a short consequence
   of known theorems, fully proved or robustly established, and literature-checked. No potentially new
   mathematical statement was established.
2. The central S^6 index and kernel computations are classical (Bott's equal-rank index theorem;
   Slebarski's kernel theorem). A formula the project records as "general proof open" follows from
   them up to an orientation convention, and so does "index three is impossible" for irreducible
   twists.
3. Most negative results are instances of a few classical constraints. Listing them together is a
   useful survey and not a new theorem.
4. Zero mode and finite states: evaluation at a point is a natural map, but into the fibre of the bundle
   on which the operator acts. The 32-state table is the fibre of another bundle. Every route that
   respects the stabiliser symmetry reaches only its invariant (colourless) part.
5. Found on the way: a parent-repository paper and registry still carry a result that the project's own
   later independent study rejects (section 7).

## 1. Sources and their reliability

- This subproject: `CLAIM_LEDGER.yaml` (243 entries): statements of the proved ones and identifiers of
  the rest, selected entries in detail, a few decision files. The ledger status "PROVED" was not taken
  as proof.
- Outside the subproject and the study folder `GeoSpectra_independent_study_2026-10-15`: a read-only
  survey by a delegated agent. Three of its claims were re-checked (product operator, threshold note,
  study report against the registry); the rest is [INFERRED].
- The correspondence line was not assessed for publication and not touched.
- Literature: text read in the relevant passages for arXiv:math/0005056 (sections 1, 2, Theorems 3
  and 4), arXiv:math/9808133, arXiv:0812.0165 (equations 28 to 31) and arXiv:1011.4456 (abstract and
  the odd-odd construction); abstract only for arXiv:math/0609063; titles or abstracts only elsewhere.
- Review: one context-blind skeptic of the same model family returned WEAKENED on the first version;
  its findings are applied; the corrected text was not reviewed again.

## 2. Results

Classes: KNOWN, APPLICATION, COMPUTATION, CANDIDATE (definitions in the claim file).

### R1. Index and kernel of invariant twisted Dirac operators on S^6 = G2/SU(3) — KNOWN

- **Premises.** G = G2, H = SU(3), equal rank. U_mu an irreducible representation of H; Theorem 3
  states the operator from S+* (x) U_mu to S-* (x) U_mu (dual half-spin bundles), Theorem 4 the cubic
  operator on S (x) U_mu without a chirality split.
- **Statement.** G-equivariant index = +-V_(w(mu + rho_H) - rho_G) if some Weyl element w makes that
  weight dominant, else zero (Landweber, arXiv:math/0005056, Theorem 3; going back to Bott). For
  Kostant's cubic operator the kernel is exactly that representation or zero (Theorem 4, Slebarski).
- **Consequence for SU(3) type (p, q).** For p > q the highest weight is (p - q - 1, q) (first label:
  the seven-dimensional fundamental), the sign flips under p and q exchanged, and the index vanishes at
  p = q. Hence |index| = |(p-q)(p+1)(q+1)(p+q+2)(p+2q+3)(2p+q+3)/120|, the Weyl dimension formula.
- **Check.** `check_s6_index_bott.py`, 6/6 for 0 <= p, q <= 30. What it establishes: the recorded
  polynomial equals the G2 Weyl dimension at the shifted weight (an algebraic identity), so its
  magnitude is that of Bott's index. It does not fix the overall sign: the dual spinor convention and
  the exchange of p and q each flip it, and one global sign absorbs both. Signed or chirality-labelled
  statements, including C21, are not settled by it. The recorded formula came from an external source
  of unverified authorship (index-formula decision); the project's geometric evidence is a Chern-root
  computation at a few weights.
- **What it settles in the record.** Claim A of round `20260715-round-su3-index-map-audit` ("supported
  on controls, general proof open") follows for the homogeneous connection, and for every connection by
  homotopy invariance of the index. Claim B there (index never three) follows because G2 has no
  irreducible representation of dimension 2 to 6. The values for (2,0), (1,1), (3,0) follow.
- **The S^- twist.** As an SU(3) representation it is 1 + 3 (or the conjugate). The trivial summand has
  singular weight and gives zero; the three-dimensional one gives the trivial G2 representation up to
  sign. So index one and a G2-invariant kernel (ledger C1, C2, rounds 92 and 107).
- **Levi-Civita operator.** The index is the same (same symbol). Theorem 4 is not about it. Its twist
  carries the Levi-Civita connection (round59 route A, lines 112-123 and 258-265), so it is a piece of
  d + d* and its kernel is harmonic: one combination of the constant and the volume form (C262 reading,
  checked by the reviewer). Any comparison of C21 with observed chirality is dropped here.
- **Domain.** Compact equal-rank homogeneous spaces; nothing about non-invariant operators' kernels.

### R2. Cartan-Schouten family on S^3 and its spectral action — KNOWN (immediate special case)

- **Premises.** Unit S^3 = SU(2); spectrum of D^t: eigenvalues +-k + x with k = n + 3/2, x = 3(t - 1/2),
  multiplicity (n+1)(n+2) for each sign (recorded, C44, C55, C177).
- **Known.** For x = 0 this is Chamseddine and Connes, arXiv:0812.0165, equations 28 to 31: the weight
  k^2 - 1/4 on half-integers, Poisson summation, and rapid decay of the remainder for Schwartz test
  functions. The shift x only changes variables in the leading term and adds a phase elsewhere.
- **Statement used here** (even Schwartz g, bounded x):
  Tr g(D^t/L) = L^3 M2 + L M0 (x^2 - 1/4) + O(L^-N), M0 the integral of g, M2 of u^2 g.
- **Consequence.** If M0 > 0, then for large L the value t = 1/2 is a strict local minimum and the flat
  points are not singled out. This implies the large-L sign behind C177 (no bound is given at fixed L;
  C177 includes L = 3) and matches the combination (9(2t-1)^2 - 1) of C176.
- **Check.** `check_s3_torsion_poisson.py` [VERIFIED-INLINE], Gaussian only: agreement to 3e-14 at
  L = 2 and 5, visible remainder at L = 1; the control without -1/4 fails.
- **Related, not opened.** Spectral action with skew torsion: Hanisch, Pfaeffle and Stephan,
  arXiv:0911.5074, and Pfaeffle and Stephan, arXiv:1101.1424; quotients of SU(2), arXiv:1010.1827.

### R3. Even doubled triple over SU(2) built with inversion (C43 to C60) — APPLICATION, partly argued

- **Premises.** Two copies of L2 spinors with D^0 and D^1 (equivalently a mirror pair), grading
  U_inv (x) s1, algebra and real structure as in each round.
- **Reduction [INFERRED].** Inversion gives U D^0 U* = -D^1; take U^2 = 1 (a choice, C56). Conjugating by diag(1, U)
  turns diag(D^0, D^1) into D^0 (x) s3, the grading U (x) s1 into 1 (x) s1, and the action of a function
  f into diag(f, f o inv). So this is the usual doubling of an odd triple, with the algebra represented
  twisted by inversion on the second copy. The vanishing of the even index pairing is what such a
  doubling does generically.
- **Recorded statements.** Mirror and grading exist for every t (C44); an isolated four-dimensional
  kernel (C47); vanishing pairing, so a necessary condition for Poincare duality fails (C49); no real
  structure admits an algebra mixing the sectors (C50, C51); orientability fails because the grading is
  not local (C52 to C54); two choices of real structure give KO-dimension 2 or 4 (C57, C60).
- **Proof status.** Mixed. Some steps are exact identities; several rest on finite models (a
  16-dimensional model, truncations such as N = 32) and some unboundedness arguments are marked in the
  record as inferred and not verified (C50 step W1b; C54). Nothing was rerun.
- **Literature.** Dabrowski and Dossena, arXiv:1011.4456, treat two real structures in the even case and
  a doubled construction in the odd-odd case; whether it covers the KO statements here was not worked
  out. Freed's theorem for an orientation-reversing involution and its noncommutative form (Y. Wang,
  arXiv:math/0609063, abstract).
- **Publication status.** On hold: first compare with the doubling literature, then prove at operator
  level whatever is left.

### R4 to R8. Smaller items

| id | statement and premises | proof or check | domain | class |
|---|---|---|---|---|
| R4 (C183) | on the four homogeneous nearly-Kahler 6-manifolds a vanishing step holds iff Lambda^2(m^(1,0)) shares no constituent with its dual | Schur; recorded 4 of 4, torus-weight proxy | those four spaces | KNOWN |
| R5 (G44, G102, C78) | three triality representations restrict to isomorphic G2 modules, so no G2-natural construction separates them; centraliser computations | restriction of representations; recorded exact or numeric checks | G2-natural constructions | KNOWN |
| R6 (C253) | a Heisenberg-elliptic operator on S^3 has nonzero index | numerical reproduction of a Baum-van Erp example | that example family | KNOWN (computation reproducing literature) |
| R7 (C255, C256) | a field content with vanishing degree-16 anomaly polynomial and nonzero protected index; triviality of a global invariant for it | exact rational check; analytic premises listed as unverified; index rule is an input | one 14-dimensional setting | APPLICATION, not literature-checked |
| R8 (Track A) | H = D^2 (x) 1 + 1 (x) P with D diagonal: product eigenvectors, so inverse participation ratio in that basis is that of the circle operator P | code `s3_s1_product_discretized.py`; degenerate multiplets allow other bases | that discretisation | KNOWN; limits the physical reading of the runs |

### R9. Telling two manifolds apart from noisy graph spectra — COMPUTATION

- **Premises.** kNN heat-kernel Laplacians (k = 8, 12, 24) of independent random samples of
  S^3 x S^1, S^2 x S^2, T^4, S^2 x S^1; one diagonal noise model; fingerprint of low eigenvalues.
- **Recorded results** (study report, hashed code, context-blind recomputation by the same model
  family): without noise the area under the ROC curve rises from 0.83 at N = 72 to 1.000 at N >= 576;
  product-grid sampling removes the separation; the noise half-point measured relative to the spectral
  scale does not depend on k (4.00, 3.93, 4.12; the absolute one varies by 2.2) and grows with N, exponent 0.567 [0.494, 0.647] on one endpoint and 0.24 to 0.54 depending on
  the damage measure.
- **Limits.** Several registered hypotheses refuted, the main mechanism rules returned "undecided",
  four geometry pairs, one noise model; later stages found the reduced model reproduces ensemble curves
  but not individual graphs, and that correlated noise acts through an effective amplitude.
- **Literature.** Spectra of graph Laplacians on noisy point clouds are an active topic
  (arXiv:2011.10725, 2611.23573, 2611.31047; abstracts seen only). None seen measures this
  discrimination half-point; one discovery search.
- **Check.** Recorded; not rerun.

### Further items classed KNOWN

Functions cannot carry a spinor representation (C179); equal Hom dimensions under an equivariant
isomorphism, formalised in Lean (C199); spin-weight ladder closure (C221, C244); closed Legendre
coefficients of two half-angle functions (C257, an exercise); holonomy on lens spaces (C167);
rigidity of the canonical instanton (C175, quoted theorem); the Levi-Civita operator as a multiple of
Kostant's cubic term (C144); a heat coefficient of S^6 (C219); weak instability of gauge fields on
round spheres (C258, classical stability theorems with a stated extension); product Dirac decoupling.

## 3. Classification summary

| class | items |
|---|---|
| known mathematics | R1, R2, R4, R5, R6, R8, further items |
| new application of known mathematics (novelty not established) | R3, R7 |
| computational results not found in the sources checked | R9 |
| potentially new mathematical statements | none established |

## 4. Negative results and what already implies them

| constraint | recorded instances |
|---|---|
| equal-rank index theorem: kernel content is representation data of the twist | C1, C2, C141, rounds 92, 107, the index-seven candidate, G30, G44 (with R5) |
| positive curvature (Lichnerowicz) and odd dimension | G8, KT-8, G31, G49, the premise of C253 |
| product factorisation with no correlation between chiralities: equal left and right counts | C252 |
| restriction to G2 hides triality (Schur) | G44, G102, C173, C191, the Yukawa degeneracy statement, GAP-4 |
| topology of S^6 (vanishing groups) | G34-A2, G34-D1, G36, G42 |
| homogeneity under rescaling: power laws only, a new scale needs a new input | G85B, G86A, G86B, G103, G104 |
| symmetry t to 1 - t: even spectral functionals cannot prefer a flat point | C37, C134, C176, C177, C121 and C138 for odd ones in the tested sense |
| selection criteria inherit the freedom of the assumed action | C258 to C261 (a statement about method, not mathematics) |

The assignment of instances to rows is [INFERRED]; most were not re-read.

**Is there a stronger single statement?** The widest one the table supports: for invariant operators on
a compact equal-rank homogeneous space, any count or representation content of the index is an input,
namely the choice of twist. This is a restatement of Bott's theorem. The rows do not share one
hypothesis set, so merging them into one theorem would add assumptions.

## 5. Zero mode and finite space of states

Objects:

1. K = kernel of the operator on S^6, a representation of the isometry group G (G2, or Spin(7) with the
   Levi-Civita twist); here one-dimensional and invariant.
2. The fibre at a point of the bundle on which that operator acts, S (x) S^- (8 x 4 = 32), a
   representation of the stabiliser H.
3. All sections of that bundle, which by Frobenius reciprocity contain every G-type allowed by the fibre.
4. The 32-state table: the fibre of a different bundle, spinors on the S^3 x S^6 product with a
   four-component factor for S^3 (that count is disputed, C262). The two dimensions 32 coincide; the
   representations do not.

| candidate map | hypotheses needed | what it can do |
|---|---|---|
| any linear map | none | exists in abundance; carries no information |
| evaluation of a zero mode at a point, K to object 2 | a base point | H-equivariant and natural; image in the H-invariants of S (x) S^-, here a line |
| evaluation followed by a map from object 2 to object 4 | an H-equivariant map between two different fibres, not given | whatever the map, a zero mode lands in the H-invariants of the table |
| any Gamma-equivariant map K to a finite space V | a homomorphism Gamma to G; for Gamma = H it is the stabiliser inclusion once colour is identified with it (preprint 195-196, 276-277) | image in the isotypic parts of V of the types in K (Schur); K trivial gives V^Gamma |
| the same for a symmetry of V with no map to G (unitary group of a finite algebra) | none given | equivariance undefined |
| tensor construction K (x) V | V given independently | no derivation of V; it is an input |
| choose the twist so that K is a wanted representation | equal rank | possible for representations of G (Theorem 4); the choice is the input |
| use non-zero modes | a rule selecting them and removing their eigenvalue | every allowed type is present; no such rule is stated |

So a natural map exists, to the fibre of the operator's own bundle; no map to the table is given, and
none is postulated here.

For the case at hand [INFERRED]:

- Under SU(3) the fibre S (x) S^- has three invariants (two of one chirality, one of the other, as in
  the round59 certificate); the table has eight, four copies of 1 + 3 + 3-bar + 1. With H = SU(3) any
  equivariant route from K reaches only these colour singlets, with no preferred direction in the table.
  With Spin(6) = SU(4) inside Spin(7) the table is four copies of 4 + 4-bar, has no invariants, and the
  composite is zero. Coloured states are unreachable.
- Other twists realise other kernels: type (2,0) gives the seven of G2, which is 1 + 3 + 3-bar under
  SU(3) (up to the orientation convention). On Spin(7)/Spin(6) the twists with highest weight (1,1,1)
  or (1,1,-1) in the orthonormal basis of so(6) give the eight-dimensional spinor, 4 + 4-bar, from
  Theorem 3. All representations of G2 and of Spin(7) are self-conjugate, so no complex representation
  of these isometry groups arises from S^6.
- On the full round product S^3 x S^6 the kernel is empty. A torsion family on S^3 gives zero modes at
  isolated values only together with a twist on S^6 that has a kernel; untwisted, the S^6 factor has
  none.

What would be needed, none of it assumed here: a map between the two fibres fixed without reference to
the wanted states, a rule fixing the twist, and an operator on the whole space with a non-empty kernel.

## 6. Publication candidates

Ranked by distance from the criteria, none meeting them:

1. **R9**, the only item independent of the original architecture in subject as well as in logic. Missing:
   a mechanism or forward model that predicts the half-point (the study's own next step), a second noise
   model, and a real literature review.
2. **An expository note** built from R1, R5 and section 5: what is input and what is output when zero
   modes are counted on a homogeneous space. Known mathematics; useful only as exposition or correction.
3. **R3**, on hold: much of it may be the standard doubling. Needs that comparison first.

## 7. Corrections proposed and not applied

- Claim A and Claim B of the index-map round: cite Bott and Slebarski; Claim A need no longer be open
  for the homogeneous connection.
- Parent repository: `CLAIMS_REGISTRY.md` entries 12 to 14 and `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md`
  rest on the legacy phase diagram; the study report of 2026-10-15 finds it is no evidence of
  recoverability (distance not on common bins, sampling that removes the signal at zero noise, a solver
  tolerance error).
- Parent repository: the statement that all controls stay below a fixed fraction of the ring value is
  contradicted by raw data (`reports/GATE4C_THRESHOLD_ORIGIN_NOTE_v0.1.26.md`); several summaries still
  carry it.
- Ledger: C23 and the entry beside it record that one explicit construction of a parallel spinor at
  t = 1, in one frame, works only for the sign of the structure constant opposite to the calibrated one.
  The calibrated spectrum still has a two-dimensional kernel at t = 1 (n = 0, negative branch), so this
  concerns the construction and not existence; the record should say so where that construction is cited.

## 8. Limits

One reader and one same-model review round; corrections not re-reviewed. Most ledger entries seen only
as statements or identifiers; parent repository largely
through the agent survey. No recorded computation rerun. Literature searches few; the arXiv interface
was rate-limited and one search service had no credits. "Not found" never means absent.

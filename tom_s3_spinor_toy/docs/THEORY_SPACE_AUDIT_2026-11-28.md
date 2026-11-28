# Space of admissible theories: axioms, action classes, invariant constraints (2026-11-28)

Reading and classification; no large computation. Question type: descriptive. No parent action is
chosen. Builds on `FIELD_CONTENT_AUDIT_2026-11-28.md` (partial reading, one reader); labels marked
[INFERRED] are this reader's judgement.

## Stage 1. What kind of statement each premise is

"Target-motivated" marks a premise whose recorded reason is the physics to be obtained.

### Fundamental axioms (kinematic only)

| id | statement | source | note |
|---|---|---|---|
| A1 | fields live on a product of four-dimensional spacetime and a compact space (Kaluza-Klein) | preprint 183-197 | the choice of the compact space is not part of this axiom |
| A3 | fermions are spinors on which a Dirac operator of that geometry acts | preprint 292-294 | representation and chirality not fixed; the same passage reads the spinor as one Standard Model generation, which is a target |

No action, no field equations and no covariance principle are written as axioms. The separation of
these two from working hypotheses is itself [INFERRED]: no document orders its premises. The rule that
gauge potentials are spin-connection components is listed below as a hypothesis (H0): it is a
mechanism chosen to obtain gauge fields.

### Working hypotheses

| id | hypothesis | target-motivated? |
|---|---|---|
| H0 | four-dimensional gauge potentials are components of the spin connection (preprint 1459-1461, 1610-1611) | yes: chosen to obtain gauge fields; other documents use other sources (field audit section 3) |
| H1 | internal space S^3 x S^6, thirteen dimensions | yes: chosen to produce a Pati-Salam-type algebra (preprint 190-198) |
| H2 | round product metric, product connection | partly: the bi-invariant metric on S^3 is used to obtain SU(2) x SU(2) (preprint 193-195) |
| H3 | nearly-Kahler structure G2/SU(3) on S^6 | partly: the uniqueness argument refers to Standard Model quantum numbers (preprint 199-204) |
| H4 | one 13D Dirac field (premise P1 of C252) | partly: introduced where its decomposition is matched to one generation (preprint 292-299); whether forced is open |
| H5 | S^1 factor, 14D (C253-C256) | yes: introduced for chirality |

### Mathematically derived consequences (each conditional on the hypotheses named)

| result | conditional on |
|---|---|
| index of D_S6 twisted by S^- equals 1 | H1, H3, the twist |
| the full product operator has no zero mode (KT-8) | H1, H2, Levi-Civita on S^3, twist pulled back from S^6 |
| no SU(4) among the isometries (G97) | H1, H2 |
| G2 identifies the three triality representations (G44) | H3 |
| twisted-kernel floor results (C141, C147) | H3, chosen twist family |
| vectorlike spectrum (C252) | its premises P1-P5 |
| single 14D Weyl field is anomalous (C254) | H5, no compensating terms |
| anomaly cancellation compatible with a chiral index (C255), trivial global anomaly for that witness (C256) | H5, chosen content |
| conditional stability and reduction statements (C258, C259) | stated classes only |

### Desired physical results (not usable as premises)

Three generations; a Standard Model or Pati-Salam gauge algebra; the content of one generation and a
right-handed neutrino; chirality; a mass hierarchy; the coupling ratio and Weinberg angle; stabilised
moduli and a radius; a Higgs field.

### Structures added to remove obstacles

| addition | obstacle |
|---|---|
| torsion parameter t on S^3 | KT-8 |
| twist by S^- | vanishing untwisted index |
| Spin(8) fibre symmetry, three channels | channels equivalent under G2; count of three |
| finite triple A_F, H_F, D_F | Higgs, Yukawas, mass hierarchy |
| potential with free lambda, Casimir energy, D2 instanton, fluxes | moduli stabilisation |
| extra S^1, independent gauge group, flux integers, subelliptic operator | chirality |

### Places where a desired result is used as a premise

A_F is "reconstructed to match the known structure" (preprint 348-352); H1 and the uniqueness
argument for S^6 refer to Standard Model data; the count of three enters through the choice of
channels; the B - L generator is identified from the fermion charge content, its geometric origin
left open (preprint 279-287); G51 imposes the Standard Model coupling ratio as a constraint on the radii. Under the
selection task none of these may act as an input.

## Stage 2. Classes of parent action

| class | input data needed | free parameters | independent fields | admissible interactions | constraints and project record |
|---|---|---|---|---|---|
| Einstein-Hilbert with L | manifold, dimension, signature; matter added by hand (spin structure, representation) | Newton constant, L, matter couplings | metric, chosen matter | minimal coupling, plus any matter terms chosen | second-order equations; a product vacuum needs equal Einstein constants and is linearly unstable without further fields (field audit sections 7-8); C259 |
| Einstein-Cartan | coframe and spin connection varied independently; spinor representation | G, L, non-minimal fermion couplings; further torsion terms (Holst and Nieh-Yan in four dimensions, Lovelock-Cartan terms in higher ones, C132, C124) | coframe, connection, matter | torsion algebraic, sourced by a fermion three-form in the minimal case | C134, C207: that vacuum is rejected; C137: condensate magnitude has no source |
| local covariant, higher order | dimension, field list, derivative order or cut-off | infinitely many couplings; with second-order equations the Lovelock terms k = 0..6 in D = 13, seven constants [INFERRED, standard; Lovelock 1971 not opened] | metric (or coframe and connection), matter | all natural scalars | C124 classified 13D Lovelock-Cartan invariants: no 13D Lorentz Chern-Simons form; C261 |
| spectral action | spectral triple (A, H, D) including the finite part, test function f, scale | moments of f, the scale, finite Dirac matrices; D itself is a choice (Levi-Civita, D(t), twisted) | metric and the inner fluctuations determined by A | those of the asymptotic expansion; Einstein, Weyl squared, gauge and Higgs terms (Chamseddine-Connes, hep-th/9606001, abstract) | A and H carry the representation content, so a triple built to match is target-dependent; G28, G38, G51, C132 P1 |

In no class are fields added here to obtain a spectrum or stability.

## Stage 3. What survives a change of parent action

### The 66 rows of the null-results index (including C261)

`python scripts/classify_null_results_by_action.py` checks that each row of `null_results/INDEX.md`
has exactly one label. Labels are reading-level [INFERRED]; a few were checked against the decision
files (G27, G30, G31, G38, G44, G51, C125, C141, C198).

| label | rows | what a change of action does |
|---|---|---|
| T: topology, representations, index, gauge equivalence | 24 | survive while the manifold, bundles and content stay; a change of architecture reopens them |
| O: a chosen Dirac operator or connection | 13 | survive only if the new action keeps that operator |
| A: a chosen action, potential, field equation or fermion term (or a premise about it) | 19 | must be re-derived for another action; C124 is a classification and holds across the invariants it covers |
| C: declared field content, with or without anomaly conditions | 3 | survive while the content stays; the anomaly result only for actions without compensating terms (Green-Schwarz, inflow) |
| R: retractions, summaries, test design | 7 | no physics exclusion of their own |

Seven rows carry no exclusion of their own, so 59 are negative results. None is independent of all
inputs: T depends on the architecture, O on the operator, C on the content and, for the anomaly,
on the absence of counterterms. Several labels are debatable (G37 is mixed).

### Tools examined

| tool | what it gives | excludes a class without a target? |
|---|---|---|
| inverse variational problem (Anderson, theorem 6, as quoted in his 1988 survey; read through text extraction) | natural metric field equations satisfying the Helmholtz conditions come from a natural Lagrangian unless n = 3 mod 4; 13 and 14 are not exceptional | only non-variational equations, which an action already excludes |
| uniqueness (Lovelock) | needs the demand of second-order equations; leaves seven constants in D = 13 | no, without that demand |
| natural Lagrangians (curvature invariants, C124) | an infinite family | no |
| compatibility conditions (C260, weakened after review) | interacting massless spin-3/2 for D = 12-14 with D-dimensional Lorentz invariance, spin <= 2, two-derivative linearisation [INFERRED] | only conditionally |
| stability of higher-derivative actions (C261) | needs the premise that the action is fundamental | no (rejected) |

## Main criterion

**Not met unconditionally.** C260 gives one conditional exclusion without using any spectrum: it
closes the spin-3/2 compensator route under premises about the action and symmetry that the
programme has not adopted. Its first, wider wording failed. It is standard physics, it does not restrict the spin-1/2 content that C255 leaves free, and
dropping a premise removes it. The anomaly result C254 (a single 14D Weyl field) holds for any
action without compensating terms.

## Limits

Partial reading; one reader; sources mostly at abstract level; class labels not independently
checked; nothing here is a theorem proved in this project. Nothing about the separate correspondence
line.

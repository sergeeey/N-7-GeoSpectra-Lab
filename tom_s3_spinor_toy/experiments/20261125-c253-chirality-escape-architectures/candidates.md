# C253 — chirality on S^3 x S^6 beyond the C252 premises: free generation, then screening

Written 2026-11-25. Section 1 was generated before the checks of sections 2 and 3 were run
(some sources were already open). Classes: S = strict continuation of the 13D construction,
E = admissible extension, A = alternative physical model. "Drops" refers to the C252 premises
P1-P5 or to the hypothesis H below.

H (index hypothesis): the internal mass operator is a local, elliptic differential operator on a
closed manifold of odd dimension. Under H the index vanishes (Atiyah-Singer; see source_register.md).

## 1. Generated mechanisms

| # | mechanism | class | drops | screening |
|---|---|---|---|---|
| M01 | other 13D fermion content (several spinors, Rarita-Schwinger, higher spin) | S | P1 | inside H: net index 0 |
| M02 | reality conditions (symplectic-Majorana pair, C137 W3) | S | P1 | inside H; a reality condition cannot create a net integer index. Caveat (skeptic): in internal dimension 9 = 1 mod 8 a real structure can carry a mod-2 (KO) invariant, not examined |
| M03 | torsion, fluxes, twisted bundles, warping on closed S^3 x S^6 | S | P2/P3 | inside H: net index 0 |
| M04 | non-product S^3-bundle over S^6 (C132 P8) | E | P2 | still closed and 9-dimensional, inside H |
| M05 | scalar mass kink (domain wall) on S^3, Callias form D + i m(y) | S | P3 | inside H on closed K (the wall bounds a region) |
| M06 | free quotient or orbifold by orientation-preserving isometries, including triality-correlated Z3 | E | P5 | projection of a vectorlike spectrum stays vectorlike unless new fields are added at fixed loci [INFERRED] |
| M07 | one extra circle: S^3 x S^1 x S^6 parent (14D, Weyl condition) with a winding gauge background | E | H: odd dimension | candidate B |
| M08 | orientation-reversing involution of S^3 (fixed S^2), boundary or end-of-world defect with localised fields | E | H: closed | candidate C |
| M09 | non-compact finite-volume or singular deformation of S^3 (Wetterich-type, cones) | E | H: closed | changes the geometry; not screened further |
| M10 | subelliptic (Heisenberg-elliptic) internal operator on the contact structure of S^3 | A | H: elliptic | candidate A |
| M11 | non-local projections (Szego, APS) or Toeplitz-type fermion operators | A | H: local | nonzero index is classical, but the action is non-local; ranked below A |
| M12 | infinitely many internal field components (non-compact internal representations, shift operators) | A | H: finite rank | index can be arbitrary; no constraint, not screened |
| M13 | noncommutative finite factor of KO-dimension 6 (Connes-Chamseddine-Marcolli type) | A | grading put in the finite factor | chirality is an input; repository OB2 line |
| M14 | non-Hermitian or PT-type internal action | A | hermiticity | if elliptic on closed K the index is still 0 |
| M15 | time-dependent internal background (spectral flow) | A | static spectrum | gives particle-number asymmetry, not a chiral static spectrum [INFERRED] |
| M16 | doubled (T-duality / generalised) geometry with a section condition | A | dimension | speculative, no operator defined; not screened |

## 2. Selection: three candidates that drop different hypotheses

- **A (leading)** — M10: drops ellipticity. Alternative model (anisotropic internal operator).
- **B** — M07: drops odd dimension. Admissible extension (14D). Topologically the twin of A: the
  Baum-van Erp K-cycle of A lives on X x S^1 with a bundle clutched by the same background field.
- **C** — M08: drops closedness. Admissible extension of the geometry. The projection or boundary
  condition itself is the chirality input. CORRECTED 2026-11-25: an earlier sentence here claimed
  that bulk fields whose boundary data extend inward cannot give a net index "by cobordism
  invariance". That is false: on the interval S^1/Z2 with psi(-y) = gamma5 psi(y), d/dy from a
  Neumann component to a Dirichlet component has one zero mode and no cokernel. Indices with local
  boundary conditions are not cobordism invariants. Whether such a kernel survives on round S^3
  with a fixed S^2 is not examined.

Note on earlier kills: the Z2 orbifold iota of round80 and boundary terms of C132 P13 concern
the selection of the torsion parameter t, not chirality; they are not used as chirality constraints.
round104 concerns iota with isolated fixed points; M08 is a different involution (codimension 1).

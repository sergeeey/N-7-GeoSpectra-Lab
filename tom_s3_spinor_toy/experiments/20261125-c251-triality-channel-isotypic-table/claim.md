# C251 — which declared subgroup identifies the three triality channels? (isotypic table)

Pre-registered 2026-11-25, BEFORE any run of the script in this folder. Predictions below are
written from standard representation theory, not from output. Revised once after the blind skeptic
review (sections marked REVISED); the prediction table and the script were not changed.
No timestamped copy of the pre-run version exists (the folder was untracked), so the pre-registration
is the author's assertion. The script was lint-cleaned before the first commit, with the same output.

## L0 gate and Zero-Signal gate

- Question type: **descriptive** (classification of restrictions of three so(8) modules to declared
  subalgebras). No causal wording is licensed. The phrase "origin of generations" is not used.
- Entity: the three 8-dimensional so(8) modules V_v (vector), V_s, V_c (half-spinors), realized
  as real 8x8 matrices from one Cl(8,0) model built on octonion left multiplications.
- Falsifiable predicate: for each subalgebra g in a list fixed below, dim Hom_g(V_i, V_j) takes
  the predicted integer.
- Measurable outcome: integer = dimension of the null space of the stacked linear system
  (rho_j(X) T - T rho_i(X) = 0 for a basis X of g), with the singular-value gap printed.
  Isomorphism of V_i and V_j under g is decided exactly by Cauchy-Schwarz on multiplicities:
  Hom(i,j) = Hom(i,i) = Hom(j,j) iff V_i ≅ V_j (real modules of a compact group).

## REVISED: what the table is and is not

An earlier chat statement, "channels are physically distinct iff Hom_G(V_i, V_j) = 0", is
**withdrawn**. The table is a representation-theoretic INPUT. It says which declared subgroups
identify which channels as G-modules. It does not say whether channels are physically distinct,
and no inequivalence criterion is claimed to be necessary or sufficient for that.

Two things must not be conflated (blind skeptic, attack D, WEAKENED):

1. Counting: whether copies of a G-module are separate degrees of freedom. A global, ungauged
   symmetry does not identify states, so isomorphic G-modules can still be separate degrees of
   freedom (Standard-Model generations; N_nu is measured from the Z width).
2. Distinguishability by gauge-invariant observables: Standard-Model generations are told apart by
   Yukawa masses, i.e. by explicit breaking of the flavor U(3), not by the fact that U(3) is
   ungauged. With exact U(3) they would be degenerate yet still counted.

The quantity that would answer the physical question is a multiplicity,
m(R) = dim Hom_{G_gauge}(R, K), K = space of low-energy (zero-mode) fermion states. Whether a
gauged symmetry that acts on that multiplicity space makes the copies "redundant" depends on what
is counted: asymptotic gauge-invariant states (gauge orbits are identified) or dynamical effects
(a gauged SU(3)_c triplet still contributes N_c = 3 to loops, for example the R ratio).
That choice is [HYPOTHESIS]-level physical input and is not made here. The table gives neither K
(blocked by KT-8) nor the list of gauged symmetries.

## Estimand sentence

We classify, for each declared subalgebra g in {so(8), so(7)_v, so(7)_s, so(7)_c, g2, su(3), so(6)},
the dimensions dim Hom_g(V_i, V_j) and the isomorphism classes of the three 8-dimensional so(8)
modules, descriptive, exact (null space of a real linear system).

## Predictions before data (unchanged)

| g | classes of {v,s,c} | Hom(v,s) | Hom(v,c) | Hom(s,c) |
|---|---|---|---|---|
| so(8) | {v},{s},{c} | 0 | 0 | 0 |
| so(7)_v | {v},{s,c} | 0 | 0 | 1 |
| so(7)_s | {s},{v,c} | 0 | 1 | 0 |
| so(7)_c | {c},{v,s} | 1 | 0 | 0 |
| g2 | {v,s,c} | 2 | 2 | 2 |
| su(3) in g2 | {v,s,c} | 6 | 6 | 6 |
| so(6) | {v},{s,c} | 0 | 0 | 2 |

REVISED scope of the su(3) row: su(3) is the stabilizer in g2 of a vector of Im O, that is the
isotropy algebra of S^6 = G2/SU(3), the embedding relevant to this construction. For su(3) embedded
through the adjoint representation 8 into so(8) the skeptic finds Hom = 1 on every pair and on the
diagonal. So the row is not a statement about "su(3)" in general.

Matches on record (not independent): G44-B1 (g2: 8_v ≅ 8_s ≅ 8_c), G102 (Hom_g2 = 2),
C61/C63 (su(3): Hom = 6, so(8): 0).

Controls: homomorphism check; Schur positive control Hom_so8(V_i,V_i) = 1; conjugated-copy control;
negative control: random antisymmetric matrices instead of a representation give Hom = 0.

## Decision rule

If any prediction fails: audit the construction first (convention, tolerance, subalgebra
dimension 21/14/8/15), not the physics.

## What this result does NOT mean

1. It does not say how many generations exist or that three channels give three zero modes.
2. It does not establish that Z3 triality or any Spin(8) element is a physical (gauged or global)
   symmetry of the S^3 x S^6 construction; the repository's own status is UNDECIDED
   (L3B_SPIN8_INTERFACE_SPEC.md lines 899, 922; OPEN_BLOCKERS.md OB11(iii)).
3. It does not touch KT-8 (no zero mode of the full operator); a side arithmetic check is logged
   separately and is not part of this claim.
4. A class of size k (isomorphic channels) is a k-fold multiplicity space, not a redundancy.
5. Isomorphism here is over R. Under so(6), 8_s and 8_c are 4 + 4bar: isomorphic as real modules
   but not as complex-linear modules with a fixed complex structure. If fermions carry a fixed
   complex structure with a U(1) charge, the s ≅ c identifications under so(6) and su(3) are
   overcounted [HYPOTHESIS, skeptic attack C; not computed].

## Side check (not part of the claim)

Round S^3 x S^6, Levi-Civita connection: Friedrich/Lichnerowicz bound D^2 >= (n / (4(n-1))) scal_min
with n = 9, scal = 36 gives 81/8; product spectrum minimum of D^2 is (3/2)^2 + 3^2 = 45/4 using the
sphere Dirac spectrum +-(n/2 + k) [MEMORY, standard, to be sourced]. Both positive: no harmonic
spinor for the untwisted full operator, consistent with ledger row C3_KT8_NO_ZERO_MODE.
Torsion-deformed or twisted families are a different operator and are not addressed here.

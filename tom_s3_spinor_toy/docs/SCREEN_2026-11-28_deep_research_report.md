# Screen of a second external report: Yang-Mills, Dirac, spectral geometry, Kaluza-Klein (2026-11-28)

Input: a "deep research" report supplied by the owner. Screen against the records of this repository and,
where it mattered, the primary text. Reading only: no computation, no ledger entry, no change of an existing
record, not independently reviewed. The tasks proposed in the report were not run. Nothing here concerns the
separate correspondence line.

## 0. Verdict

Little is new. No proposal fixes an input that is free now. Its three tasks are either already recorded or
decided by existing results. Two papers outside the report are worth a pointer.

## 1. The report against the records

| item of the report | what the repository has | reading |
|---|---|---|
| gauge fields from isometries meet the Atiyah-Hirzebruch / Witten obstruction (its main result) | C252 H1 already works from Baptista, arXiv:2506.09126; C255 section 4 rejects pure metric Kaluza-Klein; C262 lists the theorem; C253(1): on the 9-dimensional internal space any elliptic differential operator has zero net index | known |
| the same, stated for any "natural" equivariant internal operator | D_S6 twisted by S^- is natural and equivariant and has index of magnitude one in the trivial representation (C1; C262: the twisted case is not covered by the untwisted theorem). The passage read in 2506.09126 states the theorem for the Dirac operator of K | overstated |
| instanton deformations as the kernel of a torsion Dirac operator (Charbonneau-Harland) | C175 (read from the PDF), G48 | known; on G2/SU(3) the two bundle problems it contrasts coincide, since H = SU(3) |
| homogeneous index formula (Landweber, Bott) | C263, item R1 | known |
| stability and truncation theorems | C258, C259 | known |
| mass gap section | correct as far as read; no use here | none |
| repository facts | `PARENT_ACTION_GATE.md` and `TRIALITY_DISTINGUISHABILITY_GATE.md` are on `main` under `tom_s3_spinor_toy/`, although the report calls them unavailable; the cycle closure note is indeed not public | partly wrong |
| sources | cited by opaque handles; only the ones traced here were checked | not traceable as given |

## 2. Its three tasks

| task | status without any new run |
|---|---|
| gauge-origin gate | the table of candidate connections exists (field-content audit, section 3); the choice is gap G3, an owner decision. The task's own stop rule ("underdetermined") describes the present state. Its extra columns (variations, redundancy, kinetic term, equations) can be filled once G1 and G3 are fixed |
| stable twists on G2/SU(3) | decided by reading: the curvature of the canonical connection on any bundle P x_H E is the representation applied to the same h-valued 2-form (arXiv:1510.07720, equations 10 and 21), so each is an instanton [INFERRED], and instantons solve the Yang-Mills equation of every torsion connection of the family (same paper). Existence therefore excludes no twist. With ordinary weak stability on S^6 only flat connections remain (C258, theorem seen as an abstract), so the intersection with a nonzero index is empty [INFERRED]. It selects nothing either way |
| non-Killing deformation on the full product | the internal space is 9-dimensional, so no net chirality arises from any elliptic differential operator (C253(1)); the chiral mechanism of 2506.09126 needs even dimension (recorded under C252 H1); a small metric deformation keeps positive scalar curvature, so no zero mode appears [INFERRED] |

## 3. What is new to the repository

| source | read | content | limits and relation |
|---|---|---|---|
| Baptista, arXiv:2610.12548 (October 2026), not in the report | abstract and searched passages | triality rotation of a metric connection on SU(3) gives three natural Dirac-type operators, not isospectral away from the bi-invariant metric; in one example the lowest quoted eigenvalues are -3/(2a), -3(1+mu)/(4a), -3 mu/(2a) | manifold of dimension 8, not S^3 x S^6; all indices zero (Remark 6.1), so no chiral count; the operators coincide at the symmetric point, consistent with C263 item R5. The author calls the use for generations a possibility. The C262 condition "three operators separated by an invariant" is met in the spectrum only, on another space |
| Baptista, arXiv:2601.08902 | abstract, remark 6.1, part of the proof of lemma 6.4 | for the plain Dirac operator, gauge representations are self-conjugate unless dim K = 1 mod 4 | dim 9 falls in the exceptional case; what the conjugation still implies for the kernel is stated with its premises in statement S1 below. For the 14-dimensional variant (dim K = 10) the paper's result is that the route without extra gauge fields gives no complex set |

### Statement S1: the conjugation preserves the kernel (exact scope)

This replaces the shorter scope correction added after the second report (commit 25408e8). The first wording
of the row above ("the massless level stays self-conjugate") was wider than this. Not a registered claim.

**Premises.**

- P1. K is a closed Riemannian spin manifold of dimension n with n = 1 mod 4.
- P2. The spinor bundle is the complex spinor bundle of K, with no auxiliary bundle.
- P3. D is the Dirac operator of the Levi-Civita connection, with no torsion, mass or potential term.
- P4. j is the conjugation of arXiv:2601.08902, propositions 4.1 to 4.3, in Riemannian signature (s = n,
  t = 0), where only the sign sigma = -1 occurs: j is antilinear and preserves the L2 product up to complex
  conjugation, j j = +1 for n = 1 mod 8 and -1 for n = 5 mod 8, j D = -D j (equation 4.7), and j commutes with
  the Kosmann-Lichnerowicz derivative along every vector field (equation 4.6). These passages were read in a
  local text copy of the paper on 2026-11-28; they are quoted, not re-derived.

**Consequences** [INFERRED from P4, elementary; not independently reviewed].

- K1. j maps ker D to ker D.
- K2. j commutes with the orthogonal projector Q onto ker D.
- K3. j commutes with Q L_V Q for every vector field V on K.
- K4. If a connected compact Lie group (or its cover acting on spinors) acts on K by isometries, then j
  intertwines the representation on ker D with itself, so that representation is equivalent to its complex
  conjugate: an irreducible type and its conjugate occur with equal multiplicity.

**Not covered. None of these follows from S1, and none is asserted here either way.**

- A twisted operator on spinors with values in a bundle E. A conjugation of the same operator needs an
  antilinear structure on E compatible with its connection; without one, conjugation relates the operator for
  E to the operator for the conjugate bundle.
- Connections with torsion, including the S^3 torsion family of this project: not examined here.
- Non-isometric actions as representations: the compressed operators of K3 need not represent a Lie algebra,
  and the zeroth block of the paper (proposition 6.2, built from an averaged metric) need not be ker D.
- Physical four-dimensional gauge representations: they need an identification of the four-dimensional gauge
  fields, which this project does not have (gap G3), and the premises of a reduction (C252).
- Reality or chirality conditions in thirteen Lorentzian dimensions, and non-zero mass levels.

## 4. Proposals, none applied

1. Replace the [MEMORY] tags for the Atiyah-Hirzebruch statement in C255 and C262 by the secondary source
   already opened in C252 (arXiv:2506.09126, introduction and section 5); the original (DOI
   10.1007/978-3-642-49197-9_3, bibliographic record checked) was not opened.
2. Keep 2610.12548 as a pointer for the three-channel premise. Reading it in full would be a new side task
   and needs the owner's decision.

## 5. Second report: boundary of chirality for an odd-dimensional internal space

A follow-up report supplied the same day. Reading only; its proposed check was not run.

| item | reading |
|---|---|
| in 2601.08902 the zeroth block is preserved by the conjugation, but equals the physical kernel only for an isometric action | correct, checked against proposition 6.2; used for the first correction, now statement S1 |
| a 13-dimensional single complex Dirac field has no internal grading that fixes a 4D chirality; no Weyl or Majorana condition in 13D | restates C252 and its premise of no reality condition; the symplectic-Majorana variant, recorded as not computed (C137), is not addressed |
| the standard way out is an even total dimension with a higher-dimensional Weyl condition | already tried: C254 (the minimal 14D Weyl model is anomalous), C255 and C256 (anomaly-free content exists, content and flux integers are inputs); reserve C253-B. The report does not mention that for pure metric Kaluza-Klein the same source excludes even internal dimensions by the isometry argument (2506.09126, introduction and proposition 1.1) |
| proposed next step: test the reality type of the actual twist on S^6 and see where conjugation sends the kernel | nothing to decide in the recorded architecture: for the round S^3 the full product operator has an empty kernel (KT-8), and the kernel on the S^6 factor is one invariant mode (C1, C2; C262), a self-conjugate representation whatever the type of the bundle; where the S^3 torsion family gives zero modes (C38: dimensions (1,2) or (2,1) under SO(4)) they are a doublet of SU(2), also self-conjugate [INFERRED] |
| Wetterich 1983 statements | not opened [UNKNOWN] |

Nothing new enters the programme from the second report.

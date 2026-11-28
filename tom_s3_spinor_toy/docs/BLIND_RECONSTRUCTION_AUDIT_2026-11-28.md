# Blind architecture reconstruction (C262, 2026-11-28)

Descriptive audit of what depends on what. The preprint is not edited, no parent action is chosen,
no gate is reopened. File lines are those of `preprint.tex` on this date. [INFERRED] marks a reading
judgement of this single reader; [MEMORY] marks a statement recalled and not checked against a source.

Builds on `FIELD_CONTENT_AUDIT_2026-11-28.md` and `THEORY_SPACE_AUDIT_2026-11-28.md` (premises H0 to
H3 and their target-motivation flags). Most single facts below are already recorded in project gates
and rounds. What is added here is their placement against the headline statements.

Scripts and logs: `experiments/20261128-c262-blind-architecture-reconstruction/`.

## 0. Result in brief

1. **No positive independent prediction was found** among the 21 statements in the graph. Under the
   definitions fixed before the run there is none at all: every statement has a target among its
   ancestors, mostly through the selection of S^3 x S^6 or of the structure and twist on S^6. That
   result depends on the declared edges (section 1). If those selections are treated as plain
   postulates, and "could have come out otherwise" is read as "can be compared with an observation not
   used as input" (a reading fixed only after review), one statement passes all four conditions: the
   round product has no massless fermion. It counts against the architecture.
2. **Explicit circularity** (the premise already contains the produced value) appears in the
   hypercharges of the content table and what rests on them, the finite algebra, the three-channel
   count, the uniqueness of S^6 and the chirality. B-L itself is reached through a selection.
3. **The reconstruction does not close on itself.** The object counted as one generation (the
   index-one zero mode, an SU(4) singlet by rounds 92 and 107) is not the object whose charges are
   tabulated (a 32-state fibre table with colour triplets). For the round Levi-Civita S^3 the full
   nine-dimensional operator has no zero mode (preprint 1468-1494); a torsion family on S^3 gives zero
   modes at isolated values, which the preprint calls physically unmotivated (1507-1544).
4. From a product M4 x K and a Dirac equation alone, none of the following is fixed: dimension,
   topology or metric of K, four-dimensional gauge fields, couplings, number of fermions, chirality.
   The known theorems exclude cases; they do not select one.

## 1. Dependency graph

`scripts/preprint_graph.py` holds 51 nodes and 21 statements. Edges are "uses" or "chosen". The class
of a statement follows mechanically from the data; the data are reading judgements.

| class | meaning | statements |
|---|---|---|
| EXPLICIT | an asserted target value is contained in a node used by the derivation | content, anomaly, algebra, Higgs, three, uniqueness, chirality |
| TARGET-SELECTED | the asserted value is reached only through a selection made to obtain it | gauge algebra, B-L |
| NO-PATH-TO-ASSERTED-TARGET | the asserted quantity is not among the ancestors; not a clean bill | coupling ratio, Weinberg estimate |
| NO-ASSERTED-TARGET | no target value asserted; premises were selected using targets | index, kernel, Yukawa degeneracy, no zero mode, singlet, trajectory, lambda, kappa, radius, moduli mass |

The graph class and the result bin (section 6) are different things.

Data were edited after the first run (`logs/run_preprint_graph_first.txt` keeps that state):

- Equal unit radii are no longer marked as chosen to match the coupling: no record of that was found.
  Together with it the trajectory statement lost its asserted target. Both changes lower the target
  status of the coupling statements.
- Parents were added to the potential ansatz and the fitted radius (they are built on the chosen space,
  lines 998-1002 and 1027). **In the first run kappa and the radius had no target ancestor**; these two
  edges are why the present run reports none.
- A parent of the no-zero-mode statement (the twist) was removed after review: the preprint says the
  kernel is empty regardless of the twist (1450-1452).
- Added: the observed-ratio constant, the moduli mass statement, the equal-coupling condition behind
  the trajectory, the missing fluctuation premise of the gauge statement, further incompatible premise
  values, and the sensitivity pass.
- After review the B-L premise was split (state before the split:
  `logs/run_preprint_graph_before_bl.txt`): the embedding is a selection, so B-L moved from explicit to
  target-selected; the hypercharge coefficient is a separate premise that contains the observed values.

## 2. The five requested nodes

### 2.1 Finite algebra A_F

- Lines 346-352: the Standard Model algebra is stated to be "reconstructed to match" the known
  structure. Any statement whose support is that match is circular.
- Line 346 says the finite part satisfies the standard axioms. The table at line 1192 lists the
  first-order condition as an assumption of that framework and says it fails here for SU(2)_L/R. The
  two lines conflict.
- The G26 decision (line 12) calls the algebra "bypassed"; the preprint calls it an input.
- Independent basis available in the literature: Chamseddine and Connes, arXiv:0706.3688 (abstract
  read) classify finite geometries of KO-dimension six; an additional hypothesis (quaternion
  linearity) singles out the geometry reproducing the Standard Model, and the number of generations
  remains an input. None of those premises is adopted here.

### 2.2 Uniqueness of S^6

- Lines 643-645 require chi(M6) = 2 in order to obtain index one per channel and three generations.
  The target is a premise. Lines 647-650 then state that the mechanism selects three.
- Lines 639-641: the other filter requires the isometry group to contain G2, because of the triality
  mechanism introduced for the three channels.
- Line 631 calls G2 the isometry group of S^6. G2 is the automorphism group of the nearly-Kahler
  structure; the isometry group of the round metric is SO(7), as line 279 uses [MEMORY]. SO(7)
  contains G2, so the filter is unaffected: a naming error, not a conflict of premises.
- Lines 199-202 say that vanishing second and fourth cohomology singles out S^6 among the four
  homogeneous spaces. It does not: S^3 x S^3 also has both groups zero (Kunneth). It is excluded only
  by chi = 0, that is, by the count.
- The class "homogeneous nearly Kahler" is an input. Inhomogeneous nearly-Kahler structures exist on
  S^6 (Foscolo and Haskins, arXiv:1501.07838, abstract read), so the restriction removes cases.

### 2.3 Three channels

- Lines 519-533: the three bundles restrict to the same G2 module and the same argument applies to
  each. The Yukawa proof (lines 967-978) uses that the bundles are equivariantly isomorphic.
- Lines 535-541 assign the three zero modes to the three Z3 eigenvalues; orthogonality follows from
  that assignment.
- Lines 549-557 leave independence open: no G2-equivariant invariant distinguishes the channels, and
  the count rests on a Spin(8) fibre input. G102 records that this input is not derived.
- The number three therefore enters with the channel premise. [INFERRED]

### 2.4 B-L

- G6 reads B-L from the su(3) singlet or triplet pattern of the so(6) weights (it equals
  -(2/3)(w1+w2+w3)); the particle names are outputs. The target enters through the choice of
  su(3) + u(1) inside su(4), a selection; the overall scale of B-L alone is a convention. [INFERRED]
- The coefficient in Y = T3R + (B-L)/2 (299-302) is not a convention once both generators are
  normalised: the four anomaly conditions of lines 314-324 vanish for every tested coefficient, and
  only 1/2 gives the observed hypercharges (C6). The hypercharges of the table are therefore put in,
  and the anomaly check does not test that coefficient.
- Lines 282-285 say B-L is not an isometry generator because no SU(4) subgroup exists in
  SO(4) x SO(7). Round102 records that the group statement is correct (SU(4) = Spin(6) is not a
  subgroup of SO(7)) and that the algebra statement is a different question: so(6), isomorphic to
  su(4), lies in so(7). A generator belongs to the algebra, so the group statement does not decide
  whether B-L can be an isometry generator. [INFERRED]
- `scripts/check_bl_in_so7.py` (5/5): the centraliser in so(7) of the su(3) isotropy of a point of
  S^6 is one-dimensional; it is a Killing field of the round metric that fixes the point, does not
  preserve the G2 three-form, acts on the tangent space as a complex structure, and has spinor weights
  +-1 on singlets and +-1/3 on triplets.
- The preprint places colour in the G2/SU(3) structure of S^6 (195-196, 276-277), which is that
  isotropy algebra [INFERRED]. Any generator of so(7) commuting with it is proportional to the one
  found. Whether Round107 used the same su(3) is one check that was not run.
- Limits: the pattern was looked for knowing the target; isotropy weights at a fixed point are not
  charges of zero modes. The counted zero mode is annihilated by all of so(6) (Round107), so it carries
  no such charge. This answers only the existence part of the question Round102 left open, and notes
  that G97 used two of three Cartan directions of so(7). It derives no physical B-L.
- Read as gauge fields, the isometries give all of so(7). Of its 13 generators outside su(3), one is
  this u(1) and 12 carry colour (six complete su(3) + u(1) to su(4), six lie outside so(6)).
  Selecting su(3) + u(1) needs a breaking condition.
- G97 data: its script enters hypercharges in the T3R column for u_R, d_R, e_R. With T3R = +-1/2 the
  relation Y = T3R + (B-L)/2 holds for all seven fields (`check_coupling_and_charges.py`, C3, C4), so
  the stored result "Pati-Salam Y fails" rests on an input error.
- Round61 leaves an anomaly-free U(1) family of dimension at least three: B-L is not selected.

### 2.5 Coupling ratio (G28, G29, G51)

- 15 r3^3 / (16 pi r6^6) changes as s^-3 under a common rescaling (C1). "Equal unit radii" fixes a
  unit, and "no free parameters" holds only in that unit.
- It is proportional to the spinor count on S^3: two in G28, four in the content table. With four the
  value doubles (C2). G28 also records a factor-two trace ambiguity and that the formula is not
  four-dimensional.
- Lines 376-379 give each coupling the inverse volume of its own factor; line 385 and G28 give the
  opposite assignment (volume of the other factor). With lines 376-379, unit radii and equal
  proportionality constants, Vol(S^3) < Vol(S^6) would give g2 > g3, against lines 415-416.
- The sign of g2 - g3 changes at r3^3 / r6^6 = 16 pi / 15, so the hierarchy depends on the radii.
- The headline value uses r3 = r6 = 1 (380-387); the trajectory called physical imposes g2 = g3
  (1102-1105), and unit radii are not on it. The observed ratio, r3 = 0.986 r6^2 (computed in G29 from
  the M_Z value, used at 1064-1067), and r3 = r6^2 (1072-1074) are further relations in use.
- The symbol C has three meanings: the coupling ratio (1002), r3^3/r6^6 (1028), and r3/r6^2
  (1064-1067, where C = 1 at equal radii and C_SM = 0.986).
- G51 imposes the observed ratio as a constraint; its own result is negative (no minimum). In G54-A
  the flux energy equals the coupling ratio as a function (finding F2), so its constancy along that
  constraint (F3) is automatic.
- Two values of the Weinberg angle are implied: 3/8 by the SU(5) normalisation (328-334) and 0.455 by
  the mixing formula (420-428); they agree only at g2 = g3 (C5).
- Textbook Kaluza-Klein reduction ties an isometry coupling to the total internal volume and the size
  of its own factor [MEMORY]. This was not checked and is left unresolved.

## 3. Circularity list

| item | kind | where |
|---|---|---|
| coefficient in Y = T3R + (B-L)/2; hypercharge table and what rests on it | explicit | 299-324 |
| su(3) + u(1) chosen inside su(4) to obtain B-L | hidden (selection) | G6 |
| finite algebra and Higgs representation | explicit | 346-370 |
| chi = 2 required from the generation number | explicit | 643-645 |
| three channels postulated, then counted | explicit | 519-557 |
| orientation of S^6 matched to the observed chirality (declared as a convention, 903, 923-925) | explicit | 918-925 |
| observed coupling inserted as a radius constraint | explicit | 1064-1067; G51, G54 |
| S^3 x S^6 and the round metric chosen for the gauge algebra | hidden (selection) | 183-198, 273-281 |
| G2/SU(3) structure chosen using quantum numbers | hidden (selection) | 199-204 |
| twist by S^- selected because its index is computable and nonzero | hidden (selection, stated by the preprint) | 1445-1466 |
| gauge fields from isometries need mixed metric components and an action | hidden premise | 262-267 against 188-189; 1452-1456 |
| two different origins of the gauge fields | incompatible premises | 262-279; 375-379 and G28 |

## 4. Blind reconstruction (stage 2)

A separate agent received only "product M4 x K with the product metric" and "a Dirac equation of that
metric". It had no files and made no tool calls. It is the same model family, so it is blind to the
project, not to known physics. One run.

Layers: L0 as above. L1 adds S^3 x S^6 with round factors (selected). L2 adds the nearly-Kahler
structure and the S^- twist (repair).

| property | L0 | L1 | L2 |
|---|---|---|---|
| dimension, topology, metric of K | not fixed | input | input |
| isometry algebra | compact, otherwise free | so(4) + so(7) | structure group SU(3); metric isometries unchanged |
| four-dimensional gauge fields | none from a product metric | none without fluctuations and an action | same |
| couplings | none without an action | none | none |
| massless fermions on K | constrained by index theory and curvature | none (positive scalar curvature; G8, KT-8) | index one on the S^6 factor; none on the full operator for the round S^3 (1468-1494) |
| chirality in four dimensions | needs Weyl fields, dim K = 0 mod 4 for the untwisted index | none: dim K = 9 | none on the full operator |
| representation of zero modes | no chirality in representations of a connected isometry group (untwisted) | empty | factor zero mode is an SU(4) singlet |
| number | finite, not fixed | zero | zero on K; "three" enters through the channel premise |

L0 theorems used (textbook, quoted from memory) [MEMORY]: Lichnerowicz; Atiyah-Singer;
Atiyah-Hirzebruch (a continuous isometry on a spin manifold forces the untwisted index to vanish as a
representation); Myers-Steenrod. The agent also offered further examples (Lawson-Yau, a Berger sphere
spectrum, a K3 involution); they are not used.

Comparison with the layered reconstruction (kill criterion K3). One contradiction: the layered draft
credited L1 with a gauge algebra; the blind pass states that a product metric gives global symmetries
only. Resolved in favour of the blind pass: at L1 only the isometry algebra follows, and the gauge
fields move to the unreconstructed list.

The twisted case is not covered by the untwisted theorem. Reading used here [INFERRED]: in six
dimensions S^+ (x) S^- lies in the even forms and S^- (x) S^- in the odd forms, so the kernel is one
combination of the constant and the volume form and the cokernel vanishes. This matches the rank
computation at 836-842 and the singlet of rounds 92 and 107, and makes the mode invariant under all of
Spin(7). It assumes the Levi-Civita connection on the twisting factor (761, 839).

## 5. Minimal additional conditions (stage 3)

| property not reconstructed | condition needed | independent basis | alternatives it excludes | testable without the target? |
|---|---|---|---|---|
| internal space | a rule selecting K (field equations, stability) | none recorded; C260, C261 rejected or weakened | other compact spin spaces | only if the rule is stated without the target |
| four-dimensional gauge fields | fluctuation ansatz and an action (gaps G1, G3) | standard Kaluza-Klein once an action is chosen | theories without those fields | yes: fluctuation spectrum; C259 gives a conditional bound in a control model |
| gauge group smaller than so(4) + so(7) | a vacuum with a form field or deformed metric | partial: rounds 108, 109 close two embeddings only | other subgroups | yes, for a vacuum of a stated action |
| any massless fermion on K | torsion, flux or non-product structure that evades positive curvature | none that selects it; the S^3 torsion family (1507-1544) gives modes at isolated values | round product | yes: compute the kernel |
| four-dimensional chirality | a mechanism outside the smooth odd-dimensional product (boundary, singularity, defect) or a change of total dimension [MEMORY] | index theory | smooth 13D product | yes: index computation |
| twist by S^- | a parent field carrying that index (gap G2) | none | other twists | yes, once the action fixes it |
| number three | a mechanism with an index of magnitude three, or three operators separated by an invariant | none: preprint theorem says no G2 invariant separates the channels; Spin(8) input not derived | other counts | not at present: no condition is stated apart from the count [INFERRED] |
| colour representation of zero modes | zero modes outside the harmonic-form sector, or a gauge background | none | the S (x) S^- construction as it stands | yes: representation of the kernel |
| B-L | a principle selecting one U(1) from the allowed family | none; the so(7) centraliser is a candidate only after a colour su(3) is chosen | other U(1) | in principle, from vacuum symmetry |
| finite algebra | premises of a classification | Chamseddine-Connes (not adopted) | other finite geometries | partly; generation number stays an input there |
| coupling ratio | action, trace normalisation, spinor content, radii fixed by dynamics | none | other normalisations | yes, once all four are fixed |
| radii and potential | potential derived from the action | none (ansatz; fitted radius, C219) | other potentials | yes |

## 6. Results by bin

An independent prediction must satisfy all four: (1) no target ancestor; (2) not a convention or
normalisation; (3) could have come out otherwise; (4) dimensionless. Condition 3 was not made precise
before the run. The reading below, "can be compared with an observation not used as input", was fixed
after review. Table: the 13 statements without a target ancestor once "chosen" edges are dropped
(judgements [INFERRED]).

| statement | fails condition | reason |
|---|---|---|
| isometry algebra | 3 | without four-dimensional gauge fields there is nothing to compare |
| B-L | 3 | no four-dimensional field carries these charges and no gauge field is derived; the ratio -3 follows from the selected embedding |
| index on S^6, factor kernel, singlet | 3 | no four-dimensional field: the full kernel is empty for the round S^3 |
| no zero mode on the round product | none | passes all four under this reading; a known curvature consequence (G8, KT-8); conflicts with the existence of light fermions |
| three channels, Yukawa degeneracy | 1 | the premise contains the number three (the pass drops only the selection edge) |
| coupling ratio, trajectory, lambda scaling | 2 | unit choice, trace and spinor count, or an imposed radius relation |
| kappa | 3 | property of a potential ansatz, no observable attached |
| radius | 3, 4 | fitted, in string units |

- **Independent predictions.** Under the definitions as fixed before the run: none (K1 does not
  fire). Under the sensitivity pass with the later reading of condition 3: one, negative, the absence
  of massless fermions on the round product (G8, KT-8; the preprint marks it as blocking). No positive
  one. This covers the listed statements, not every file.
- **Conditional mathematical consequences:** isometry algebra and spinor rank 16 of the chosen space;
  no zero mode of the round product; index one of the twisted S^6 operator; singlet kernel; Yukawa
  degeneracy given the channels; kappa given the ansatz; the coupling formula given trace and content;
  anomaly cancellation of the tabulated charges; the isotropy u(1) weights given the choice of su(3).
- **Postulated:** the space, metric, structure and twist; gauge fields as connection components; the
  finite algebra; three channels and the Spin(8) input; orientation; potential ansatz; B-L embedding
  and hypercharge coefficient; radius relations. No parent action for the fluctuations or the twist is stated
  (1452-1456); the spectral action (375) is used for the coupling ratio, on internal fields only (G28
  caveat 2).
- **Potentially circular:** content table, anomaly statement, finite algebra, Higgs representation,
  B-L (by selection), three-channel count, uniqueness of S^6, chirality, the observed-ratio constraint. For chirality
  the substantive part, a net asymmetry in four dimensions, also fails on other grounds: nine internal
  dimensions and an empty kernel.
- **Unresolved:** whether Round107's su(3) is the isotropy su(3); the physical identity of that u(1);
  which volume formula applies to isometry gauge fields; any principle selecting one U(1); a parent
  action producing the twist.

## 7. Passages affected, corrections proposed and not applied

Preprint: 183-204, 273-287, 292-299, 314-334, 346-352, 375-389, 415-428, 519-557, 621-650, 883-884,
919-925, 956-984, 1000-1107, 1184-1202 (the table row at line 1191 also gives Q without T3R, unlike
lines 299-302), 1633-1648.

Proposed notes for later, to be decided by the owner: the cohomology sentence at 199-202; the symbol C;
the isometry group at 631; G29 "zero free parameters" is a unit convention with an unreconciled spinor
count; G97 hypercharge column; G26 against the preprint on the status of the finite algebra. No gate,
round, ledger entry C7 or preprint line was changed.

## 8. Limits and review

One reader; reading of the preprint was by section, not complete. Graph classes depend on the chosen
edges. One blind run of the same model family. Two small exact or numerical scripts; no large
computation. A context-blind skeptic of the same model family returned WEAKENED on the first version:
the headline was partly fixed by the definitions and a data edit, and the sentences on cohomology and
on the coloured generators were wrong. The findings are applied above, followed by the split of the B-L
premise; the final text was not reviewed again. Circularity of a derivation does not make its conclusion false, and nothing here says whether
any architecture is physically realised.

# S³×S⁶ Spinor Toy — Representation Content of One SM Generation

**Status (2026-12-15):** index 1 of the twisted Dirac operator on S⁶, per channel (G73, G74A, G74B) · N_gen=3 is **not established** · elliptic differential internal operators on the closed S³×S⁶ give no net 4D chirality (C252, C253)

**Former status line (2026-07-05, superseded, kept for the record):** CSDR 5/5 · N_gen=3 (G73+G74A+G74B; G67-C3 dependency: 2/3 closed via G68, 1/3 = fiber-Spin(8) postulate — G102 proved it is NOT internally derivable, see below) · G76/G77/G82 local audit · 2748 tests collected. Former title: "Geometric Origin of One SM Generation".

**Zenodo (parent repo):** [10.5281/zenodo.20252650](https://doi.org/10.5281/zenodo.20252650) (concept DOI)  
**Author:** Sergey Boyko · Independent researcher  
**Inspired by:** Tom Lawrence, *Product Manifolds as Realisations of General Linear Symmetries* (arXiv:2203.09473)

---

## ⚠️ Status correction (2026-12-15) — chirality and N_gen; read this first

| statement in this file | status now | reason |
|---|---|---|
| ind(D_{S⁶}⊗S⁻) = 1 per channel (G73); kernel of dimension 1 (rounds 52–56 and 59, internally certified, external review outstanding) | unchanged | a statement about the S⁶ operator alone |
| the full operator on S³×S⁶ has no zero mode for the round Levi-Civita S³ (KT-8) | unchanged | 2026-07-17 |
| torsion on S³ is a "candidate escape route" | **withdrawn as a route to chirality** | C253: on a smooth closed manifold of odd dimension an elliptic differential operator has index 0 for any bundle, connection, torsion or warping. Torsion can create a kernel, but with equal numbers of left- and right-handed modes |
| "left-handed chirality", "SM left-handed excess from sign(ind)" (G74B) | **withdrawn as a 4D statement** | the sign refers to six-dimensional chirality. C252: for one 13D Dirac field with a factorised reduction each internal zero mode gives one left- and one right-handed 4D field in the same representation |
| "N_gen = 3", "PROMOTE" | **not established** | under the premises of C252 the zero modes are vectorlike, so the S⁶ index does not count chiral generations; in addition the third channel is a postulate (G102) |
| "Chirality = SU(2)_L vs SU(2)_R" (G23) | labels in the representation content, **not a 4D chirality** | equal total numbers would be compatible with the Standard Model; what excludes it is that left and right zero modes carry the same representations (C252, premise P4; for general connected symmetry groups inferred in C253) |
| "complete fermion sector of one generation" | representation content only | no massless 4D fermion is shown |

Limits: C253 does not cover a boundary, singular defects, walls in the 4D directions, orbifolds,
non-elliptic operators or other dimensions, and a mod-2 invariant under a reality
condition is not examined; C252 holds under its premises P1–P5.
Constructions that use these openings are separate architectures. Their results are
not evidence for the closed S³×S⁶. Sources: `docs/CYCLE_C252_C256_CLOSURE.md`,
`experiments/20261125-c252-13d-chirality-balance-odd-internal/decision.md`,
`experiments/20261125-c253-chirality-escape-architectures/decision.md`.

The older sections and the dated corrections below are kept as written, as a record.
Where they disagree with this table, the table holds.

---

## ⚠️ Status correction (2026-07-17)

The former status line above (dated 2026-07-05) predates a blocking finding and is
now overstated as a statement about physical N_gen=3. What actually holds,
verified since:

- **Unchanged and correct:** G73+G74A+G74B establish ind(D_{S⁶}⊗S⁻)=1 per
  channel with an internally-certified 1-dimensional local kernel on the S⁶
  factor — a real, tool-verified mathematical result.
- **New, blocking (KT-8, tool-and-literature-verified independently three
  times):** for the round, untwisted Levi-Civita S³ construction actually
  used throughout this project (product metric, product connection, twist
  pulled back from S⁶ only), the *full* nine-dimensional internal Dirac
  operator on S³×S⁶ has **no zero mode** —
  $D_{\mathrm{full}}^2=D_{S^3}^2\otimes1+1\otimes D_{S^6,S^-}^2\geq
  (3/2\rho_3)^2>0$, regardless of the S⁶ factor's own index. **N_gen=3 is
  therefore not yet an established physical result** — only a mathematical
  index on one factor, not a demonstrated massless 4D fermion.
- **Candidate (mathematical, not physical) escape route found the same
  day:** a torsion-deformed S³ connection removes this obstruction at
  computable parameter values, but no physical principle is known for
  selecting them over the standard connection used elsewhere. Not a
  resolution. [2026-12-15: gives no net chirality, see the table above.]
- **Dimension correction:** total spacetime dimension of the ansatz actually
  used is **13** (4+3+6), not 10 as earlier phrasing implied.

Full derivations: `reports/PROJECT_360_ROUND3_SYNTHESIS.md` (KT-8 through
KT-11), `preprint.tex` §Open Problems, `reports/SESSION_REPORT_2026-07-17.md`.
This status correction is authoritative over the line above and over any
"N_gen=3" statement elsewhere in this file that does not carry this same
caveat — those statements about G73/G74A/G74B's own results remain correct
as statements about the S⁶ factor alone.

---

## ⚠️ Status correction (2026-08-12) — test count stale, most recent work not reflected above

The "2748 tests collected · 2026-07-05" figure in the top status line is
stale: actual current count is **2516 tests** (`pytest --collect-only`,
[VERIFIED]). N_gen=3's own status is UNCHANGED (still CONDITIONAL per the
2026-07-17 correction above) — this note is about test-count accuracy and
pointing to the most recent work, not a physics revision.

Most recent substantive work (not reflected in the sections above, which
predate it): rounds **C90 through C102** built and verified the first
genuinely level-bridging operator this project has produced — a
multiplication-type coupling operator connecting adjacent Peter-Weyl levels
(the entire prior translation-generator family, C79-C89, was proven
structurally incapable of this in C90). A minimal 2-level `D_PW` built from
it shows a real, substantial spectral shift, replicated at two independent
level pairs (C101, C102). This is exploratory structural work on the
theory's mathematical apparatus — it does **not** change N_gen=3's
CONDITIONAL status, and rests on an explicitly-flagged, unverified modeling
choice (how the Clifford index `r` enters the operator). Full detail:
`reports/SESSION_REPORT_2026-08-12_C91-C102_MULTIPLICATION_OPERATOR.md`,
`experiments/20260811-ngen3-decisive-program/predictions_before_data.md`.

---

## ⚠️ Where to Start (for reviewers)

**The root `.py` files** (`alpha_dependence_comparison.py`, `reference_spinor_harmonics.py`,
`geometry_s3_hopf.py`, etc.) are **early geometric infrastructure** from the P5–P14 exploration
phase. The result described there (√sin(2α) = measure factor, not an eigenspinor) is a correct
transitional falsification — NOT the main result of this project.

**The main mathematical content is in `experiments/`:**

```
experiments/
├── 20260621-g67-octonion-triality/     ← SO(8) Z₃ triality → three triality channels (independence open; third channel a postulate, G102)
├── 20260621-g68-octonion-channels/     ← L/R inequivalence in Cl(0,7)
├── 20260621-g69-csdr-coset/            ← CSDR: 3+3̄+1+1 independent route
├── 20260621-g73-three-channel-dirac/   ← index 1 per channel on S⁶ (Atiyah-Singer)  ← START HERE
├── 20260621-g74a-lichnerowicz-gap/     ← historical Lichnerowicz route (reason withdrawn 2026-12-15); dim ker = 1 also follows classically (Hodge theory + index, 2026-12-19); rounds 52–56 + 59, S⁶ operator
├── 20260621-g74b-chirality-from-index/ ← sign(ind): six-dimensional chirality, not 4D
├── 20261125-c252-13d-chirality-balance-odd-internal/    ← equal numbers of L and R modes in 4D
└── 20261125-c253-chirality-escape-architectures/        ← index 0 for elliptic differential operators; a non-elliptic S³ operator (alternative model) has nonzero index
```

Each directory: `*.py` (implementation, exact `fractions.Fraction`) + `decision.md` (FL Full-Ladder verdict).

Full narrative: [`RESEARCH_STATUS_REPORT.md`](RESEARCH_STATUS_REPORT.md) | Preprint: [`preprint.tex`](preprint.tex) (`preprint_abstract.md` is a superseded historical draft) | Theorem pack: [`THEOREM_PACK.md`](THEOREM_PACK.md)

---

## Main Result

The spinor representation on **S³ × S⁶** has the representation content of **one generation** of
Standard Model fermions. The finite algebra A_F of Noncommutative Geometry is reconstructed to match this content (an input), not derived (corrected 2026-12-15 after a second blind review; the earlier wording was "without postulating the finite algebra A_F").
This concerns quantum numbers. It does not show massless 4D fermions, their chirality or their number
(corrected 2026-12-15; the earlier text said that the geometry "reproduces the complete fermion sector").
The colour factor SU(3)_c is an identification, not a derivation: the Levi-Civita spin
connection of the round S⁶ takes values in SO(6), and no computation here reduces the gauge
fields to SU(3) (added 2026-12-16).

| Claimed (internal gates; none is a derivation of the SM) | How |
|---------|-----|
| 32-component spinor = 1 SM generation (representation content) | G6: SO(4)×SU(4)→SU(2)_L×SU(2)_R×SU(3)_c decomposition |
| Electric charge Q = T3L + Y, Y = T3R + (B−L)/2 (assembled from S³ isometry labels and the B−L read from the charges; was "T3L from S³ isometry, Y from S⁶ holonomy", corrected 2026-12-15) | G17 |
| Exactly 4 Yukawa parameters {Y_ν,Y_e,Y_u,Y_d} | G25: 256→16→4 geometric cascade |
| KO-dimension 6 of the finite spectral triple | G18: anticommutation relations of (γ_F, J_F, D_F) |
| SU(2)_L and SU(2)_R labels in the representation content (was "Chirality = SU(2)_L vs SU(2)_R gauge sectors") | G23. Not a 4D chirality: under the premises of C252 the zero modes are vectorlike |
| B−L read from the fermion charge content (was "B−L from K₃ on S⁶"; K₃ = T₃R lives on S³, preprint §sec-content) | G16. Geometric origin of U(1)_{B−L} is open. G97 found no B−L generator among the isometries reached through G₂; so(7) as a whole has a u(1) commuting with su(3), and whether it acts as B−L on the zero modes is not established |
| Index 1 per channel on S⁶ (was listed as "N_gen = 3"; corrected 2026-12-15) | G73+G74A+G74B: Atiyah-Singer on the S⁶ factor. The factor 3 needs a postulated third channel (G102) and an architecture with net chirality |
| Six-dimensional chirality of the S⁶ zero mode (was "Left-handed chirality") | G74B: sign(ind)=+1 once the orientation of S⁶ is chosen. Not a 4D chirality (C252, C253) |

**Comparison with CCM 2006** (Connes-Chamseddine-Marcolli, arXiv:hep-th/0610241):

| CCM 2006 postulates | S³×S⁶ (this work; none of these rows is a derivation) |
|---------------------|---------------|
| Algebra A_F = ℂ⊕ℍ⊕M₃(ℂ) | Reconstructed to match the representation content from S³×S⁶ symmetry; not derived; full gauge group derivation NOT claimed |
| Exactly 4 Yukawa parameters | From product geometry + CPT (G25) |
| B−L via unimodularity | Read from fermion charges (G16); geometric origin open |

**Nearest prior work:** Dolan-Nash 2002 (arXiv:hep-th/0207078, "The Standard Model Fermion Spectrum From Complex Projective spaces"; abstract checked 2026-12-15) obtain the quarks and leptons of the Standard Model, with a right-handed neutrino, as chiral zero modes on complex projective spaces of complex dimensions two and three, using an index theorem analysis. Our approach is independent:
different manifold (S³×S⁶); both rely on an index theorem, ours on the S⁶ factor with NCG spectral-triple language, and only as a count on that factor (CCM comparison and Yukawa count are internal results).

---

> **Historical gate tables (temporary general note, 2026-12-16).** The tables below record each
> claim and verdict as given when the gate was closed. Labels dated before 2026-12-15 such as
> "derived", "geometric", "from S⁶ holonomy", "left-handed" or "N_gen = 3" are superseded by the
> current statements (the Main Result section of `README.md` and `preprint.tex`). PASS or PROMOTE
> means that the gate's own script met its own criterion, not that the physical claim holds.
> Planned later: separate current claims, one registry and a historical archive; the history of
> revisions is kept.

## CSDR 5-Angle Plan — Complete (5/5)

| Angle | Gate | Result |
|-------|------|--------|
| 1 — Blind Spectrum | G24 | SO(4)×G₂ rep theory gives the SM representation content without coordinates (representation content only) |
| 2 — Extended Schur | G21 | S⁶ necessary for distinguishing all 8 fermion types |
| 3 — Literature | G26 | 3 CCM postulates compared with internal reconstructions (not derivations); Dolan-Nash 2002 identified |
| 4 — Chirality | G23 | Witten=0; SU(2)_L vs SU(2)_R labels (read as SM chirality until 2026-12-15) |
| 5 — Count | G25 | 4 Yukawa parameters from the SU(3)-orbit count; 256→16→4 cascade (internal count, not a prediction of values) |

---

## Gate Chain (G6–G26)

Verdicts are quoted as given at the time. For G23, G73, G74A and G74B read "N_gen" and "left-handed"
as statements about the S⁶ operator (correction 2026-12-15 at the top).

| Gate | Claim | Verdict |
|------|-------|---------|
| G6 | 32-component spinor = 1 SM generation | PASS (32/32) |
| G7 | KK mass spectrum M²_{mn} = (m+3/2)²/ρ₃² + (n+3)²/ρ₆² | PASS |
| G8 | Chirality obstruction on round S³×S⁶ (Witten problem) | PASS |
| G9 | Coset chirality: S⁶≅G₂/SU(3) | PASS |
| G10 | S⁶ spin connection → SO(6) gauge field (Tom's s₂=6) | PASS (6/6) |
| G10b | Explicit SU(3) embedding in SO(6) via the traceless J-preserving subalgebra (algebraic embedding, not colour SU(3) by itself) | PASS (5/5) |
| G11 | 32×32 block generators for SU(2)_L, SU(2)_R, SU(3) | PASS |
| G12 | All 5 SM gauge anomaly conditions cancel | PASS |
| G13 | Twisted Dirac index on S⁶: ind=1≠0 | PASS |
| G14 | Quark color triplet from S⁶ spinor; 3 colors combinatorial | PASS |
| G15 | Hypercharge Y = T3R + (B−L)/2 assigned to the 8 S⁶ states [label "from S⁶ geometry" withdrawn 2026-12-15] | PASS |
| G16 | Y = K₃ + (B−L)/2 consistent assignment [was "fully geometric"; geometric origin of B−L is open, G97] | PASS |
| G17 | Q = T3L + Y; 32 states; ΣQ=0 | PASS |
| G18 | NCG spectral triple (γ_F, J_F, D_F), KO-dim=6, 4 Yukawa | PASS |
| G19 | (2,2)₀ Higgs bidoublet from Yukawa quantum numbers | PASS |
| G20 | Yukawa intertwiner dim=4; 8→4 CPT reduction | PASS |
| G21 | dim=8 with B-L; S⁶ necessary for full distinguishability | PASS (5/5) |
| G22 | NCG first-order condition selects SU(3)×U(1)_{B-L} | PASS |
| G23 | Witten=0; SU(2)_L/R labels (read as SM chirality until 2026-12-15) | PASS |
| G24 | SO(4)×G₂ blind spectrum prediction | PASS (6/6) |
| G25 | 4 Yukawa parameters from 256→16→4 cascade | PASS (6/6) |
| G26 | CCM 2006 correspondence; 5/5 CSDR angles | PASS |
| G28 | Spectral action inner fluctuation → SM gauge kinetic terms (coupling formula NOT ESTABLISHED, 2026-12-25) | PASS |
| G29 | Not established (inherits G28). Coupling ratio g₂²/g₃² = 15/(16π) at equal radii (value higher than the SM one at M_Z by 4.2% with this gate's inputs α_s=0.1180, α_em⁻¹=127.951, and by 4.1% with the preprint inputs α_s=0.1179, α_em⁻¹=127.955; sin²θ_W=0.23122. The earlier "4.3%" was a hand-typed string in the gate script, "4.0%" came from rounding the SM value to 0.287) | PASS |
| G67 | SO(8) triality Z₃: three channels 8_v, 8_s, 8_c with c₃=2 each | PASS (25/25) |
| G73 | ind(D_{S⁶}⊗S⁻) = Â(S⁶)·c₃/2 = 1 per channel; N_gen ≥ 3 | PROMOTE (29/29) |
| **G74A** | **Lichnerowicz gap 8/45≪1 + G₂-Schur: dim ker = 1 EXACTLY [this reason is withdrawn since 2026-12-15, see the G74A row of RESEARCH_STATUS_REPORT.md; dim ker(D⊗S⁻) = 1 (half-spinor twist, not the triality channels) follows classically, not new (2026-12-19); the N_gen = 3 step is not established]** | **PROMOTE (30/30)** |
| **G74B** | **sign(ind)=+1 → LEFT_HANDED_EXCESS; L=1, R=0 per channel** | **PROMOTE (31/31)** |

---

## Conditional Stabilization Predictions (G54–G82)

> **WITHDRAWN 2026-12-20 (W1).** A recheck of the 4D Einstein frame (experiment `20261220-w1-einstein-frame-recheck`) shows that the integrated potential scales as the inverse square of the internal volume, not its inverse, and that the potential used omits the internal curvature. With the frame factor alone the minimum moves from ρ₆ = 1.179 to 1.135; with the curvature term there is no minimum near it at the normalisation used. The values ρ₆_min = 1.179 as a zero-fit prediction, κ = √(7/6) and the moduli mass ratios built on them are therefore withdrawn. The classical equations with three- and six-form flux do admit AdS4 × S³ × S⁶ solutions; they have no separation between the AdS radius and the internal radii, and their stability beyond homogeneous modes is not checked.

**Audit update (2026-06-22):** G76 and G82 show that this chain is not
parameter-free and the G62 mass ratio was not canonically normalized.

The compactification chain — UV-selection → NP stabilization → conditional
dimensionless observables — gives the following values under the stated inputs:

| Input | Value | Source |
|-------|-------|--------|
| λ (NP exponent) | **1/3** (candidate) | dimensional hypothesis `3/9`; `FREE` until derived microscopically |
| A_np | 0.3787 | `CONDITIONAL` on λ, normalization, and the G60 Minkowski condition |
| ρ₆\* | 1.090 | `CONDITIONAL` on the UV calculation and external `C_SM=0.986` |

| Observable | Value | Notes |
|-----------|-------|-------|
| ρ₆_min | 1.179 | WITHDRAWN 2026-12-20 (W1): not a prediction |
| V_min | −2.53×10⁻⁶ | WITHDRAWN 2026-12-20 (W1): evaluated at that minimum |
| coordinate-curvature proxy | 2.02% | WITHDRAWN 2026-12-20 (W1); `sqrt(V''(rho)/m_KK²)`, not canonical |
| canonical metric-only proxy | **0.252%** | WITHDRAWN 2026-12-20 (W1); conditional on the tested Einstein-frame metric and `M4=Ms=1` |
| canonical reduced action along ρ₃=ρ₆² (G91, preprint) | 0.198% | WITHDRAWN 2026-12-20 (W1); conditional on the constrained path and on λ; a different computation from the 0.252% row |

**On C = 0.986:** The SM constraint ρ₃ = C·ρ₆² uses C derived from PDG 2022 gauge couplings
(g₂²/g₃² at M_Z → C = 0.9865, deviation from natural C=1 is 1.4%). This is an observational
input, not a fit to the observables below. The equal-radius case C=1 gives g₂²/g₃² about 4.1–4.2%
above the M_Z value (the inputs are listed in the G29 row); C=0.986, an input of G82 not re-derived here, closes this gap. All stabilization results (G57–G62) are independent of
adjusting C within [0.98, 1.00]. (G29, PROMOTE) All of this rests on the G28 formula, which is not established.

**Key structural finding** [WITHDRAWN 2026-12-20 (W1): the minimum and the separation; ρ₆\* itself was not tested]: UV-selection point (ρ₆\*=1.090, where Casimir divergence cancels)
and potential minimum (ρ₆\_min=1.179) are **distinct** — consistent with KKLT uplift structure.
The 8.2% separation is a conditional output of the implemented toy potential.

Casimir correction is sub-dominant for the tested coefficient range. A physical
modulus/KK mass ratio still requires the normalized reduced action, `M4/Ms`, and
the full two-field mass eigenproblem.

### G77 uplift schemes

- **Scheme A:** choose `p`, enforce `V=0` and `V'=0` at
  `rho6_star=1.090`, and solve for `A_np` and `D`.
- **Scheme B:** keep the previous `A_np=0.3787`, then solve for the shifted
  Minkowski minimum and `D`.

G77 is `PASS_ALGEBRAIC_TOY`: both schemes produce local minima in the tested
one-field potential. This is not a microscopic or string-theoretic derivation
of the uplift sector. The exponent `p` remains `FREE`.

The earlier `D` table used the convention `K=1`. The repository potential uses
`K_VOL=652.841994`, so repository-normalized values are
`D_repo=D_K1/K_VOL`.

**Stabilization gates (G54–G62):**

| Gate | Claim | Verdict |
|------|-------|---------|
| G54-A | V_flux = const on SM constraint ρ₃=Cρ₆² | PASS |
| G54-B/C | Casimir pole residue c_{1/2} at s=−1/2 | PASS |
| G54-D/E | ζ_FP Hadamard finite part; three radii ρ₆\_min<ρ₆\*<ρ₆\*\* | PASS |
| G54-F | 4D EH frame: Dine-Seiberg runaway without NP | WITHDRAWN 2026-12-20 (W1): wrong frame factor; no minimum on the path survives |
| G55 | Two-flux 2D: V\_flux\_min=q₃q₆=1 exact | WITHDRAWN 2026-12-20 (W1): with curvature a stationary point exists |
| G56+G57 | KKLT-like NP stabilization + UV-selection ρ₆\*=1.090 | NP minimum WITHDRAWN 2026-12-20 (W1); ρ₆\* not tested by W1 |
| G58–G59 | Curvature and FR charge-scaling: outside SM window | NULL |
| G60 | Minkowski uplift constraint → A\_np from geometry | PASS (pearl) |
| G61 | λ = 1/3 (dimensional) or π/9 (E7 gaugino) | WEAK PROMOTE |
| G62 | coordinate-space observables; 2.02% curvature proxy | WITHDRAWN 2026-12-20 (W1) |
| G76 | parameter provenance registry | PASS |
| G77 | algebraic uplift at fixed radius or fixed amplitude | PASS_ALGEBRAIC_TOY |
| G82 | canonical radion mass audit | CONDITIONAL |

### Reproduce the local audit

```bash
python tom_s3_spinor_toy/experiments/20260622-g76-parameter-registry/g76_parameter_registry.py
python -m pytest tom_s3_spinor_toy/tests/test_g76_parameter_registry.py -q

python tom_s3_spinor_toy/experiments/20260622-g77-uplift-solver/g77_uplift_solver.py
python -m pytest tom_s3_spinor_toy/tests/test_g77_uplift_solver.py -q

python tom_s3_spinor_toy/experiments/20260622-g82-canonical-mass/g82_canonical_mass.py
python -m pytest tom_s3_spinor_toy/tests/test_g82_canonical_mass.py -q

python -m pytest tom_s3_spinor_toy/tests/test_markdown_claim_audit.py -q
```

---

## Three-Generation Investigation → G73+G74A+G74B (historical section)

**Status 2026-12-15:** N_gen = 3 is not established. What stands is index 1 per channel on S⁶. On the
closed S³×S⁶ elliptic differential internal operators give no net 4D chirality (C252, C253), and the third channel is a postulate (G102).
The text below is the record of 2026-07-05.

**Result as stated on 2026-07-05, superseded:** N_gen = 3 from twisted Atiyah-Singer index on S⁶, PROMOTE-verified
computation. **Caveat:** the "×3 independent channels" step relies on gate G67-C3 — do the three
Z₃-triality labels (8_v, 8_s, 8_c) genuinely correspond to three physically independent Dirac
channels? G68 (28/28 tests) rigorously closes 2/3 of this: L and R octonion multiplications are
inequivalent Cl(0,7) representations (pseudoscalar Ω_L=+I ≠ Ω_R=-I, a real invariant). The third,
vector channel (8_v): G72 found no explicit twisting bundle; G101 ruled out the naive G₂-based
construction (category mismatch); **G102 (2026-07-05) settled it** — the explicit Cl(0,8) triality
triple was built (Baez-grounded), and the centralizer of the geometric g₂ in so(8) is ZERO: no
fiber symmetry large enough for Spin(8)-Schur can coexist with the S⁶ geometry. The third channel
is therefore an explicit MODEL POSTULATE (independent fiber Spin(8) — the sharp question for Tom's
framework), not a derivable fact. See `experiments/20260705-g102-spin8-fiber-obstruction/decision.md`.

**Mechanism:** ind(D_{S⁶}⊗S⁻) = Â(S⁶)·c₃(S⁻)/2 = 1 per channel × 3 Z₃-triality channels = **3**.
- c₃(S⁻) = χ(S⁶) = 2 (G33, Chern–Gauss–Bonnet)
- Â(S⁶) = 1 (G50, H⁴(S⁶;ℤ)=0)
- Three channels from G₂ = Fix(Z₃ ⊂ Aut(𝕆)) on SO(8) reps 8_v, 8_s, 8_c (G67)
- Count exact: |F_{S⁻}|/(R/4) = 8/45 ≪ 1 (G74A Lichnerowicz) + G₂-Schur → dim ker ≤ 1 [reason withdrawn 2026-12-15; see the G74A row of RESEARCH_STATUS_REPORT.md. 2026-12-19: dim ker(D⊗S⁻) = 1 (half-spinor twist) follows classically, D⊗S = d + d* and the index theorem; this does not cover the triality channels]

**Why earlier NULL scan (G27–G38) did not find this:** Those 10 mechanisms tried single-bundle
selections with c₃=6. The χ-lemma (Proposition T1) correctly rules those out. The resolution uses
THREE bundles of c₃=2 each — c₃=2 is an asset (ind=1), not a limitation.

**Earlier NULL results (still valid for their respective classes):**

| Gate | Mechanism | Verdict |
|------|-----------|---------|
| G27-ℤ₃ | Z₃ orbifold on S⁶ | NULL — χ(S⁶)=2, Smith theory rules out free ℤ₃ |
| G30-G₂ | G₂-instanton index | NULL — G₂ symmetry forces index=0 always |
| G31-S³ | S³ adjoint bundle, j=1 | NULL — Lichnerowicz + parity block j=1 |
| G33-A1 | Euler class c₃(T^{1,0}S⁶)=χ(S⁶) | NULL — equals 2, not 6; A1 circular |
| G34-D1 | Flux quantization H⁶(S⁶;ℤ)=ℤ | WEAK — necessary not sufficient |
| G34-B3 | WZW SU(2)_k from spin connection | NULL — η(S³)=0 → k=0 → 1 primary |
| G34-A2 | Cobordism Ω^{Spin}_6=0 | NULL — no mod-k invariants on S⁶ |
| G35-C1 | NCG M₃(ℂ) = generation counter | NULL — rank(T^{1,0}S⁶)≠ind; color SU(3), not gen |
| G36-K1 | K-theory K̃(S⁶)=ℤ, Adams ψ^k | NULL — homogeneous group, Adams k³ same ∀n |
| G37-S1 | String tadpole on S³×S⁶ | NULL — dim=9≠6; χ=0; min tadpole at c₃=2 |
| G38-S2 | Spectral action minimum on bundle space | NULL — S_spec monotone, min at c₃=2 (= G33) |

null_results/INDEX.md: 24 entries (G27–G51, G58–G60 + earlier branches).

---

## Earlier Threads (pre-G6)

| Thread | Result |
|--------|--------|
| AV-2 | Angular/bilinear operator analysis; E1 STRONG_PASS: sin(2α)/2 exact |
| BG-H1 | S³×S¹ KK bridge: λ²=(n+3/2)²+(m/R)²; robust to disorder |
| Lambda-B5 | λ is non-identifiable from S³ alone (Fisher rank theorem); R=√2 λ-free ratio |
| V-RATIO | Rank-1 and rank-2 λ-free ratio families (closed forms) |
| S6-BRANCH-G0 | SU(4)→SU(3)×U(1): all charges ∈ ℚ; Pati-Salam conditions satisfied |

---

## Open Questions

1. **Number of generations and 4D chirality** — open. The S⁶ index is 1 per channel (G73+G74A+G74B), but on the closed S³×S⁶ elliptic differential internal operators give no net 4D chirality (C252, C253), and the third channel is a fiber-Spin(8) postulate that is not derivable inside the construction (G102: c_{so(8)}(g₂)=0). Until 2026-12-15 this item listed N_gen=3 and left-handed chirality as obtained.
2. **Majorana mass** for right-handed neutrino — not yet explored
3. **Coupling λ** — free at S³ stage (G4 Fisher rank theorem); requires V-operator promotion

---

## Repository Structure

```
tom_s3_spinor_toy/
├── tests/                          # 2748 tests collected (pytest, 2026-06-22)
├── experiments/                    # FL-Standard experiment folders (G6-G38)
│   ├── 20260619-g26-ccm-comparison/  # claim.md + decision.md
│   └── ... (38 experiments total)
├── reports/                        # Analysis reports
├── null_results/                   # Falsified hypotheses
├── geometry_s3_hopf.py            # S³ metric and coframe
├── reference_spinor_harmonics.py  # Spinor harmonics reference
└── RESEARCH_STATUS_REPORT.md      # Full technical status
```

---

## Running the Tests

```bash
cd tom_s3_spinor_toy
python -m pytest tests/ -q
# Current collection: 2748 tests; full runtime depends on heavy numerical gates
```

---

## What This Is and Is NOT

**This is:**
- A falsification-first toy model study
- Representation-theory level (no quantum field theory)
- Representation content of one generation of SM fermions

**This is NOT:**
- A proof of S³×S⁶ as the physical compactification space
- A derivation of the SM Lagrangian or coupling constants
- A bypass of the Witten index no-go (our result uses it, not bypasses it)
- Endorsed by Tom Lawrence or affiliated with his research group

---

## Attribution

Developed independently by Sergey Boyko. Inspired by Tom Lawrence's covariant
compactification framework and the NCG approach of Connes-Chamseddine-Marcolli.
All errors and interpretations are entirely my own.

Nearest prior work must be cited in any publication:  
- Dolan, Nash (2002) arXiv:hep-th/0207078  
- Connes, Chamseddine, Marcolli (2006) arXiv:hep-th/0610241

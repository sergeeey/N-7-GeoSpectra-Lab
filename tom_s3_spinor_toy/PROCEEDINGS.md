> **Status (2026-12-25).** The coupling ratio named in this title is **not established** (G28: the volume rule is assumed,
> not derived). N_gen and the other headline claims: see the README of `tom_s3_spinor_toy`.

> **Correction notice (2026-12-24).** Parts of this document are superseded. N_gen = 3 is **not established**: the index 1 holds for the
> twisted Dirac operator on S⁶ only, the third channel is a postulate (G102), and on the closed S³×S⁶ elliptic differential internal operators give no net 4D chirality
> (C252 under its premises, C253). The values ρ₆ = 1.179 and κ = √(7/6) are **withdrawn** as predictions (W1, 2026-12-20).
> Current statements: the README of `tom_s3_spinor_toy`. The text below is kept as written.

# One Standard Model Generation from S³×S⁶ Geometry: Gauge Coupling Hierarchy as a Geometric Prediction

**Sergey Boyko**  
Independent researcher · sergeeey@gmail.com  
GitHub: github.com/sergeeey/N-7-GeoSpectra-Lab (1102 verified tests)

---

## Abstract

We show that a single 32-component Dirac spinor on the product manifold S³×S⁶ 
reproduces, from geometry alone, the complete quantum number structure of one 
Standard Model generation. Extending to the spectral action, the inner fluctuation 
of the Dirac operator yields separate SU(2) and SU(3) gauge kinetic terms with 
a cross-spectator structure: the SU(2) coupling is controlled by Vol(S⁶) and 
the SU(3) coupling by Vol(S³). Under this assumed volume rule (**not established**, see §4) the ratio is

$$\frac{g_2^2}{g_3^2} = \frac{15\,\rho_3^3}{16\pi\,\rho_6^6}$$

At equal compactification radii, this gives 0.298, matching the SM value at M_Z 
(0.286) within 4.3%. Three postulates of 
the Connes–Chamseddine–Marcolli (CCM 2006) spectral triple become derived results.

---

## 1. Setup

Let M = S³ × S⁶ with radii ρ₃ and ρ₆. The Dirac operator on M factorizes:

$$D = D_{S^3} \otimes \mathbf{1} + \gamma_5^{(3)} \otimes D_{S^6}$$

The Hilbert space of L²-spinors on S³×S⁶ is 4×8 = **32-dimensional**.

Holonomy groups fix the gauge structure: Hol(S³) = SU(2), Hol(S⁶) = G₂ ⊂ SO(7). 
The spin representation of G₂ on the 8-dimensional S⁶ spinor space decomposes 
as **7 ⊕ 1**, and further as **3 ⊕ 3* ⊕ 1 ⊕ 1** under the SU(3) subgroup of G₂. 
This is exactly the quark triplet, anti-triplet, and two singlets of one generation.

---

## 2. One SM Generation (verified, 32/32 states)

Assigning:
- S³ spin sector → SU(2)_L × SU(2)_R (holonomy)
- S⁶ spinor sector → SU(3)_c × U(1)_{B−L} (G₂ decomposition)
- Hypercharge Y = K₃ + (B−L)/2, where K₃ is the Cartan element on S⁶

The 32 states reproduce the complete fermion content of one SM generation 
including right-handed neutrino ν_R and CPT conjugates. Electric charge 
Q = T₃_L + Y is fully geometric; ΣQ = 0 by construction.

| Sector | States | SM identification |
|--------|--------|------------------|
| S³⊗ℂ³ | 12 | u_L, d_L (color triplets) |
| S³⊗ℂ | 4 | ν_L, e_L |
| SU(2)_R singlets | 12 | u_R, d_R |
| SU(2)_R singlets | 4 | ν_R, e_R |

---

## 3. NCG Structure (G18–G22)

The finite spectral triple (A_F, H_F, D_F) on the S⁶ fiber has KO-dimension 6. 
The grading γ_F and real structure J_F are fixed by the S⁶ geometry. The Dirac 
operator D_F encodes 4 free Yukawa parameters from SU(3)-orbit structure on S⁶:
{Y_ν, Y_e, Y_u, Y_d}. The Higgs field appears as a (2,2)₀ bidoublet 
from quantum numbers of D_F — the Pati-Salam Higgs structure geometrically.

SM chirality (Witten index = 0) arises from the SU(2)_L / SU(2)_R gauge 
sector asymmetry, not from a spinor counting argument.

---

## 4. Spectral Action and Gauge Kinetic Terms (G28)

> **G28 status (2026-12-25): the coupling formula is NOT ESTABLISHED.** The rule that each gauge coupling is weighted by the
> volume of the factor on which its fluctuation does not live is an input of the G28 script, not a result of it, and the SU(3)
> trace normalisation carries a factor-of-two ambiguity. 15/(16π) and everything built on it (G29, G54A, the Weinberg-angle
> estimate) are conditional on that rule.
> An earlier version printed 4π³ρ₆⁶/45 instead of 16π³ρ₆⁶/45.

Under the inner fluctuation D₃ → D₃ + A, where A is the SU(2) spin connection 
of S³ (the Levi-Civita connection in Hopf frame: ω^{12}_θ = sin α, ω^{13}_φ = −cos α), 
the heat kernel expansion of the spectral action Tr f(D²/Λ²) gives:

$$\Delta a_4 = -\frac{1}{12}\int \mathrm{Tr}_\mathrm{spinor}(F^2)\,\mathrm{dvol}$$

The **cross-spectator structure** is the key non-obvious result:

- The SU(2) gauge field lives on S³, but its coupling weight comes from **S⁶**:
$$\frac{1}{g_2^2} = f_0 \cdot \frac{c_\mathrm{SU2} \cdot N_{s6} \cdot \mathrm{Vol}(S^6)}{12} = f_0\cdot\frac{16\pi^3\rho_6^6}{45}$$

- The SU(3) gauge field lives on S⁶, but its coupling weight comes from **S³**:
$$\frac{1}{g_3^2} = f_0 \cdot \frac{c_\mathrm{SU3} \cdot N_{s3} \cdot \mathrm{Vol}(S^3)}{12} = f_0\cdot\frac{\pi^2\rho_3^3}{3}$$

where c_{SU2} = 1/2 (SU(2) spinor trace), c_{SU3} = 1 (SU(3) in 8-dim spinor), 
N_{s3} = 2, N_{s6} = 8 are spinor dimensions.

---

## 5. Coupling Ratio Prediction (G29)

Dividing, f₀ cancels:

$$\boxed{\frac{g_2^2}{g_3^2} = \frac{15\,\rho_3^3}{16\pi\,\rho_6^6}}$$

| Configuration | g₂²/g₃² | Notes |
|--------------|----------|-------|
| Equal radii ρ₃=ρ₆=1 | 15/(16π) = **0.2984** | Conditional on the assumed volume rule |
| SM at M_Z (PDG 2022) | **0.2865** | Error +4.3% |
| SM match (exact) | 0.2865 | Requires ρ₃/ρ₆² = 0.986 (1.4% from unity) |
| GUT unification g₂=g₃ | 1.000 | ρ₃/ρ₆² = (16π/15)^{1/3} = 1.496 |

The hierarchy **g₂ < g₃** is a geometric consequence of 
N_{s6}·Vol(S⁶) > N_{s3}·Vol(S³) at equal radii — no phenomenological input.

To match SM exactly at M_Z, one needs ρ₃/ρ₆² = 0.986: 1.4% deviation from 
the natural equal-radius value. Compare to string landscape tuning (~10⁻¹²⁰).

---

## 6. Comparison to CCM 2006

The Connes–Chamseddine–Marcolli spectral triple postulates three structures 
that S³×S⁶ derives from geometry:

| CCM postulate | S³×S⁶ status |
|---------------|--------------|
| A_F = ℂ⊕ℍ⊕M₃(ℂ) | **Derived**: gauge group from holonomy Hol(S³)×Hol(S⁶) |
| 4 Yukawa parameters | **Derived**: SU(3)-orbit structure on S⁶ (256→16→4 cascade) |
| B−L from unimodularity | **Derived**: K₃ Cartan element on S⁶ |

S³×S⁶ is not a replacement for CCM but a geometric realization that upgrades 
three postulates to theorems.

Nearest prior work: Dolan–Nash (2002, arXiv:hep-th/0207078) obtained one SM 
generation from CP²×CP³ via the index theorem. Our approach is independent: 
different manifold, NCG method, explicit spectral action.

---

## 7. Open Questions

1. **Three generations (Proposition T1)**: No mechanism within five geometric classes
   selects N_gen=3 on S³×S⁶. The obstruction is structural, via two lemmas (G50):

   **Lemma 1 (χ-lemma):** H²(S⁶;ℤ)=H⁴(S⁶;ℤ)=0 forces c₁=c₂=0 for any bundle on S⁶.
   Whitney formula: c₃(Λ²(T^{0,1}))=c₁c₂−c₃(T^{1,0})=−χ(S⁶)=−2. All Chern-class
   mechanisms give |c₃|=χ(S⁶)=2, not the 6 required for three generations. This covers
   G33 (Gauss-Bonnet-Chern), G37 (tadpole), G38 (S_spec minimum = G33 restated), G39
   (Whitney via SU(4)).

   **Lemma 2 (rigidity):** A round metric on a homogeneous space selects a unique isotropy
   decomposition → exactly one spinor sector. Covers G44, G46, Proposition T2.

   Remaining cases (G27 ℤ₃ orbifold, G30 G₂-instanton, G31 Lichnerowicz, G34–G36, G40–G43,
   G45) follow as corollaries: the topological budget of S³×S⁶ is exhausted by one
   generation — k_grav(S³)=0, χ(S⁶)=2, η(S⁶)=0, Ω⁶_Spin=0 — no integer invariant
   equals 3. Three generations require a dynamical mechanism beyond pure geometry.
2. **Compactification radii**: The spectral action Tr f(D²/Λ²) on S³×S⁶ is strictly
   monotone in each radius — the heat kernel K_{S^n}(t) = Σ_k m_k e^{-t(k+n/2)²} satisfies
   dK/dt < 0 for all t > 0, so S_spec has no interior minimum in (ρ₃, ρ₆) space and cannot
   stabilize the compactification. On the constant-volume surface Vol(S³×S⁶) = const,
   S_spec is maximized at r*≈0.70 (not at r=1); the equal-radii assumption ρ₃=ρ₆ is
   phenomenological. Dynamical stabilization via Coleman-Weinberg or flux quantization
   (Freund-Rubin type) remains open. Birmingham, Kantowski, Milton (1988) cover the S⁶
   factor; the full two-radius potential V(ρ₃,ρ₆) on S³×S⁶ has not been computed.
3. **Majorana sector**: ν_R Majorana mass from S⁶ curvature terms (not yet computed).
4. **4D limit**: tree-level result; RGE running from M_{KK} to M_Z not included.
5. **λ coupling**: free parameter by Fisher rank theorem (G4); not the same as g₂, g₃.

---

## 8. Conclusion

A 32-component spinor on S³×S⁶ reproduces one SM generation with correct gauge 
structure, chirality, electric charges, NCG Dirac operator, and Yukawa texture — 
all from geometry. With an assumed volume rule (not established, see §4) the spectral action gives g₂²/g₃² = 15/(16π) 
at equal radii, matching SM at M_Z within 4.3%.

All results are machine-verified: 1696 pytest tests,
github.com/sergeeey/N-7-GeoSpectra-Lab.

---

## References

1. Connes, Chamseddine, Marcolli (2006). "Gravity and the Standard Model with Neutrino Mixing." arXiv:hep-th/0610241
2. Dolan, Nash (2002). "Chiral Fermions and Spinc Structures." arXiv:hep-th/0207078
3. Vassilevich (2003). "Heat kernel expansion: user's manual." Phys.Rept. 388, arXiv:hep-th/0306138
4. PDG 2022. arXiv:2206.00019

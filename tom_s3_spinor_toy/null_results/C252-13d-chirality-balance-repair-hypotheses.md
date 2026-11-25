# Decision C252 — SCOPED_NO_GO (exploratory, not pre-registered)

**Verdict:** `SCOPED_NO_GO` for a chiral massless spectrum under premises P1 to P5 below. Both repair hypotheses REJECTED only for the implementations that were tested. This is not a no-go for the parent theory, for S^3 x S^6 as a background, or for other fermion architectures.

Ledger: C252_SCOPED_NO_GO_13D_SINGLE_DIRAC_FACTORISED_LR_BALANCE

Run via `/boyko-negative-space-miner` on the topic "why does the 13D Dirac reduction on M4 x S^3 x S^6 give no chiral generations". The structural check came from an external paste (Wolfram claim) and was rebuilt here after the fact, so this folder has no pre-registration. Question type: descriptive (algebraic structure), no causal wording. Scope narrowed before the first commit (2026-11-25), see "Scope corrections".

## Premises

| id | premise | what was done with it |
|---|---|---|
| P1 | ONE complex Dirac spinor in 13D, no reality condition; spinor space C^4 (x) C^16 (64 = 4 x 16) | ASSUMED. Used by construction (`scripts/chir13.py`), not shown to be forced. C137 section 5b finds by computation that Cl(1,12) has no Majorana condition (only B B* = -1); its item W3, a symplectic-Majorana doubled pair, is not computed and not covered here |
| P2 | Factorised reduction on M4 x K with K compact and without boundary: Gamma^mu = gamma^mu (x) 1, Gamma^a = gamma5 (x) g^a, 4D chirality gamma5 (x) 1 | ASSUMED as architecture; the Clifford construction is checked. Warped or non-product backgrounds are not covered |
| P3 | The zero-mode (mass) operator is ONE product term c B (x) A with B in {1, gamma5}, c a nonzero constant and A = D_int SELF-ADJOINT (what the argument uses is ker A^2 = ker A). For the internal Dirac operator in Minkowski form it is i gamma5 (x) D_int | Self-adjointness is load-bearing, checked on shell: for a null momentum the number of massless states is 2 dim ker A for self-adjoint A, and 4 against 2 for a Jordan block. Whether every torsion or gauge term keeps D_int self-adjoint was not checked. A sum 1 (x) A1 + gamma5 (x) A2 is NOT covered: with hermiticity dropped the algebraic kernel can be unbalanced (2 against 6). With a hermitian action (M_R = M_L^dagger) a finite-dimensional sum is balanced by the rank theorem; the infinite-dimensional case is not examined. The one-term form is the limit of what was shown, not shown to be necessary |
| P4 | The residual gauge group acts as 1 (x) rho, the same on the L and R sectors | ASSUMED. Needed for "vectorlike", not for the counts. Control: with A T1 = T2 A and T1 different from T2 on ker A, P_L (x) T1 + P_R (x) T2 is a symmetry of the quadratic action, counts stay equal, zero-mode charges differ |
| P5 | No additional projection or boundary condition that correlates gamma5 with internal degrees of freedom (Weyl-type, orbifold, boundary) | ASSUMED. Control: P_L (x) pi_L + P_R (x) pi_R, commuting with the kinetic and mass forms, gives N_L = 6, N_R = 2 |

## Statement (conditional on P1 to P5)

The premises are sufficient; they are not claimed to be necessary.

The massless states lie in C^4 (x) ker A, two per kernel vector and null momentum. Hence N_L = N_R = dim ker D_int (counted in 4D Weyl fields), and with P4 the left and right zero modes carry the same representation: the massless spectrum is vectorlike. With a 3-dimensional internal kernel this is 3 L + 3 R. Whether the actual full operator on S^3 x S^6 has any zero mode is a separate question (KT-8).

Evidence: `scripts/chir13.py` and `scripts/scope_premises.py` (logs in `logs/`), finite-dimensional linear algebra on C^4 (x) C^16 with random internal operators. The statement itself is elementary linear algebra (apply the conjugate operator to get A^2 psi = 0, then use ker A^2 = ker A); the scripts check the construction and show that the controls can fail.

## Vertex statement (premise of the H1 verdict)

- For a vertex written with exactly ONE 4D gamma and k internal gammas: k even gives gamma^mu (x) (...) (vector), k odd gives gamma^mu gamma5 (x) (...) (axial) (`scripts/rank_parity_vertices.py`). In Cl(13) the products of rank r and rank 13 - r are proportional (checked through the product of all 13), so the criterion is the 4D factor of the vertex as written, not the 13D rank alone. The minimal connection and torsion terms of the Dirac operator with one 4D gamma have even k.
- Terms with no 4D gamma connect L with R only (mass type); they are not gauge currents.
- For a vertex gamma^mu (x) X with the same X on both chiralities and a self-adjoint internal mass operator: g_R = S g_L S with S = sign(D_int), set to 1 on the kernel; S commutes with the mass (on zero modes g_L = g_R). In the eigenbasis of D_int, |g_L,ij| = |g_R,ij|. Inside a degenerate pair of eigenvalues +lambda, -lambda the elementwise moduli depend on the basis; the invariant statement is the unitary equivalence by a mass-commuting matrix.
- Self-adjointness (more generally normality of M_L) is load-bearing: for a non-normal M_L the control finds no such matrix and |g_L| differs from |g_R|.
- A Kaluza-Klein dipole term Gamma^{mu nu a} (two 4D gammas) is a tensor coupling, not a vector vertex. One random instance had equal L and R block norms (`scripts/skeptic/h3.py`). Not examined further.

## Repair hypotheses: tested implementations only

- **H1** (chirality in the interactions, via massive gauge fields from non-Killing internal fields, after Baptista arXiv:2506.09126). **FALSIFIED for the tested implementation only:** single 13D Dirac field, factorised Clifford module, a random 16 x 16 hermitian D9 with a 3-dim kernel, vertices gamma^0 (x) X with 200 random hermitian X and 50 random combinations of rank-1 and rank-3 terms with one 4D gamma, couplings projected on the kernel: A_LR = 0; control with a rank-2 term A_LR = 0.089 (`scripts/skeptic/h1.py`). The zero follows algebraically from the vertex having no axial part; the draws check the code and the control shows the measure can be non-zero. NOT tested: actual non-Killing vector fields on S^3 x S^6, numerics between massive modes (covered only by the vertex statement above), non-normal mass operators, even-dimensional K (the setting of Baptista's abstract, illustrated on S^2 and T^2).
- **H2** (S^3 only as multiplicity space, chirality from the S^6 index, N_L - N_R = index x multiplicity). **FALSIFIED as an explanation, in a finite toy model only** (it is a change of model): a random matrix D6 of index 1 (dimensions 21 and 20) and diagonal toy D3 (`scripts/skeptic/h2b.py`, `h4.py`). 13D-Dirac form: N_L = N_R. 10D Dirac with multiplicity 6: 12 + 12 components. 10D Weyl projection with multiplicity 6: 0 + 12 components (6 Weyl fermions). So in the toy the Weyl projection in even dimension switches the result, not the placement of S^3. The actual operators on S^3 and S^6 were not used. Remark, not computed: Cl(13) = Cl(10) (x) Cl(3) contains a full 10D Dirac field, not a Weyl one. [MEMORY, formulas not sourced] S^3 multiplicities (n+1)(n+2) and (n+1)^2 never equal 3.

## Kill Analysis

Killed: H1 and H2, each only under the implementation named above.

Not killed: (a) the conditional statement above; (b) any model that drops one of P1 to P5, among them a Weyl condition in an even dimension (standard index mechanism; the repository's twisted S^6 index 1, C2, would belong to such a different model), sum or non-product operators, a gauge action that differs on L and R, projections, boundary or orbifold constructions; (c) non-Dirac and higher-dimension couplings. None of (b), (c) was tested as a physical model; the controls in `scope_premises.py` only show that premises are load-bearing.

Relaxation map (one premise per new experiment ID): P1 reality condition or doubled field; P2 non-product background; P3 sum operator with hermiticity, infinite dimension; P4 chirality-dependent gauge action; P5 projection or boundary. No new repair was started within the same premises.

## Open question (recorded, nothing run)

**Is the single standard (unconstrained complex) 13D Dirac field a necessary consequence of the parent theory, or an additional architectural assumption?** Status: OPEN, [UNKNOWN]. Everything above inherits this as P1. Related records: C132 (13D parent-action survey, candidates only), `PARENT_ACTION_GATE.md` (fields a parent construction must supply), C137 section 5b and W3 (no Majorana condition; symplectic-Majorana doubling not computed), OB1 PARKED. These records were not re-audited here.

## Scope corrections made before the first commit

1. "N_L = N_R for ANY internal operator" was too broad. It holds for one product term B (x) A (P3).
2. "Every vertex of a Dirac-type operator is vector" was too broad. It concerns vertices with exactly one 4D gamma; the L/R equality of couplings also needs a normal mass operator.
3. The H1 and H2 verdicts now name the tested implementations; H2 rests on a toy model.
4. A first elementwise check |g_L| = |g_R| in `scope_premises.py` failed on a +-lambda spectrum. The check was wrong (basis choice in a degenerate pair); it was replaced by the mass-commutation criterion with a distinct-spectrum case and a non-normal control.
5. Pre-commit review (second context-blind skeptic, verdict NEEDS_WORK): self-adjointness of D_int was a hidden premise (reproduced here with a Jordan block); the first P4 control built a generator that was not a symmetry of the action; the INDEX row said the premises were necessary; an undefined retry threshold was removed. These are corrected above.

## Skeptic and independence

Context-blind skeptic in a fresh context, given only the hypotheses and the setting facts: FALSIFIED on both. Its scripts are in `scripts/skeptic/` (only change: a first line `# ruff: noqa`). sha256 of the originals, h1, h2b, h3, h4: a7d72a94..., e142f85c..., 00ca2d22..., f2056cdc... Concern "Baptista's mechanism needs even-dimensional K": **Accepted**, recorded under H1. Concern "S^3 modes are massless only because D3 was dropped": **Accepted limitation** of H2. Independence rung: independently written code, same model family, no human review. `scope_premises.py` was written by the author of this file.

## Novelty and sources

Delegated multi-round novelty search NOT run: ceiling "closely related". The vanishing of chirality for an odd-dimensional internal space is a standard fact [MEMORY, not sourced]. Witten 1981 (Nucl. Phys. B186, 412) abstract [VERIFIED-opened] says the proper fermion quantum numbers are difficult to achieve; the odd-dimension statement is not in that abstract. Related, abstract level only: Baptista arXiv:2506.09126 and 2306.01049 [VERIFIED-opened]; Gresnigt 2609.10569 and Furey-Hughes 2409.17948 [WEAK, not re-checked for this file]. Own earlier records: null_results Round81, C134.

## Use

Barrier next to channel distinguishability (C251) and KT-8, valid only under P1 to P5. Not for sending (Tom line, rules 5 and 17).

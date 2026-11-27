# First screen of an external literature report (2026-11-28)

Input: a report pasted by the owner ("Litmaps research transfer", five priorities). Screen against
`docs/RESEARCH_TASK_2026-11-26_selection_principle.md` (first screen and five acceptance criteria).
Not a search, not an experiment, no ledger entry, not independently reviewed.

## Status (owner, 2026-11-28)

Screen accepted. The charge rule below is kept in reserve
(`parked/SCREEN-20261128-c253-charge-rule.md`); no further contact-charge checks unless they bring
the selection principle closer.

## Verdict

**None of the five directions, as proposed, fixes an input that is free now.** No candidate enters
the selection-principle search. One item is useful as a measuring tool for candidate A of C253.

## Sources

| source | what was checked |
|---|---|
| arXiv:2611.31538 (Gorokhovsky, van Erp, 2026-11-23) | [VERIFIED-opened] abstract, introduction, Theorem 1.1 |
| arXiv:2603.23191 (same authors) | [VERIFIED-opened] abstract |
| arXiv:1808.00009v3 (Garcia-Etxebarria, Montero) | [VERIFIED-opened] abstract and search excerpts on discrete symmetries and baryon triality |
| arXiv:1903.04769v2 (Besnard) | [VERIFIED-opened] abstract and introduction |
| DOI 10.1007/s11511-014-0114-5, 10.1016/j.jpaa.2005.04.001, 10.1063/1.2408400, 10.1016/S0393-0440(97)00068-5, 10.1103/PhysRevD.88.066002 | Crossref record exists with the expected title; content NOT checked |

Not checked: every statement about Litmaps (query and paper counts, access errors, the map itself).
The report cites a third-party arXiv mirror domain; it was not visited.

## Corrections to the report

1. "The contact architecture so far gave only an integer index": wrong. C253 computed the U(1)
   charges of the zero modes (`logs/run_zero_mode_charges.txt`), which is the graded index in R(U(1))
   at finite cutoff.
2. Dai-Freed as a new lead: C256 already used arXiv:1808.00009 for the C255 witness; it restricts
   nothing there.
3. C257 is not about equivariant indices (it is a Legendre-coefficient result of another line).
4. "Blocker A+ (physical projection)": no such blocker found in this subproject; `A+` there is the
   iota-even function algebra of the C11 step 1 search.

## Screen

| direction | hypotheses of the source | what stays free | fails | already here |
|---|---|---|---|---|
| Equivariant Heisenberg index | closed contact manifold; compact G preserving the contact form; G-equivariant Heisenberg-elliptic operator of order zero (C253's P has order 2, so a reduction is needed, not done) | beta, alpha, the matrix field g, hence the whole character; for this background the only symmetry identified is one U(1) | first screen, criterion 4 | C253 charges; symmetric charges already noted as unprotected |
| Discrete anomaly (baryon triality) | Standard Model field content with given Z3 charges, the symmetry gauged; result: number of generations 0 mod 3 (if charges do not depend on the generation) | the content, the charges, the gauging; 3, 6, 9 all allowed; a Z_n inside an anomaly-free U(1) adds no condition (source, section on discrete symmetries) | first screen in this setting (no derived field content to apply it to) | C256; G34-A2 |
| Uniqueness of the physical projection | 4D almost-commutative Lorentzian triple with a four-parameter finite family; invariance under the Krein unitaries commuting with J and chi (uniqueness is lost under gauge invariance only) | finite algebra and multiplicities; selects a subspace, not content | first screen; no map to a 13D or 14D model given | G35; C11 step 1 |
| Dirac induction, finite spectral triple classification | (not read) | by construction the output depends on a chosen subgroup, representation or multiplicity matrix [MEMORY] | criterion 4 [INFERRED] | Round61-BL: a family of dimension at least 3 survives |
| Equivariant reduction on nearly Kahler cosets | (not read) | cosets and fluxes are chosen [INFERRED] | not a selection statement as described | G30-G37 rows |

## Cheap applicability check, direction 1

Rule [INFERRED, not derived from Theorem 1.1]: for gamma = beta + alpha g^m, each odd n with
|n - beta| < |alpha| contributes U(1) charge n/2 with multiplicity m (negated for g^dagger). Level
n = +-1 is the Toeplitz value on the fixed circle, (a - 1/a)/(1 - a^-2) = a with a = exp(i theta/2);
the shift for higher levels is assumed. One orientation convention is fixed to agree with case P3.

Script `scripts/screen_c253_charge_rule.py` (reads stored C253 results only):

- P3, Q1, Q6b, Q7, Q8, Q9 at high cutoff: agree. Post hoc, the rule was written after seeing them.
- P4, P5, P6, P7 from the J <= 16 table run: 4/4 agree; predictions typed before these charges were
  displayed. Weak test: each is a close relative of a seen case, and these cases were never
  re-converged.

Conditional consequence [INFERRED, rests on the rule]: for a single block of this form the charges
come from consecutive odd integers with one common sign, so their sum vanishes only if the set is
symmetric; then q and -q pair. Gauging this U(1) with no other charged fields would leave only
pairable content. Whether it is gauged is not established; direct sums of blocks are not covered.

## Does not mean

1. No selection principle was found or ruled out; only these five proposals, as stated, were screened.
2. No new mathematics: the check is a consistency test of known index theory on stored numerics.
3. Rows marked "not read" are screens of the idea, not of the paper.

## If continued (not started)

Derive the character of C253's P from Theorem 1.1 of arXiv:2611.31538 (reduction to order zero,
orientation and signs from the paper's conventions), then run one case not yet computed, for example
beta = 2, alpha = 1.5 with g^2, predicted charges {1/2: 2, 3/2: 2}. It checks a tool, not a principle.

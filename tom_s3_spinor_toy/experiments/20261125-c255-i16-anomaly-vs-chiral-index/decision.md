# Decision C255 — 14D local anomaly cancellation versus the protected chiral index

**Verdict:** candidate no-go N is FALSIFIED (a witness exists), under these premises: spin-1/2
fields only, local perturbative anomalies only, no Green-Schwarz or other counterterm, this K.
In that setting no theorem can force the protected index to vanish.

Ledger: C255_14D_LOCAL_ANOMALY_CANCELLATION_COMPATIBLE_WITH_NONZERO_CHIRAL_INDEX_ONE_ARCHITECTURE

Setting: M4 x K, K = S^3 x S^1 x S^6 (stably parallelizable, so Ahat(K) = 1), compact gauge group
G, spin-1/2 content V = R+ - R-, background in a subgroup of G, unbroken commutant H.

## 1. Analytic constraints [INFERRED: paper derivation; the witness instance is checked exactly]

**(a) Cancellation.** I16 = sum over g of Ahat_4g(TX) ch_(8-2g)(V). The Ahat_4g are independent of
each other and of the gauge curvature, so for spin-1/2 fields alone and no counterterm mechanism
I16 = 0 iff ch_0, ch_2, ch_4, ch_6, ch_8 of V vanish. Odd characters do not occur in I16, and
characters of degree 10 or more do not occur either.

**(b) The right observable.** A 14D Weyl field in R and in Rbar is one field. The bare index flips
sign under that relabelling; chi_r = n_r - n_rbar (r an irrep of H) does not. chi(V) = chi(Vbar),
so chi is fixed by V + Vbar.

**(c) What cancellation does imply.** V + Vbar has only even total degree, so (a) gives
ch_j(V + Vbar) = 0 for all j <= 9. The index on K uses background degree 5. Hence

    sum_r chi_r tr_r(f^b) = 0 for every b <= 4,

The even-b conditions are empty because chi_rbar = -chi_r; the content is b = 1 (mixed
gravitational) and b = 3, the 4D perturbative anomaly conditions (the same follows from descent: the
4D polynomial is the integral of I16 over K). Nothing is imposed for b >= 5, where chirality lives.

**(d) Sufficient conditions for chi = 0** (elementary, not no-gos for the programme): every irrep of
H is self-conjugate; or the background has no nonzero degree-5 part of the characters on K.

## 2. Witness (`scripts/witness_i16.py`, `logs/run_witness_i16.txt`, `results_c255.json`)

G = SU(2) x SU(3) x U(1), V = (2 - 1 - 1) x 3 x (B - Bbar), B = {1, 5, -7, -8, 9}: 60 + 60 Weyl
components. Background: instanton number k4 on S^3 x S^1 in SU(2), k6 = integral of ch_3 on S^6 in
SU(3). Existence [INFERRED, source not cited]: SU(2) bundles on S^3 x S^1 are classified by c2;
on S^6, c3 is even (Bott) and integral ch_3 = c3/2; T S^6 with its almost complex structure gives
c3 = 2. H contains U(1) (centre factors may enlarge it).

| prediction or control | result |
|---|---|
| P1: I16 = 0 and ch_0..ch_8 (even) = 0, 20 random integer points | holds |
| P2: V + Vbar zero below degree 10, nonzero at 10 | holds |
| P2: net 4D charges: 2 k4 k6 copies of B (sign convention) | holds |
| P2: 4D moments of n_q: degree 0, 1, 3 zero; degree 5 = 25200 (k4 = k6 = 1) | holds |
| P3: no summand pair allows a gauge-invariant bare mass | holds |
| C+ single Weyl field; C1 charges not anomaly-free; C2 singlets removed: I16 != 0 | all nonzero |
| C3 relabel R -> Rbar: I16 and chi unchanged; C4 flip chirality: chi changes | holds |

The script computes chi from the index rule (doublet gives k4, singlet 0, 3bar flips k6); that rule
is the Atiyah-Singer input, not something the script derives.

**Generalisation [INFERRED]:** the argument for P1 uses only ch_1 = ch_3 = 0 of B - Bbar, that is,
4D anomaly freedom of B. So EVERY perturbatively anomaly-free 4D representation B of H appears in this class, with
multiplicity 2 k4 k6 and only with such multiplicities (so, for example, a single copy of an
indivisible B does not appear here). Beyond that multiplicity the 14D condition does not restrict B.
Consequence: the class is not predictive; B and the number of copies are inputs. The factor 2
belongs to this construction and is not claimed necessary.

## 3. Mechanisms considered separately (not computed; [INFERRED] unless stated)

- **Green-Schwarz.** It replaces I16 = 0 by factorisation, I16 = sum X_a Y_(16-a), a weaker
  condition, so it cannot create a no-go from the polynomial. It adds topological conditions: with no
  sources, dH = X_a forces the class of X_a on closed K to vanish. H^(2m)(K) is nonzero for 2m = 0,
  4, 6, 10 and zero for 2, 8. So a degree-4 factor constrains a weighted sum of S^3 x S^1 instanton
  numbers, degree 6 the S^6 flux, degree 10 an index-density combination. Depending on the factors
  this can kill the index; with several gauge factors it need not. It can also give a U(1) a mass and
  remove the protecting charge. The 10D mechanism is described in Bilal, arXiv:0802.0634v1, section 12
  [VERIFIED-opened, search excerpts]; no 14D factorisation was constructed.
- **Spin-3/2 and self-dual fields** (14D: 7-form field strength). Their polynomials (Bilal section
  11.4, excerpts) are again of total degree 16 with gravitational factors, so only even gauge
  characters enter; odd characters stay unconstrained. Self-dual forms carry no gauge charge. Their polynomial is not proportional to Ahat_16, so they
cannot by themselves offset N+ different from N-; a combination with spin-3/2 fields (as in 10D
IIB) would be needed and was not examined in 14D. Consistency of charged spin-3/2 fields and their zero-mode index were not
  examined.
- **Inflow** (boundaries, defects, orbifolds): outside the setting.
- **Cancellation without vectorlike doubling:** realised by the witness (P3), with spin-1/2 only.
  If SU(2) were broken by an extra scalar, masses between the doublet and the singlets would become
  allowed; the U(1) charge still protects chi.

## 4. Minimal testable architecture (structural; minimality of any content NOT claimed)

1. Elementary 14D gauge fields. Pure metric Kaluza-Klein is not enough (Witten / Atiyah-Hirzebruch
   vanishing for isometry charges [MEMORY]).
2. A background with nonzero ch_2 on S^3 x S^1 and nonzero ch_3 on S^6 (or another nonzero
   degree-5 combination on K).
3. A commutant H with complex representations.
4. Content with even characters zero up to degree 8, or an explicit Green-Schwarz factorisation that
   passes the tadpole conditions.

Open tests, in order of killing power: (i) global anomalies of the witness class (bordism in
dimension 15, not computed); (ii) whether the background solves any equations of motion and is
stable; (iii) a principle that fixes the content. Without (iii) the line explains no number.

## What this result does NOT mean

1. Not a consistent theory: only local perturbative anomalies; 14D gauge theory is non-renormalisable.
2. Not three generations, not the Standard Model, not a derivation from S^3 x S^6 geometry.
3. Not a minimal content.
4. Novelty: known tools (descent, index theorem, moment splitting); no literature search for this
   statement was run.
5. Nothing about Tom Lawrence's theory; nothing for sending.

## Review

Context-blind same-model skeptic, NEEDS_WORK (wording), applied: verdict scoped to its premises;
"no further than 4D" replaced by the multiplicity statement; self-dual sentence corrected (the
skeptic computed L_16 / Ahat_16 at three root sets and got three values; not rerun here); even-b
conditions marked empty; bundle existence upgraded to inferred. Correction to `claim.md` (left as
pre-registered): n_r is the net number of left-handed 4D fields from the r-isotypic index, and the
parenthesis there describes chi_r. The P2 check of chi is not independent: the script hard-codes
the index rule. These fixes were not re-reviewed; no human review.

## Note on C254 review points left open

`depends_on: []` in the C254 ledger row is kept: C252, C253 and C1_S6_INDEX_1 are cited, the result
does not rely on them. `evidence_status: INTERNALLY_CERTIFIED` is kept with the stated limit (one
same-model pass, no human review).

## Reproduction

`python -I scripts/witness_i16.py` (under 1 s, one process).

# C255 claim — does cancellation of the 14D local anomaly force the protected chiral index to vanish?

Written 2026-11-25, BEFORE any run of the script in this folder (author's assertion; no external
timestamp). The analytic argument and the witness below were derived on paper BEFORE this file:
the script is a check of a derivation, not a blind test of a prediction.

## L0 and Zero-Signal gate

- Question type: **descriptive** (algebra of characteristic classes). No causal wording.
- Entities: spin-1/2 content V = R+ - R- (virtual representation of a compact 14D gauge group) on
  M4 x K, K = S^3 x S^1 x S^6, with a background in a subgroup and unbroken commutant H.
- Observable: chi_r = n_r - n_rbar, n_r the index on K of the r-isotypic part (net left-handed 4D
  Weyl fields in r minus those in rbar). It is invariant under relabelling a 14D summand R as Rbar.

## Falsifiable statement

N (candidate no-go): "I16 = 0 for the spin-1/2 content implies chi_r = 0 for every r and every
background." The derivation says N is FALSE.

## Analytic argument to be checked

1. I16 = sum over g of Ahat_4g(TX) ch_(8-2g)(V); with Ahat_4g independent, I16 = 0 iff
   ch_0, ch_2, ch_4, ch_6, ch_8 of V vanish.
2. chi(V) = chi(Vbar), and V + Vbar has only even total degree. Hence cancellation gives
   ch_j(V + Vbar) = 0 for all j <= 9. On K (Ahat = 1) the index uses background degree 5, so only the
   H-moments of degree <= 4 of chi are forced to vanish (the 4D anomalies). Degree >= 5 is free.
3. Witness (NOT claimed minimal, not chosen for any number of generations):
   G = SU(2) x SU(3) x U(1), V = (2 - 1 - 1) x 3 x (B - Bbar), B = {1, 5, -7, -8, 9}.

## Predictions for the witness (exact rational arithmetic, random integer Chern roots)

P1: the degree-16 part of Ahat * ch(V) vanishes identically; each ch_k(V), k even <= 8, vanishes.
P2: ch of V + Vbar is nonzero at degree 10; chi_q = 2 k4 k6 for q in B (k4, k6 the integers on
    S^3 x S^1 and S^6), with sum_q n_q q = 0, sum n_q q^3 = 0, sum n_q q^5 != 0.
P3: no 14D summand of one chirality equals (up to conjugation) a summand of the other, so there is
    no gauge-invariant bare mass.

## Controls (each must come out as stated, otherwise the harness is invalid)

- C+ : single Weyl field: I16 != 0.
- C1 : B replaced by {1, 5, -7, -8, 8}: I16 != 0.
- C2 : singlets removed (V = 2 x 3 x (B - Bbar)): I16 != 0.
- C3 : relabelling one summand R -> Rbar with the same chirality: I16 and chi unchanged.
- C4 : flipping the chirality of that summand: chi changes.

**Kill criterion:** any of P1-P3 fails => the witness is wrong and N stays open.

## What this will NOT mean

1. Only LOCAL perturbative anomalies; global anomalies (bordism) are not examined.
2. No equations of motion, stability, quantum consistency of 14D gauge theory, or geometric origin
   of the gauge group (this is not pure Kaluza-Klein).
3. Not three generations and not the Standard Model.
4. Not a minimality result.
5. Novelty ceiling: known (descent, index theorem, moment splittings).
6. Nothing about Tom Lawrence's theory.

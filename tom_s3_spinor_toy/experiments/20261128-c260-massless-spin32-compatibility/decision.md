# Decision C260 — compatibility of an interacting massless spin-3/2 field

**Status: WEAKENED; conditional exclusion, not a selection principle on its own; parked.**
The first wording failed; what stands is the amended statement below, which was not re-reviewed.

Ledger: C260_SPIN32_COMPENSATOR_CLOSED_ONLY_INSIDE_LORENTZ_INVARIANT_CLASS_NOT_A_SELECTOR

## What failed

"Class W of `claim.md` is empty" is false as worded: K.-S. Choi, arXiv:1504.00602, proposes a
twelve-dimensional supergravity with one time direction, one direction necessarily compact and,
explicitly, no full twelve-dimensional Lorentz symmetry, with fermions completed to linear order.
W did not require Lorentz invariance in D dimensions, so that theory lies inside it.

**Post-hoc step.** S as worded FAILED by the pre-registered K1; W' is a narrowed variant written
after review. Anti-overfitting check for W': independent motivation yes (C254 already requires 14D
diffeomorphism invariance, and local Lorentz invariance is the standard condition for spinors);
predictable before the counterexample: arguable; narrower than before, not wider; unlike the
assumption rejected in C259, its premise is not false.

## What stands (amended after review)

**Class W'.** W with D = 12, 13 or 14, one time, and in addition an action invariant under local
Lorentz transformations in D dimensions with the gravitino a vector-spinor of SO(1, D-1). The 14D
compensator routes of C254 and C255 assume 14D diffeomorphism invariance already.

Within W' an interacting massless spin-3/2 field is not expected to exist [INFERRED from the chain
below; not a theorem proved here]. This closes the spin-3/2 part of the compensator routes left open
by C254 and C255, inside W'. C255 also names a combination with self-dual fields; only a combination
without an interacting massless spin-3/2 field in W' survives.

## The chain, link by link

| link | what is shown | strength |
|---|---|---|
| L1a: gauge variation of the minimal Rarita-Schwinger term is proportional to the Einstein tensor | checked for D = 4..7 with random curvature tensors; control with Bianchi violated fails | algebraic identity [VERIFIED for those D; INFERRED for D = 12-14] |
| L1b: it can only be cancelled by varying the metric, so local supersymmetry is needed | standard Noether argument; four-dimensional support: Grisaru-Pendleton and Boulanger-Esole abstracts (the latter assumes locality and Poincare invariance) | [INFERRED] above four dimensions; non-minimal couplings not examined |
| L2: with one time and D = 12-14 there are more than 32 real supercharges | 64 (D = 12), 128 (D = 13, 14); C137 finds no Majorana condition in 13D | counted for these D; the reality rule is standard |
| L2b: more than 32 supercharges force spin above two | Choi, introduction: otherwise a field of spin higher than two appears in four dimensions; no consistent interacting such theory is known | stated in a source, not derived here; rests on full Lorentz symmetry |

A first run of the check used the wrong overall sign (-4 instead of +4) and failed; that log, from a
version without D = 7, is kept (`logs/run_check_rs_identity_first_wrong_sign.txt`). The statement
tested is the proportionality. The spinor count (T4) is the same author's rule, not an independent
check.

**Vacuum premise.** The multiplet step assumes the theory can be linearised about a maximally
symmetric D-dimensional vacuum; a Lorentz-invariant action without one is not covered. The product
backgrounds of the programme are not such a vacuum.

## Kill analysis

- **K1 fired for W** (candidate theory inside the class); not fired for W' so far: no counterexample
  was searched for after the amendment.
- **K2 fired in part:** the preprint already writes that standard supergravity is capped at eleven
  dimensions, which covers D = 12-14. New here is only the link "a spin-3/2 compensator needs local
  supersymmetry".
- **K3 fired:** leaving W' removes the restriction, and the demand forbids none of these: no
  D-dimensional Lorentz invariance (Choi), infinite towers or higher spins, non-local or topological
  gravitino actions, Chern-Simons supergravities (degenerate linearisation, hence outside W).
- **K4 not fired:** C254 and C255 list spin-3/2 completions as open.
- **K5 fired:** the two-derivative linearisation is a premise about the action, in every dimension.
  Chern-Simons supergravities exist in odd dimensions (Troncoso-Zanelli; Lagrangians constructed for
  D = 5, 7, 11, superalgebras for all dimensions; D = 13 [INFERRED]); other higher-derivative
  gravitino actions, including in D = 14, were not examined.

Like C261, this rests on premises that no document of the programme adopts (here: the premises of
W'). The difference is only that C260 closes a route the programme had listed as open.

## Consequence for the programme

The anomaly-free spin-1/2 class of C255 is untouched and still admits arbitrary content, so nothing
is selected.

**Revival condition (to count as a principle):** an independent reason for the premises of W', stated
beforehand, together with a restriction on the remaining spin-1/2 content.

## Relaxation map

| premise | change | effect |
|---|---|---|
| D-dimensional local Lorentz invariance | drop it | a twelve-dimensional proposal exists |
| one time | two times | twelve-dimensional supergravities are proposed in signature (10,2); in D = 14 the supercharge count stays above 32 |
| spin <= 2 | infinite higher-spin towers | not covered |
| two-derivative linearisation | Chern-Simons point (odd D) or higher derivatives | outside W'; not examined |
| minimal coupling | non-minimal couplings | not examined |
| massless | massive | no chiral anomaly contribution |

## Review

A context-blind skeptic agent (same model family) returned: the first wording FALSIFIED, WEAKENED
after adding Lorentz invariance. Its findings are applied here; this text was not re-reviewed.

## What this result does NOT mean

1. No theorem about theories with spin-3/2 fields.
2. Nothing about the viability of S^3 x S^1 x S^6 or any field content other than the closed route.
3. No selection of content, group or number of generations; no novelty.
4. Nothing about the separate correspondence line.

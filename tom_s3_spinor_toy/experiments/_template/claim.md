# [GATE-ID] Claim — [Short description]

**Date:** YYYY-MM-DD  
**FL tier:** [ ] Micro  [ ] Standard  [x] Full  
**Question type:** [ ] descriptive  [ ] predictive  [ ] causal

---

## Prior Result Gate (MANDATORY — fill BEFORE writing anything below)

> Do not proceed past this section until status is NEW or OPEN.
> Full 7-step protocol: `PRIOR_RESULT_GATE.md` (this experiment dir,
> or the nearest one up the tree). One real incident motivates this:
> a round rediscovered a result a prior round had closed two days
> earlier, because the intervening round reopened it without checking
> and this one trusted that framing instead of re-verifying.

1. Exact claim: _______________________________________________
2. `decision.md` grep (formula + synonyms): [ ] done, 0 hits / hits reviewed at: ___
3. `round*_claim.md` + scripts grep: [ ] done, 0 hits / hits reviewed at: ___
4. `null_results/` + `parked/` grep: [ ] done, 0 hits / hits reviewed at: ___
5. `git log -S`/`-G` pickaxe: [ ] done, 0 hits / hits reviewed at: ___
6. Primary source re-read (not from memory): [ ] done, source/pages: ___
7. **Status:** [ ] NEW  [ ] OPEN  [ ] CLOSED  [ ] SUPERSEDED  [ ] DUPLICATE  [ ] RETRACTED  [ ] PARKED

If CLOSED/SUPERSEDED/DUPLICATE/RETRACTED/PARKED → STOP here, cite the
prior result instead of proceeding.

---

## Estimand

**Population:** [Who/what — e.g. "Rank-3 bundles on S⁶"]  
**Intervention:** [What exactly]  
**Comparator:** [vs. what baseline]  
**Endpoint:** [Measured quantity with units]  
**Summary measure:** [Population-level statistic — prefer absolute over HR/OR]  
**MCID:** [Minimum practically important difference — below this = don't act]

---

## Claim

[Falsifiable statement in one sentence. Must be pre-registered BEFORE seeing results.]

Supporting sub-claims:
1. [Sub-claim 1]
2. [Sub-claim 2]

---

## Kill criterion (MANDATORY — fill BEFORE running)

> What exact result would FALSIFY this claim and STOP the experiment?

| Kill condition | Threshold |
|---|---|
| [Condition A] | [e.g. ind ≠ 3] |
| [Condition B] | [e.g. rank(J) ≥ 3] |

If FAIL → kills: [Which hypothesis in ACH matrix / which sub-branch dies]  
If PASS → survives: [What it strengthens]

If no hypothesis is killed by FAIL → gate is not scientifically motivated. Do not run.

---

## Checks planned

Every check whose PASS you intend to quote as evidence needs a **negative
control**: an input for which that check MUST report failure. Name it here,
before running — see `docs/negative_control_pattern.md` and the helper
`experiments/_template/negative_control.py`.

| # | Check | Negative control — input for which this check MUST fail |
|---|---|---|
| T1 | [description] | [e.g. "the same spectrum with one multiplicity broken"] |
| T2 | [description] | [e.g. "an unrelated random matrix of the same shape"] |
| T3 | [description — include at least one adversarial/edge-case check] | [...] |

If you cannot name an input that makes a check fail, the check may be unable to
fail at all — five such checks reached a verdict in the C179–C182 sequence, and
self-review caught none of them. Record each control's outcome as a boolean in
the results JSON (`res["negative_control"] = nc.as_dict()`), then before closing
the round:

```bash
python scripts/check_negative_control.py experiments/<this-round>/
```

---

## Computational method controls (MANDATORY when a quoted number comes from a numerical method)

Added 2026-11-28. A solver, discretisation or statistic is run on a problem with a **known analytic
answer** before its output on the target is quoted, whenever such a problem exists. Same function, same
settings (tolerances, solver mode, start vector rule), and a size and degeneracy structure close to the
target's. This is the positive control of the method; the negative control above is still required.

State before the run: the control problem and its answer, the tolerances, and what fails the control.
If no analytic case exists, write why, and name the substitute (dense solver at a small size, or a second
independent method); results then carry that limit. **A failed control means the numbers are BLOCKED, not
quoted with a caveat.** Record every outcome as a boolean in the results JSON.

For spectral computations all of these are checked separately:

| # | Check | How |
|---|---|---|
| S1 | ordering | sorted returned eigenvalues equal the analytic ones for the requested set, index by index |
| S2 | multiplicities | group returned values within the stated tolerance; group sizes equal the analytic multiplicities; if the requested count cuts the last multiplet, say so and require the last group to equal the remaining count |
| S3 | residuals | max of the norm of `A v - mu v` over the norm of `A`, and orthonormality of the returned vectors, below stated bounds. If vectors are not returned and cannot be requested without changing the run, record S3 as skipped. A small residual shows a pair is an eigenpair, not that it is the requested one |
| S4 | spectral window | count eigenvalues independently (dense solver at a small size, or the inertia of `A - s I` with `s` placed a tolerance outside each end, never on an eigenvalue): the counts at the lower and upper ends of the window match what was returned. For the lowest `k`: no eigenvalue below the largest returned value is missing |
| S5 | repeatability | two different start vectors give the same values within tolerance. A repeated wrong answer passes, so S5 replaces neither S1 nor S4 |
| S6 | filtering after the solve | if returned values are filtered (for example only positive ones kept), repeat S1, S2 and S4 on the filtered set |

Negative controls, which must fail: for S1, S2 and S4 a deliberately wrong set (one eigenvalue removed, the
window shifted by one index, one multiplicity broken); for S3 a perturbed vector or a vector paired with the
wrong value.

One recorded case: `eigsh(which="SM")` on a degenerate lattice operator returned values that are not the
lowest ones at some sizes (`CLAIMS_REGISTRY.md` at the repository root, history of claim 24, solver note).

---

## What this does NOT mean

1. Does NOT prove [...]
2. Does NOT establish [...]
3. Does NOT apply when [boundary condition]

---

## Fence (do not change without postmortem)

- λ = FREE_COUPLING_PARAMETER  
- GEOMETRY_AGNOSTIC = True  
- safe_for_runtime = False

---

## Verdict

[OPEN — fill after running: PASS_XXX / PARTIAL_XXX / FAIL_XXX]

**Evidence:** [VERIFIED-sympy N/N] or [VERIFIED-pytest N/N]

**Status:** [planned | CLOSED PASS_XXX | CLOSED FAIL]

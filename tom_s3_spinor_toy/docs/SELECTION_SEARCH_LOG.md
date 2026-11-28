# Selection-principle search: log

Task: `RESEARCH_TASK_2026-11-26_selection_principle.md`. Focus set by the owner on 2026-11-28:
away from index theorems and spectrum construction, towards the six directions below.
Main filter: does the principle exclude at least one previously admissible variant of the physical
architecture without using the target spectrum?

Before every new study: ledger, `CYCLE_C252_C256_CLOSURE.md`, `null_results/INDEX.md`,
`parked/INDEX.md`. New experiment numbers come from the current ledger.

## Directions

| direction | state 2026-11-28 | note |
|---|---|---|
| geometric rigidity | one candidate examined: C258 | sphere instability; conditional only |
| reconstruction theorems | not screened in this round | related earlier work: C41-C58 (spectral-triple axioms on a toy doubled triple); check first what each theorem takes as input data |
| canonical geometric structures | touched in C258 | on S^6 the nearly-Kahler structure carries the term that removes the C258 restriction |
| natural differential operators | not screened in this round | related earlier work: the Dirac family D(t) and its selection problem (OB1, parked) |
| independent variational principles | C258 | output depends on the chosen action |
| deformation theory, moduli | not examined this round | prior: C175 (no deformations of the canonical instanton on S^6) |

"Not screened" means no screen was done in this round. It is not a negative result.

## Results

| id | candidate | excludes a previously admissible variant? | status |
|---|---|---|---|
| C258 | weak stability of the gauge background on a round S^n factor, n >= 5 | yes, conditionally: gauge flux on round S^6 as a stable solution of a two-derivative, metric-only gauge energy with no further coupled fields and no gravity fluctuations; nothing outside that class | WEAKENED; not a selection principle on its own (removed by a G-structure coupling); parked |

## What C258 shows about the search

The action of the bosonic sector is a free input. A stability or variational principle inherits that
freedom. The next candidate should therefore constrain the action, or the symmetry the action must
respect, from a statement made before looking at what it removes.

## Next candidate question (not started)

Does the programme's stated field content include, or exclude, a field whose vacuum value is the
nearly-Kahler torsion 3-form on S^6? The torsionful canonical connection used for the S^6 Dirac
operator is geometry; the question is whether any dynamical field carries that 3-form. If the content
excludes it and the exclusion was stated independently, C258 may be reopened; if it includes it, or
says nothing, the restriction stays removable. A reading task with no computation.

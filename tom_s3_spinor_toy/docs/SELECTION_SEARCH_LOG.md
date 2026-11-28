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
| reconstruction theorems | first screen done, none passes | audit section 8: the geometry or the representation category is the input; related earlier work C41-C58 |
| canonical geometric structures | touched in C258 | on S^6 the nearly-Kahler structure carries the term that removes the C258 restriction |
| natural differential operators | first screen done, none passes | audit section 8: the bundle is chosen first; related: the D(t) family and OB1 (parked) |
| independent variational principles | C258 | output depends on the chosen action |
| deformation theory, moduli | first screen done, none passes | audit section 8: more backgrounds than assumed (Einstein metrics on S^3 x S^6, an inhomogeneous nearly-Kahler S^6); C175: canonical instanton rigid |

A first screen asks only whether the candidate fixes a currently free input; it is not a study.

## Results

| id | candidate | excludes a previously admissible variant? | status |
|---|---|---|---|
| C258 | weak stability of the gauge background on a round S^n factor, n >= 5 | yes, conditionally: gauge flux on round S^6 as a stable solution of a two-derivative, metric-only gauge energy with no further coupled fields and no gravity fluctuations; nothing outside that class | WEAKENED; not a selection principle on its own (removed by a G-structure coupling); parked |
| C259 | consistency of a dimensional reduction (control model: 13D Einstein-Hilbert plus Lambda, not adopted) | no architecture; only exact unwarped truncations (isometry gauge fields: at most one su(2)) | rejected: not implied by the action; forcing content needs the fields to be named |
| C260 | compatibility of an interacting massless spin-3/2 field | conditionally: that compensator route for D = 12-14 with D-dimensional Lorentz invariance, spin <= 2, two derivatives | weakened after review; not a selection principle on its own; parked |
| C261 | Hamiltonian stability of higher-derivative actions | no | rejected: needs the action to be fundamental |

## What C258 shows about the search

The action of the bosonic sector is a free input. A stability or variational principle inherits that
freedom. The next candidate should therefore constrain the action, or the symmetry the action must
respect, from a statement made before looking at what it removes.

## Field-content audit (2026-11-28)

`FIELD_CONTENT_AUDIT_2026-11-28.md` (reading only, partial, one reader). It answers the question left
open after C258: no declared field supplies a 3-form along S^6, and the documents neither include
nor exclude one, so the C258 revival condition is not met. It finds no declared class of actions and
no chosen gauge connection (gaps G1-G6). Computations that depend on an action wait for those
statements, except where one is fixed explicitly as a control model.

## Theory-space audit (2026-11-28)

`THEORY_SPACE_AUDIT_2026-11-28.md`: axioms separated from hypotheses, consequences, desired results and repairs; four classes of parent action; the negative results sorted by what they depend on. No action chosen.

## Search paused; architecture audit (2026-11-28)

The owner paused the search for new compactification and stabilisation mechanisms. C262
(`BLIND_RECONSTRUCTION_AUDIT_2026-11-28.md`) is an audit of logical dependence, not a candidate: no
positive independent prediction among 21 headline statements; section 5 of the document lists the
additional condition each unreconstructed property would need.

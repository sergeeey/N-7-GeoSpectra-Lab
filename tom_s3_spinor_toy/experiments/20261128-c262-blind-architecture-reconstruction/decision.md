# Decision C262 — dependency audit and blind reconstruction

**Verdict: audit recorded, result qualified** (context-blind review: WEAKENED on the first version).
Not a selection candidate; no parked or null entry. Document:
`docs/BLIND_RECONSTRUCTION_AUDIT_2026-11-28.md`.

Ledger: C262_ARCHITECTURE_AUDIT_NO_POSITIVE_INDEPENDENT_PREDICTION

## Kill criteria

- **K1.** Under the definitions fixed in claim.md: not fired. Under the sensitivity pass with
  condition 3 read as "comparable with an observation not used as input" (a reading fixed only after
  review): fired for one statement, the absence of massless fermions on the round product. It is
  adverse to the architecture. No positive independent prediction among the 21 statements.
- **K2.** Fired for three statements of the first version, all withdrawn or rescoped: "B-L is assigned
  by particle name" (it is read from the su(3) pattern; the target enters through the embedding and
  the hypercharge coefficient); "SO(7) against G2" as incompatible premises (a naming error at preprint 631); four
  mutually exclusive radius relations (one genuine conflict, unit radii against the g2 = g3
  trajectory). In addition one class changed: B-L itself moved from explicit to target-selected, and
  explicitness stays with the hypercharge coefficient (check C6).
- **K3.** One contradiction with the blind pass: gauge fields from a product metric. Resolved in favour
  of the blind pass.

## Changes made after seeing results (not pre-registered)

- Graph data: the first run is kept in `logs/run_preprint_graph_first.txt`. In it the kappa and radius
  statements had no target ancestor; two parent edges added afterwards removed that. Target status of
  the coupling and trajectory statements was lowered. After review one unsupported parent of the
  no-zero-mode statement was removed, and the B-L premise was split into a selection and the
  hypercharge coefficient (previous state: `logs/run_preprint_graph_before_bl.txt`).
- The operational reading of condition 3.
- The material was largely read before claim.md was written.

## Review concerns and responses

| concern | response |
|---|---|
| empty "independent prediction" bin partly follows from definitions and a data edit | accepted: both readings reported, edit disclosed |
| cohomology sentence false (S^3 x S^3 also qualifies) | accepted, corrected; recorded as a preprint passage (199-202) |
| "six coloured generators" | accepted: 12 |
| G6 description | accepted, rewritten |
| colour su(3) identity treated as open | accepted: preprint 195-196, 276-277; Round107 identity left as one check not run |
| "an action is absent" | accepted: narrowed to the fluctuations and the twist |
| radius, symmetry-group and gauge-origin incompatibilities overstated | accepted, rescoped |
| harmonic-form reading of the twisted kernel | confirmed by the reviewer, conditional on the Levi-Civita connection on the twist |
| S^3 torsion family omitted | accepted, added with the preprint's own status |
| chirality is a declared convention | accepted limitation: it also contains the observed value, class kept |
| 3/8 "follows" and equal constants in the g2, g3 inference | accepted, wording |

## Checks

`check_bl_in_so7.py` 5/5; `check_coupling_and_charges.py` 6/6; `preprint_graph.py` 51 nodes, 21
statements, acyclic. The checks cover the algebra and the arithmetic, not the reading judgements that
make up the graph data. Final text and graph edits after the review were not reviewed again.

## Graph run history

| state | nodes, statements | log | headline effect |
|---|---|---|---|
| first run | 46, 20 | `run_preprint_graph_first.txt` | kappa and radius without a target ancestor; coupling, Weinberg, trajectory target-selected |
| after data edits and review | 50, 21 | `run_preprint_graph_before_bl.txt` | no statement without a target ancestor; B-L explicit |
| final | 51, 21 | `run_preprint_graph.txt` | B-L target-selected; hypercharge coefficient explicit |

Intermediate states between the first and the second row were overwritten and are not kept.

## Limits of the independent checks

1. **Blind reconstruction:** one run, same model family, premises only, no files. Blind to the project,
   not to known physics. The theorems it used are quoted from memory.
2. **Skeptic review:** one context-blind round by the same model family (it stands in for the project
   reviewer agent, whose cycle cap is exhausted). Verdict WEAKENED on the first version. It did not see
   the corrected text.
3. **Later change:** the split of the B-L premise was prompted by an advisor model that had the full
   session history, so it is not an independent check; it was not reviewed.
4. **No external or human review.** One reader of the preprint, by section.
5. **Condition 3** of "independent prediction" was made operational only after review, so the second
   reading of K1 is exploratory.

## What survives

The explicit circularities of section 3, the mismatch between the tabulated generation and the counted
zero mode, the internal inconsistencies of the coupling section, and the G97 input error.

## What this result does NOT mean

1. Not that any conclusion of the preprint is false because its derivation is circular.
2. Not a proof that no independent prediction exists anywhere in the project.
3. No correction of the preprint, no parent action, no reopened gate.
4. Nothing about the separate correspondence line.

# C262 claim — dependency audit and blind reconstruction of the architecture

**Date:** 2026-11-28
**FL tier:** Full
**Question type:** descriptive (logical dependence between statements; what follows from premises).
**Registration status:** NOT pre-registered: much of the material was read before this file. The
definitions and bins below were fixed before the graph script and the blind pass were run.

## Question

Which headline statements of the preprint depend on the result they are meant to produce, and which
properties of the architecture follow when the target spectrum, the number of generations, the
observed couplings and the target gauge group are removed from the premises?

## Prior Result Gate

`DERIVATION_GRAPH.yaml` (three chains), `ASSUMPTIONS_MATRIX.md` (five pieces for the generation
count), `docs/FIELD_CONTENT_AUDIT_2026-11-28.md`, `docs/THEORY_SPACE_AUDIT_2026-11-28.md`, rounds
92, 102, 107, 108, 109, gates G6, G51, G97, G102. None classifies circularity for the preprint's
headline statements or reconstructs the architecture without targets. Status: NEW as an audit; most
individual facts are already recorded and are cited, not rediscovered.

## Definitions

- **Target:** the Standard Model gauge algebra, charges and one-generation content, the number
  three, observed coupling ratios, observed chirality, the finite algebra of the Standard Model.
- **Explicit circularity:** a premise used in the derivation of a statement already contains the
  target value the statement produces.
- **Target-selected:** the target is reached only through a choice made in order to obtain it.
- **Conditional consequence:** follows from stated premises; it inherits their status.
- **Postulated:** an input with no derivation.
- **Independent prediction:** all four hold: no target among the ancestors, not a convention or
  normalisation, it could have come out otherwise, and it is dimensionless.
- **Unresolved:** the documents read do not decide it.

## Premise layers for the reconstruction

- L0: product M4 x K (K compact spin), product metric, Dirac equation of that metric. Nothing else.
- L1: L0 plus K = S^3 x S^6 with round factors (target-motivated, flagged).
- L2: L1 plus the nearly-Kahler G2 structure and the twist by S^- (a repair, flagged).

## Kill criteria

| id | condition | consequence |
|---|---|---|
| K1 | a statement meets all four conditions of an independent prediction | report it; the bin is not empty |
| K2 | a claimed circularity disappears when its cited lines are read | withdraw it |
| K3 | a blind-pass statement contradicts the author's layered reconstruction | resolve by argument or mark unresolved |

## What this will NOT mean

1. Nothing about whether any architecture is physically realised.
2. Circularity of a derivation does not make its conclusion false.
3. The preprint is not edited; no parent action is chosen; no gate is reopened.
4. Nothing about the separate correspondence line.

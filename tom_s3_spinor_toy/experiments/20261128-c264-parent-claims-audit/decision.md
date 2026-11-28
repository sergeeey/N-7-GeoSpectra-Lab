# Decision C264 — audit of parent claims 12 to 14

Ledger: C264_PARENT_RECOVERABILITY_CLAIMS_12_17_UNSUPPORTED_AUDIT_WEAKENED

**Verdict: audit completed; review WEAKENED (first version), findings applied, corrected text not
re-reviewed.** Document: `docs/PARENT_CLAIMS_AUDIT_2026-11-28.md`. Nothing in the parent repository was
changed.

> **Added 2026-11-28, after the audit.** Corrections were applied later the same day with the owner's
> approval (see the status history of the parent registry), and claims 2 to 11 were audited as C266. "Nothing
> in the parent repository was changed" and the limits below describe the state at the time of the audit.
> The 2026-10-15 study and the ledger entry named here are not published with this record.

## Predictions

Q1 to Q6 all held; they were written after reading the code and are confirmation of a diagnosis. Q2 is
weak for its curved cells, which are `erased` by construction.

## Review findings and responses

| finding | response |
|---|---|
| first result version predates the script and is internally impossible | verified, stated |
| the commit that changed the hard-negative file does not explain the other changed results | accepted: solver non-repeatability named as likely cause |
| solver description wrong and the strongest evidence omitted | accepted; the identical-matrix counts added |
| "contradicted" too strong for 12 to 14 and for the method text | replaced by number-only, label wrong, needs correction |
| six dependents missing, two described wrongly | added and corrected |

## Corrections to the first version, made after the review

Verdict table, provenance, solver description, hard-negative explanation, dependents, plan.

## Limits

Same-model review; ten seeds per control; claims 2 to 11 not audited; publication status of the paper
outside the repository not established.

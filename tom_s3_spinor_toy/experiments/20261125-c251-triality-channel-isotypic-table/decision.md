# Decision C251

**Verdict:** PROMOTE as a recorded input table (truth_status SUPPORTED, finding_status QUALIFIED). Not a result about physical multiplicity.

Ledger: C251_TRIALITY_CHANNEL_ISOTYPIC_TABLE_BY_DECLARED_SUBALGEBRA_IS_INPUT_NOT_MULTIPLICITY

## Evidence

- `scripts/triality_isotypic_table.py`, run 2026-11-25 with `python -I`: exit 0, ALL_PASS (`logs/run_triality_isotypic_table.txt`, `results_c251.json`). All 7 rows match the table in claim.md, written before the run (author's assertion: the folder had no timestamped copy before its first commit); singular-value gaps are about 1e-15 against 1.6 to 2.6.
- Controls: Schur (Hom_so8(V_i,V_i) = 1), conjugated copy, random non-representation (Hom = 0), closure of every declared subspace, subalgebra dimensions 28/21/21/21/14/8/15.
- Side check, arithmetic only and not a test: Friedrich/Lichnerowicz bound 81/8 <= 45/4 on round S^3 x S^6 (spectrum formula [MEMORY]).

## Provenance and independence

I wrote and ran the script in the same session, so on its own it is [VERIFIED-SYNTHETIC] in the sense of the validation-theater guard. What carries the weight is the blind skeptic (fresh context, only claim.md and the script, same model family):
- independent Fano-table octonions, 16x16 Cl(0,8) gammas, and dim Hom by the Weyl integration formula (not a null space): all 7 rows and the diagonals agree;
- Killing form and rank confirm that the declared algebras are so(8), so(7) (h^dual = 5, not sp(3)), g2, su(3), so(6);
- tolerance sweep and random-stabilizer bases do not change the numbers.
Independence rung: independently written code, same model family, no human review. Proof of the isomorphism rule (Cauchy-Schwarz over R) given by the skeptic.
Code: `scripts/skeptic/indep.py` (own model and Weyl formula; it imports the main script only to test the octonion product) and `scripts/skeptic/etests.py` (adjoint su(3), tolerance sweep, random stabilizers; uses the main script's modules), log `logs/run_skeptic.txt`, re-run 2026-11-25. Changes to the skeptic's files: a first line `# ruff: noqa` and a relative import path; sha256 of the originals: indep 291e7711..., etests b6f6bd0b...
The main script was lint-cleaned before the first commit; its re-run reproduced the recorded log and json.

## Skeptic Concerns (WEAKENED)

- Concern: the "Correction recorded" argument conflated counting and distinguishability by gauge-invariant observables, and defined "redundant" so that a gauged SU(3)_c triplet would count as one state → **Mitigated**: section rewritten, the table is stated to be input only, the definition of redundancy is left as an explicit physical choice [HYPOTHESIS].
- Concern: the su(3) row holds only for su(3) ⊂ g2 as a stabilizer (Hom = 1 for the adjoint embedding) → **Accepted limitation**, scope written into claim.md.
- Concern: isomorphism over R ignores a fixed complex structure (so(6): 4 + 4bar) → **Accepted limitation**, item 5 of "does NOT mean"; not computed.

Pre-commit review (second context-blind skeptic): NEEDS_WORK with four points, all addressed: skeptic code archived, relation to C63 stated, pre-registration marked as the author's assertion, side check marked as arithmetic.

## Relation to existing records

Reproduces, with one construction and a second independent method, the Hom numbers that C63 (so(8): inequivalent; su(3): Hom 6), G44-B1 and G102 (g2: isomorphic, Hom 2) already record, and adds the so(7)_v/s/c and so(6) rows. New content is the explicit table by declared subalgebra and the corrected criterion. C251 does not endorse the closing wording of C63's statement ("N_gen=3 is not triple-counting", with Spin(8) as the actual geometric symmetry): C63's own does_not_imply leaves the physical realisation open, and C251 claims no inequivalence criterion as necessary or sufficient. The C63 row is not edited here. The open questions (physical status of Spin(8) on the fibre, the physical Hilbert space, KT-8) are untouched.

## Use

Input for any later definition of "physical multiplicity". Not for sending (Tom line: rules 5 and 17).

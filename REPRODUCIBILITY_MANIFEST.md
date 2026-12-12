# Reproducibility Manifest — GeoSpectra Lab

> **Correction, 2026-11-28.** "Reproduced" and "verified" statements about phase 4B (claims 12 to 14)
> and the hard negatives (claims 15 to 17) do not hold as validation (audit C264, [report](tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md)).
> Running these scripts reproduces numbers from a test that cannot support the readings; the solver is
> not repeatable; the current hard-negative file reports 2 of 4 tests passed, not 3 of 4. The three
> regimes of the phase diagram are not supported, and no committed cell is `degraded`. Claims 2 to 11 were
> checked separately ([C266](tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md)): the tests of claims 2 to 9 do not support their readings; the exact value
> of claim 10 is not reproduced (its negative reading is not contradicted); claim 11 has no script. Claim 24
> (phase 4C, "N-DEPENDENT") and claim 25 (phase 4D, "3/3 DISTINCT") are not supported either
> ([registry](CLAIMS_REGISTRY.md), status history): their statistic changes with the width of each spectrum,
> the script of claim 25 compares no two samples of one geometry, and the result files named for both are in
> no commit. None of this shows that the geometries cannot be told apart.
>
> Also superseded below: "REPRODUCED" for the phase 4A rows (claims 2 to 9 are unsupported, claims 7 and 9
> are not reproducible, the result files of claims 2, 3, 5 and 6 are in no commit, claim 11 has no script),
> "VERIFIED-SYNTHETIC" for claims 15 to 18 (for claim 18 the current file reports an ablation drop of 0.042
> and a failed test, not 0%) and "VERIFIED" for claims 24 and 25.


**Version:** v0.4a-paper-complete  
**Date:** 2026-06-30  
**Status:** PAPER_COMPLETE / REPRODUCIBILITY_LOCK_PENDING  
**Paper:** `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md`

---

## Quick Start (one command)

```bash
git clone https://github.com/sergeeey/N-7-GeoSpectra-Lab.git
cd N-7-GeoSpectra-Lab
pip install numpy scipy scikit-learn
python experiments/hard_negatives_suite.py            # 3/4 PASS
python experiments/physics_rescue_track.py            # 4/4 KILLS
python experiments/phase4b_phase_diagram.py           # Phase diagram
```

---

## Environment

| Dependency | Version Used |
|-----------|-------------|
| Python | 3.10+ |
| numpy | 1.24+ |
| scipy | 1.11+ |
| scikit-learn | 1.3+ |

---

## Provenance Chain

| Phase | Script | JSON Artifact | Claim IDs | Status |
|-------|--------|--------------|-----------|--------|
| Phase 3 | `geometry_fingerprint_core.py` | Legacy JSON | #1 | REPRODUCED |
| Phase 4A | `phase4a_ensemble_full.py` | Legacy JSON | #2-3,5-6 | REPRODUCED |
| Phase 4A Validation | `phase4a_validation_minimal.py` | Legacy JSON | #4 | REPRODUCED |
| Phase 4A Crucial | `phase4a_crucial_experiments.py` | `20260629-crucial-experiments/crucial_results.json` | #7-10 | REPRODUCED |
| **Phase 4B** | **`phase4b_phase_diagram.py`** | **`20260629-phase4b/phase4b_results.json`** | **#12-14** | **STRUCTURE VERIFIED** |
| Phase 4C | `phase4c_t4_baseline.py` | `phase4c_results.json`: **in no commit** | #24 | VERIFIED (superseded, see the note at the top) |
| Phase 4D | `phase4d_cross_geometry.py` | `phase4d_results.json`: **in no commit** | #25 | VERIFIED (superseded, see the note at the top) |
| **Hard Negatives** | **`hard_negatives_suite.py`** | **`20260629-hard-negatives/hard_negatives_results.json`** | **#15-18** | **VERIFIED-SYNTHETIC** |
| **Physics Rescue** | **`physics_rescue_track.py`** | **`20260629-physics-rescue/physics_rescue_results.json`** | **#19-22** | **VERIFIED-DETERMINISTIC** |

---

## Claims → Evidence → Paper Section

See `CLAIMS_REGISTRY.md` for full 26-claim registry with levels and statuses.

---

## Freeze Notice

```
PUBLICATION FREEZE: v0.4a-paper-complete
No new scientific claims until REPRODUCIBILITY_LOCK.
Bug fixes and documentation OK.
```

---

## Next Milestones

| Milestone | Status |
|-----------|--------|
| REPRODUCIBILITY_LOCK | PENDING (figure generation, ML leakage checks) |
| arXiv submission | NOT STARTED |
| GitHub release v1.0 | NOT STARTED |

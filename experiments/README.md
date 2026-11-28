# GeoSpectra Experiments

> **Correction, 2026-11-28.** "Reproduced" and "verified" statements about phase 4B (claims 12 to 14)
> and the hard negatives (claims 15 to 17) do not hold as validation (audit C264, [report](../tom_s3_spinor_toy/docs/PARENT_CLAIMS_AUDIT_2026-11-28.md)).
> Running these scripts reproduces numbers from a test that cannot support the readings; the solver is
> not repeatable; the current hard-negative file reports 2 of 4 tests passed, not 3 of 4. The three
> regimes of the phase diagram are not supported, and no committed cell is `degraded`. Claims 2 to 11 were
> checked separately ([C266](../tom_s3_spinor_toy/docs/PARENT_CLAIMS_2_11_AUDIT_2026-11-28.md)): the tests of claims 2 to 9 do not support their readings; the exact value
> of claim 10 is not reproduced (its negative reading is not contradicted); claim 11 has no script. Claim 24
> (phase 4C, "N-DEPENDENT") and claim 25 (phase 4D, "3/3 DISTINCT") are not supported either
> ([registry](../CLAIMS_REGISTRY.md), status history): their statistic changes with the width of each
> spectrum, the script of claim 25 compares no two samples of one geometry, and the result files named for
> both are in no commit. None of this shows that the geometries cannot be told apart.
>
> Also superseded below: "REPRODUCED" for the phase 4A scripts (claims 7 and 9 are not reproducible, the
> result files of claims 2, 3, 5 and 6 are in no commit), the "verified phase diagram", the phase diagram,
> flat-vs-curved, curved-vs-curved, hard-negative and cross-geometry lines under "Key Results", "VERIFIED"
> and "3/3 DISTINCT" for phase 4D, "VERIFIED" for phase 4C, and "all deterministic".


**Current Status:** `PAPER_COMPLETE / REPRODUCIBILITY_LOCK_PENDING`

**Preprint:** `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md`
**Claims Registry:** `CLAIMS_REGISTRY.md`
**Reproducibility Manifest:** `REPRODUCE.md` (this repo root)

---

## What is GeoSpectra?

GeoSpectra is a falsification-first computational benchmark for testing when compact product geometries remain spectrally recoverable under finite resolution and disorder.

The current preprint reports a verified phase diagram of geometry recoverability across analytic, finite-lattice, cross-geometry, disorder, ML-OOD, hard-negative, and physics-rescue protocols.

**This repository does not** claim to derive the Standard Model, prove physical compactification, or validate quantum gravity. It provides a reproducible spectral-geometry benchmark with explicit claims governance.

---

## Quick Start

```bash
git clone https://github.com/sergeeey/N-7-GeoSpectra-Lab.git
cd N-7-GeoSpectra-Lab
pip install numpy scipy scikit-learn

# Core results (3 commands, all deterministic except Phase 4B)
python experiments/hard_negatives_suite.py          # 3/4 PASS
python experiments/physics_rescue_track.py          # 4/4 KILLS
python experiments/phase4d_cross_geometry.py        # 3/3 DISTINCT
```

---

## Experiment Index

| Script | Phase | Runtime | Status |
|--------|-------|---------|--------|
| `geometry_fingerprint_core.py` | 3 | 5s | REPRODUCED |
| `phase4a_ensemble_full.py` | 4A | 250s | REPRODUCED |
| `phase4a_ml_classifier_ood.py` | 4A | 120s | REPRODUCED |
| `phase4a_validation_minimal.py` | 4A | 120s | REPRODUCED |
| `phase4a_crucial_experiments.py` | 4A | 180s | REPRODUCED |
| `phase4b_phase_diagram.py` | 4B | 300s | **STRUCTURE VERIFIED** |
| `phase4c_t4_baseline.py` | 4C | 60s | VERIFIED |
| `phase4d_cross_geometry.py` | 4D | 30s | VERIFIED |
| `hard_negatives_suite.py` | Kill-tests | 60s | **VERIFIED-SYNTHETIC** |
| `physics_rescue_track.py` | No-go | 2s | **VERIFIED-DETERMINISTIC** |

---

## Key Results

- **Phase diagram:** 3 regimes (recoverable / degraded / erased)
- **Flat-vs-curved:** recoverable to W=30
- **Curved-vs-curved:** degrades at W=15-20, erases at W>=25
- **Hard negatives:** 3/4 PASS (no hallucination)
- **Physics rescue:** 4/4 KILLS (no-go confirmed for S³×S⁶)
- **Cross-geometry:** 3/3 DISTINCT

---

## Freeze Notice

```
PUBLICATION FREEZE: v0.4a-paper-complete
No new scientific claims until REPRODUCIBILITY_LOCK.
Bug fixes and documentation OK.
```

**Next milestones:** REPRODUCIBILITY_LOCK → arXiv → GitHub release v1.0 → journal submission.

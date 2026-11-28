# Reproduce GeoSpectra v0.4a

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
> Also superseded below: "Deterministic (JSON identical)" (the solver is not repeatable); "35 cells" (the
> current phase 4B file has 36); "26 claims, 0 L3" and "L3 claims: 0" (claim 11 is L3); "JSON artifacts: 6"
> (two of the six are in no commit); "Verified subsets: 7"; and "Expected: `ALL_SUBSETS_VERIFIED`". The
> committed files cannot produce that output: run on 2026-11-28, `verify_artifacts.py` reports the phase 4C
> and 4D result files as missing and ends with `SOME ARTIFACTS MISSING OR INVALID`. It also expects keys that
> the phase 4D script does not write. It compares no values with committed ones: it checks that the listed
> files are present, that their listed top-level keys exist and are not empty, and the rows of the phase 4B
> file (phase names and count). The script itself no longer prints `ALL_SUBSETS_VERIFIED`, "L3 claims: 0" or a
> publication-freeze line: its success message says only that the listed files are present and pass the basic
> checks. The checks for empty values, phase names and row count and the non-zero exit code on failure date
> from a change of 2026-09-06, published together with this correction.


**Status:** `PUBLICATION_FREEZE / REPRODUCIBILITY_LOCK_PENDING`  
**Tag:** `v0.4a-paper-complete`  
**Paper:** `paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md`

---

## 1. Environment

```bash
python --version  # 3.10+
pip install -r requirements.txt
```

## 2. Run Core Experiments

Deterministic (JSON identical):

```bash
python experiments/hard_negatives_suite.py           # 3/4 PASS
python experiments/physics_rescue_track.py           # 4/4 KILLS
python experiments/phase4d_cross_geometry.py         # 3/3 DISTINCT
python experiments/phase4c_t4_baseline.py            # N-DEPENDENT
```

Structure-verified (stochastic numerical):

```bash
python experiments/phase4b_phase_diagram.py          # 35 cells, 3 regimes
```

## 3. Verify Artifacts

```bash
python experiments/verify_artifacts.py
```

Expected: `ALL_SUBSETS_VERIFIED`

## 4. Check Registry

```bash
cat CLAIMS_REGISTRY.md  # 26 claims, 0 L3
```

## 5. Read Paper

```bash
cat paper/WHEN_GEOMETRY_BECOMES_UNRECOVERABLE.md
```

---

## Expected Status

```
PAPER_COMPLETE: yes
PUBLICATION_READY: almost
PEER_REVIEW_READY: after reproducibility lock
L3 claims: 0
Scripts: 11
JSON artifacts: 6
Verified subsets: 7
```

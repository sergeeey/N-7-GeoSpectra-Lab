"""Checks written after the stage A data (exploratory, outside the frozen protocol).

1. Half-points recomputed from the saved fingerprints with separate distance, AUC and interpolation code.
2. Per-graph discrepancy from the exact spectrum in z-scored shape, as D_shape sees it, and the share of
   the common offset in the raw discrepancy.
3. The two-point extrapolation of the study against the interval of the reference half-point.
Usage: python recheck_stage_a.py   (reads data/validation_1156 and analysis_validation_1156.json)
"""

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODELS = ["M3", "M1", "m1", "M2e", "K20", "K40", "K60", "K120", "Wa2", "Wa"]
GRID = np.array(
    [0.0, 2.799, 3.1349, 3.5111, 3.9324, 4.4043, 4.9328, 5.5247, 6.1877, 6.9302, 7.7618, 8.6932,
     9.7364, 10.9048, 12.2134, 13.679, 15.3205]
)  # fmt: skip
NEAR = 7  # w = 5.5247, the grid point nearest the reference half-point
EXTRAPOLATION = 5.419408  # r9_common.STAGE3[1156]["pl_w50"]


def shape(v: np.ndarray) -> np.ndarray:
    return (v - v.mean(-1, keepdims=True)) / v.std(-1, keepdims=True)


def auc(pos: np.ndarray, neg: np.ndarray) -> float:
    return float((pos[:, None] > neg[None, :]).mean() + 0.5 * (pos[:, None] == neg[None, :]).mean())


def main() -> None:
    official = json.loads((HERE / "analysis_validation_1156.json").read_text())["results"][0]
    dist, graphs = {}, []
    for kind in ("between", "sameA", "sameB"):
        rows = []
        for path in sorted((HERE / "data" / "validation_1156").glob(f"{kind}_*.npz")):
            z = np.load(path)
            rows.append(np.abs(shape(z["fp0"]) - shape(z["fp1"])).mean(-1))
            graphs += [z["fp0"], z["fp1"]]
        dist[kind] = np.array(rows)
    same = np.concatenate([dist["sameA"], dist["sameB"]])
    out: dict = {"pairs_per_kind": {k: len(v) for k, v in dist.items()}, "label": "exploratory"}
    half = {}
    for i, name in enumerate(MODELS):
        curve = [auc(dist["between"][:, i, w], same[:, i, w]) for w in range(len(GRID))]
        target = 0.5 + 0.5 * (curve[0] - 0.5)
        j = next(k for k in range(1, len(GRID)) if curve[k] <= target)
        f = (curve[j - 1] - target) / (curve[j - 1] - curve[j])
        half[name] = float(GRID[j - 1] ** (1 - f) * GRID[j] ** f)
    out["w50"] = half
    out["largest_relative_difference_from_the_analysis"] = max(
        abs(half[m] / official["w50_bounds"][m][0] - 1) for m in MODELS
    )
    fp = np.array(graphs)  # (graphs, models, grid, 10)
    exact, clean = fp[:, 0, NEAR], fp[:, 0, 0]
    raw_shift = np.linalg.norm(exact - clean, axis=-1)
    shape_shift = np.abs(shape(exact) - shape(clean)).mean(-1)
    rows = {}
    for i, name in enumerate(MODELS[1:], start=1):
        diff = fp[:, i, NEAR] - exact
        offset = diff.mean(-1)
        rows[name] = {
            "raw_over_noise_shift": float(np.median(np.linalg.norm(diff, axis=-1) / raw_shift)),
            "offset_share_of_raw_discrepancy": float(
                np.median(np.abs(offset) * np.sqrt(10) / np.linalg.norm(diff, axis=-1))
            ),
            "shape_over_noise_shape_change": [
                float(x)
                for x in np.percentile(
                    np.abs(shape(fp[:, i, NEAR]) - shape(exact)).mean(-1) / shape_shift,
                    [50, 10, 90],
                )
            ],
        }
    out["per_graph_at_w_5.52"] = rows
    out["noise_shape_change_D_median"] = float(np.median(shape_shift))
    low, high = official["w50_bounds"]["M3"][2:]
    ref = official["w50_bounds"]["M3"][0]
    out["extrapolation_error"] = {
        "point": EXTRAPOLATION / ref - 1,
        "interval_from_the_reference_only": [EXTRAPOLATION / high - 1, EXTRAPOLATION / low - 1],
    }
    text = json.dumps(out, indent=1)
    (HERE / "recheck_stage_a.json").write_text(text)
    print(text)


if __name__ == "__main__":
    main()

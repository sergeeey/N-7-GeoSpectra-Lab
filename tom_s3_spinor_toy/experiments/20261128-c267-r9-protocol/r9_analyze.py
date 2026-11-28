"""C267 v3 analysis: checks, metrics and the ordered outcome table of claim.md. No free choice.

Usage: python r9_analyze.py calibration 576 | python r9_analyze.py validation 1156 [2304]
Calibration reports only pipeline checks, interval half-widths and the required numbers of pairs.
A half-point that is not reached inside the grid is kept as a bound, never dropped.
"""

import json
import sys

# r9_common limits the linear algebra to one thread, so it must be imported before numpy
import r9_common as c  # isort: skip
import numpy as np

BOOT = 2000
HALF_WIDTH_MAX = 0.125  # of w50 of the reference
TOL = 0.10  # agreement tolerance on the relative error of w50
CENSOR_MAX = 0.025  # largest share of bootstrap replicates in which the reference may be censored
CALIBRATION_HW_MAX = 0.07  # projected half-width of a coupled model's error


def w50_bounds(grid: list[float], aucs: list[float]) -> tuple[float, float]:
    """Interval that contains the half-point: a single value, or a one-sided bound when censored."""
    value, censored = c.w50(grid, aucs)
    if not np.isfinite(value):  # the clean curve is below 0.8: nothing is known
        return 0.0, np.inf
    if not censored:
        return value, value
    if value >= grid[-1]:  # never crossed inside the grid
        return float(grid[-1]), np.inf
    return 0.0, float(grid[1])  # crossed before the first noisy point


def error_bounds(
    model: np.ndarray, reference: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Lowest and highest e = w50_model / w50_reference - 1 compatible with the bounds (..., 2)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        low = model[..., 0] / reference[..., 1] - 1
        high = model[..., 1] / reference[..., 0] - 1
    return np.nan_to_num(low, nan=-1.0, posinf=np.inf), np.nan_to_num(
        high, nan=np.inf, posinf=np.inf
    )


def interval(low: np.ndarray, high: np.ndarray) -> list[float]:
    """95% interval: lower percentile of the lowest values, upper percentile of the highest."""
    return [
        float(np.percentile(low, 2.5, method="lower")),
        float(np.percentile(high, 97.5, method="higher")),
    ]


def status(error_ci: list[float]) -> str:
    """R = reproduces, N = does not reproduce, U = undetermined."""
    lo, hi = error_ci
    if lo >= -TOL and hi <= TOL:
        return "R"
    if lo > TOL or hi < -TOL:
        return "N"
    return "U"


def load(role: str, N: int, digest: str) -> dict:
    n = c.pairs_for(N, role, digest)
    folder = c.HERE / "data" / f"{role}_{N}"
    dist, hashes, sizes = {}, [], []
    for kind in c.KINDS:
        rows = []
        for idx in range(n):
            z = np.load(folder / f"{kind}_{idx:03d}.npz")
            if str(z["manifest"]) != digest:
                raise SystemExit("a data file was produced under another manifest")
            if int(z["pairs"]) != n:
                raise SystemExit("a data file was produced for another number of pairs")
            rows.append(c.distance(z["fp0"], z["fp1"]))  # (models, w)
            hashes += [str(z["pts_hash0"]), str(z["pts_hash1"])]
            hashes += [str(z["u_hash0"]), str(z["u_hash1"])]
            sizes += [z["sizes0"], z["sizes1"]]
        dist[kind] = np.array(rows)  # (pairs, models, w)
    return {"dist": dist, "hashes": hashes, "n": n, "sizes": np.array(sizes)}


def curve(dist: dict, pick: dict, im: int) -> list[float]:
    neg = np.concatenate(
        [dist["sameA"][pick["sameA"], im], dist["sameB"][pick["sameB"], im]]
    )
    pos = dist["between"][pick["between"], im]
    return [c.auc(pos[:, iw], neg[:, iw]) for iw in range(pos.shape[1])]


def analyse(role: str, N: int, digest: str) -> dict:
    data = load(role, N, digest)
    dist, n, grid = data["dist"], data["n"], c.GRIDS[N]
    full = {k: np.arange(n) for k in c.KINDS}
    point = {m: w50_bounds(grid, curve(dist, full, i)) for i, m in enumerate(c.MODELS)}
    rng = np.random.default_rng(267_000 + N)
    boot = {m: np.zeros((BOOT, 2)) for m in c.MODELS}
    for b in range(BOOT):
        pick = {k: rng.integers(0, n, n) for k in c.KINDS}  # joint across models and w
        for i, m in enumerate(c.MODELS):
            boot[m][b] = w50_bounds(grid, curve(dist, pick, i))
    ref = boot["M3"]
    ref_censored = float(np.mean(ref[:, 0] != ref[:, 1]))
    ref_ci = interval(ref[:, 0], ref[:, 1])
    ref_point = point["M3"]
    half_width = (
        (ref_ci[1] - ref_ci[0]) / 2 / ref_point[0] if ref_point[0] > 0 else np.inf
    )

    i3 = c.MODELS.index("M3")
    half = dist["sameA"][:, i3]
    offsets = [
        abs(c.auc(half[0::2, iw], half[1::2, iw]) - 0.5) for iw in range(len(grid))
    ]
    m = (
        n // 2
    )  # 2.5 standard errors of an AUC between two groups of m values with no difference
    limit = 2.5 * float(np.sqrt((2 * m + 1) / (12 * m * m)))
    checks = {
        "all_clouds_and_noise_distinct": len(set(data["hashes"]))
        == len(data["hashes"]),
        "same_class_split_median_offset": float(np.median(offsets)),
        "same_class_split_limit": limit,
        "half_width_M3": float(half_width),
        "reference_censored_share": ref_censored,
        "reference_point_censored": bool(ref_point[0] != ref_point[1]),
        "censored_share": {
            k: float(np.mean(v[:, 0] != v[:, 1])) for k, v in boot.items()
        },
    }
    checks["pipeline_ok"] = bool(
        checks["all_clouds_and_noise_distinct"]
        and checks["same_class_split_median_offset"] <= limit
    )
    checks["informative"] = bool(
        not checks["reference_point_censored"]
        and ref_censored <= CENSOR_MAX
        and half_width <= HALF_WIDTH_MAX
    )
    models = [k for k in c.MODELS if k != "M3"]
    err_ci = {k: interval(*error_bounds(boot[k], ref)) for k in models}
    out: dict = {"N": N, "pairs_per_kind": n, "checks": checks}
    if role == "calibration":
        widths = {k: (v[1] - v[0]) / 2 for k, v in err_ci.items()}
        projected = {
            str(size): {
                k: float(w * np.sqrt(n / c.PAIRS_PLANNED[size]))
                for k, w in widths.items()
            }
            for size in (1156, 2304)
        }
        required, met = {}, {}
        for size, row in projected.items():
            planned = c.PAIRS_PLANNED[int(size)]
            cap = c.PAIRS_CAP_FACTOR * planned
            worst = max(row[k] if np.isfinite(row[k]) else np.inf for k in c.COUPLED)
            needed = np.inf
            if np.isfinite(worst):
                needed = 10 * np.ceil(planned * (worst / CALIBRATION_HW_MAX) ** 2 / 10)
            required[size] = int(min(cap, max(planned, needed)))
            met[size] = bool(needed <= cap)
        out["error_half_width_at_576"] = widths
        out["projected_half_width"] = projected
        out["pairs_required"] = required
        out["precision_target_met_within_cap"] = met
        return out
    stage3 = c.STAGE3[N]
    err = {
        k: [float(x) for x in error_bounds(np.array(point[k]), np.array(ref_point))]
        for k in models
    }
    ratio = ref_point[0] / stage3["observed_w50"]
    overlap = (
        ref_ci[0] <= stage3["observed_ci"][1] and stage3["observed_ci"][0] <= ref_ci[1]
    )
    pl = stage3["pl_w50"] / np.where(ref > 0, ref, np.nan) - 1  # (BOOT, 2)
    gain = {}
    for k in c.COUPLED:
        lo, hi = error_bounds(boot[k], ref)
        worst_abs = np.maximum(np.abs(lo), np.abs(hi))
        best_gain = np.nan_to_num(
            np.nanmin(np.abs(pl), axis=1) - worst_abs, nan=-np.inf
        )
        bound = float(np.percentile(best_gain, 2.5, method="lower"))
        gain[k] = {"lower_bound": bound, "better_than_extrapolation": bool(bound > 0)}
    near = int(np.argmin(np.abs(np.array(grid) - ref_point[0])))
    out.update(
        {
            "w50_bounds": {
                k: [*point[k], *interval(boot[k][:, 0], boot[k][:, 1])]
                for k in c.MODELS
            },
            "error": {k: [err[k], err_ci[k]] for k in models},
            "status": {k: status(err_ci[k]) for k in models},
            "replicates_stage3": bool(0.875 <= ratio <= 1.143 or overlap),
            "extrapolation_error": float(stage3["pl_w50"] / ref_point[0] - 1),
            "gain_over_extrapolation": gain,
            "block_sizes_near_half_point": {
                "w": grid[near],
                "median_M2e_Wa2_Wa": np.median(data["sizes"][:, near], axis=0).tolist(),
            },
        }
    )
    return out


def size_reading(a: dict, b: dict) -> str:
    """Does the number of modes needed grow from N = 1156 (a) to N = 2304 (b)?"""
    for i, k in enumerate(c.FIXED):
        flips = a["status"][k] == "R" and b["status"][k] == "N"
        if flips and any(b["status"][j] == "R" for j in c.FIXED[i + 1 :]):
            return f"growth shown: {k} reproduces at 1156, not at 2304, a larger fixed block does"
    for i, k in enumerate(c.FIXED):
        if (
            a["status"][k] == "R"
            and b["status"][k] == "R"
            and all(r["status"][j] == "N" for r in (a, b) for j in c.FIXED[:i])
        ):
            return f"same smallest fixed block at both sizes: {k}"
    return "growth of the needed number undetermined"


def verdict(results: list[dict]) -> tuple[str, bool]:
    """Ordered outcome table of claim.md; the first matching row wins. Returns (text, gate open)."""
    where = ", ".join(f"N={r['N']}" for r in results)
    both = [r["N"] for r in results] == [1156, 2304]
    scope = "both sizes" if both else where + " only (gate result, not a verdict)"
    if not all(r["checks"]["pipeline_ok"] for r in results):
        return f"O0 pipeline check failed: no reading [{scope}]", False
    if not all(r["checks"]["informative"] for r in results):
        return f"O1 uninformative [{scope}]", False
    if not all(r["replicates_stage3"] for r in results):
        return f"O2 reference does not replicate stage 3: investigate [{scope}]", False
    # error["m1"] = [[low, high] of the point, [low, high] of the interval]
    if any(r["status"]["m1"] != "N" or r["error"]["m1"][1][0] <= TOL for r in results):
        return f"O3 m1 is not shown to fail upward: nothing to explain [{scope}]", False
    diagonal = [r["status"]["M1"] for r in results]
    if all(s == "R" for s in diagonal):
        return f"O4 the diagonal part suffices at this design [{scope}]", False
    if "N" not in diagonal:
        return (
            f"O5 the diagonal part is not shown to fail: no discrimination [{scope}]",
            True,
        )
    passing = [k for k in c.COUPLED if all(r["status"][k] == "R" for r in results)]
    if passing:
        text = f"O6 coupling suffices; blocks that reproduce: {', '.join(passing)}"
        if both:
            text += "; " + size_reading(*results)
            if any(
                all(r["status"][k] == "N" for k in c.FIXED)
                and any(r["status"][w] == "R" for w in c.WINDOWS)
                for r in results
            ):
                text += "; at a size every fixed block up to 120 fails while an energy window does not"
        return f"{text} [{scope}]", True
    if any(all(r["status"][k] == "N" for k in c.COUPLED) for r in results):
        return f"O7 no tested block reproduces at a size [{scope}]", False
    return (
        f"O8 no block is shown to reproduce at every size: undetermined [{scope}]",
        False,
    )


def run(role: str, sizes: list[int]) -> dict:
    digest = c.verify_manifest()
    if (role, sizes) not in (
        ("calibration", [576]),
        ("validation", [1156]),
        ("validation", [1156, 2304]),
    ):
        raise SystemExit(
            "use: calibration 576, or validation 1156, or validation 1156 2304"
        )
    for N in sizes:
        reason = c.lock_reason(N, role, digest)
        if reason:
            raise SystemExit(reason)
    results = [analyse(role, N, digest) for N in sizes]
    out: dict = {"manifest": digest, "results": results}
    if role == "validation":
        out["verdict"], out["gate_open"] = verdict(results)
        if len(results) == 2:
            a, b = results
            out["error_change_1156_to_2304"] = {
                k: b["error"][k][0][0] - a["error"][k][0][0] for k in a["error"]
            }
    text = json.dumps(out, indent=1, default=float)
    (c.HERE / f"analysis_{role}_{'_'.join(map(str, sizes))}.json").write_text(text)
    return out


if __name__ == "__main__":
    print(
        json.dumps(
            run(sys.argv[1], [int(x) for x in sys.argv[2:]]), indent=1, default=float
        )
    )

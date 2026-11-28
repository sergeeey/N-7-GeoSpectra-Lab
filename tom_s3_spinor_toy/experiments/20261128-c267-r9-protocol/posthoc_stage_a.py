"""C267 stage A, exploratory additions requested by the owner. NOT part of the frozen protocol.

Written before any calibration or validation data existed. Nothing here changes the official statuses or
verdict of r9_analyze.py. It reads the saved stage A files and, for run times only, builds graphs of the
check seed block. Usage: python posthoc_stage_a.py accuracy | python posthoc_stage_a.py timing
"""

import json
import sys
import time
from functools import partial

# r9_common limits the linear algebra to one thread, so it must be imported before numpy
import r9_common as c  # isort: skip
import numpy as np
import r9_analyze as ra

N = 1156
LEVELS = (0.25, 0.5, 0.75)  # fraction of AUC(0) - 0.5 that remains at the crossing; 0.5 is official


def crossing(grid, aucs, level: float) -> float:
    target = 0.5 + level * (aucs[0] - 0.5)
    for i in range(1, len(grid)):
        if aucs[i] <= target:
            if i == 1:
                return float("nan")
            f = (aucs[i - 1] - target) / max(aucs[i - 1] - aucs[i], 1e-12)
            lo, hi = np.log(grid[i - 1]), np.log(grid[i])
            return float(np.exp(lo + f * (hi - lo)))
    return float("nan")


def errors(dist, pick, grid, level=0.5) -> dict:
    value = {m: crossing(grid, ra.curve(dist, pick, i), level) for i, m in enumerate(c.MODELS)}
    return {m: value[m] / value["M3"] - 1 for m in c.MODELS if m != "M3"}


def accuracy() -> dict:
    digest = c.verify_manifest()
    data = ra.load("validation", N, digest)
    dist, n, grid = data["dist"], data["n"], c.GRIDS[N]
    full = {k: np.arange(n) for k in c.KINDS}
    out: dict = {"manifest": digest, "pairs_per_kind": n, "label": "exploratory"}
    out["error_by_level"] = {str(level): errors(dist, full, grid, level) for level in LEVELS}
    out["error_on_halves"] = {
        name: errors(dist, {k: np.arange(start, n, 2) for k in c.KINDS}, grid)
        for name, start in (("even_pairs", 0), ("odd_pairs", 1))
    }
    rng = np.random.default_rng(31_415)  # not the seed of the official bootstrap
    boot = []
    for _ in range(ra.BOOT):
        pick = {k: rng.integers(0, n, n) for k in c.KINDS}
        boot.append(errors(dist, pick, grid))
    table = {m: np.array([b[m] for b in boot]) for m in boot[0]}
    out["second_bootstrap"] = {
        m: {
            "interval": np.nanpercentile(v, [2.5, 97.5]).tolist(),
            "undefined_share": float(np.mean(~np.isfinite(v))),
        }
        for m, v in table.items()
    }
    out["abs_error_reduction_over_diagonal"] = {}
    for m in c.COUPLED:
        gain = np.abs(table["M1"]) - np.abs(table[m])
        point = abs(out["error_by_level"]["0.5"]["M1"]) - abs(out["error_by_level"]["0.5"][m])
        out["abs_error_reduction_over_diagonal"][m] = {
            "point": float(point),
            "interval": np.nanpercentile(gain, [2.5, 97.5]).tolist(),
            "defined_share": float(np.mean(np.isfinite(gain))),
        }
    # graph by graph: distance of a model's fingerprint from the exact one, relative to the noise shift
    official = c.w50(grid, ra.curve(dist, full, 0))[0]
    near = int(np.argmin(np.abs(np.array(grid) - official)))
    rows = {m: [] for m in c.MODELS if m != "M3"}
    folder = c.HERE / "data" / f"validation_{N}"
    for path in sorted(folder.glob("*.npz")):
        z = np.load(path)
        for side in (0, 1):
            fp = z[f"fp{side}"]
            shift = np.linalg.norm(fp[0, near] - fp[0, 0])
            for i, m in enumerate(c.MODELS):
                if m != "M3":
                    rows[m].append(np.linalg.norm(fp[i, near] - fp[0, near]) / shift)
    out["per_graph_discrepancy_over_noise_shift"] = {
        "w": grid[near],
        "median_p10_p90": {m: np.percentile(v, [50, 10, 90]).tolist() for m, v in rows.items()},
    }
    out["median_block_size_by_w_M2e_Wa2_Wa"] = {
        str(w): np.median(data["sizes"][:, i], axis=0).tolist() for i, w in enumerate(grid)
    }
    return out


def timing() -> dict:
    grid, sref = c.GRIDS[N], c.lib2.s_ref(N, c.K)
    stages: dict = {}

    def clock(name, fn):
        start = time.perf_counter()
        value = fn()
        stages.setdefault(name, []).append(time.perf_counter() - start)
        return value

    def block(ev, V, U, a, size):
        q = V[:, :size]
        return np.linalg.eigvalsh(np.diag(ev[:size]) + a * (q.T @ (U[:, None] * q)))

    def diagonal(ev, V, U, a, size):
        return np.sort(ev[:size] + a * (U @ V[:, :size] ** 2))

    for idx in range(3):
        _, _, L, U, _ = c.sample_graph(c.SEEDS["checks"], N, "between", idx, 0)
        ev, V = clock("clean_eigendecomposition", partial(np.linalg.eigh, L))
        n0 = c.lib.n_zero(ev)
        low = n0 + c.FP
        iprbar = float(np.mean(len(U) * np.sum(V[:, n0:low] ** 4, axis=0)))
        for w in grid[1:]:
            a = w * sref
            clock("M3_exact_per_graph", partial(c.true_spectrum, L, U, a, n0))
            sizes = {m: max(low, int(m[1:])) for m in c.FIXED}
            sizes["Wa2"] = max(low, int(np.sum(ev <= a / 2)))
            sizes["Wa"] = max(low, int(np.sum(ev <= a)))
            sig = a * np.sqrt(iprbar / (3.0 * len(U)))
            sizes["M2e"] = max(low, int(np.sum(ev <= ev[low - 1] + 2.0 * sig)))
            for m, size in sizes.items():
                clock(m, partial(block, ev, V, U, a, size))
            clock("M1", partial(diagonal, ev, V, U, a, sizes["Wa"]))
    per_graph = {k: float(np.sum(v) / 3) for k, v in stages.items()}
    return {
        "label": "exploratory",
        "N": N,
        "graphs_timed": 3,
        "noise_levels": len(grid) - 1,
        "seconds_per_graph_for_the_whole_grid": per_graph,
        "note": "every block model and M1 also need the clean eigendecomposition of the same graph",
    }


if __name__ == "__main__":
    mode = sys.argv[1]
    result = accuracy() if mode == "accuracy" else timing()
    (c.HERE / f"posthoc_{mode}_1156.json").write_text(json.dumps(result, indent=1, default=float))
    print(json.dumps(result, indent=1, default=float))

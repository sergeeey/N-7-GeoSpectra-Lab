"""C267 v3 sanity checks. Not data: no verdict uses these graphs or the synthetic files.

Usage: python r9_checks.py            code identities, ordering, scale, repeatability (N = 144, 289),
                                      outcome-table rows and an end-to-end run on synthetic files
       python r9_checks.py --timing   one graph at N = 1156 and one at N = 2304, run time only
Writes checks.json or timing.json. Run twice after freezing: the second run compares its hash with the
first, and generation is locked until that comparison has passed for the frozen manifest.
"""

import contextlib
import io
import json
import sys
import tempfile
import time
from pathlib import Path

# r9_common limits the linear algebra to one thread, so it must be imported before numpy
import r9_common as c  # isort: skip
import numpy as np
import r9_analyze
import r9_run
from r9_analyze import error_bounds, interval, status, verdict, w50_bounds
from scipy.linalg import eigh as scipy_eigh
from threadpoolctl import threadpool_info


def table_cases() -> dict:
    """Each row and clause of the outcome table is reachable, on constructed inputs."""

    def result(N, m1="N", diag="N", coupled="R", err=0.5, **over):
        st = {"m1": m1, "M1": diag, **{k: coupled for k in c.COUPLED}, **over}
        return {
            "N": N,
            "checks": {"pipeline_ok": True, "informative": True},
            "replicates_stage3": True,
            "status": st,
            "error": {"m1": [[err, err], [err, err + 0.1]]},
        }

    def row(**kw):
        return verdict([result(1156, **kw), result(2304, **kw)])[0][:2]

    bad = result(1156)
    bad["checks"] = {"pipeline_ok": False, "informative": True}
    vague = result(1156)
    vague["checks"] = {"pipeline_ok": True, "informative": False}
    other = result(1156)
    other["replicates_stage3"] = False
    grow = verdict([result(1156, K20="R"), result(2304, K20="N")])[0]
    same = verdict([result(1156, K20="N"), result(2304, K20="N")])[0]
    vals = {k: "N" for k in c.FIXED}
    window = verdict([result(1156), result(2304, **vals)])[0]
    return {
        "O0": verdict([bad])[0][:2] == "O0",
        "O1": verdict([vague])[0][:2] == "O1",
        "O2": verdict([other])[0][:2] == "O2",
        "O3": row(m1="U") == "O3" and row(err=-0.5) == "O3",
        "O4": row(diag="R") == "O4",
        "O5": row(diag="U") == "O5",
        "O6": row() == "O6",
        "O7": row(coupled="N") == "O7",
        "O8": row(coupled="U") == "O8",
        "growth": "growth shown" in grow,
        "same_smallest": "same smallest fixed block at both sizes: K40" in same,
        "window_clause": "an energy window does not" in window,
        "status": [status([-0.05, 0.05]), status([0.11, 0.2]), status([0.05, 0.15])]
        == ["R", "N", "U"],
    }


def censoring_cases() -> dict:
    grid = [0.0, 1.0, 2.0, 4.0]
    never = w50_bounds(grid, [1.0, 1.0, 0.99, 0.98])
    early = w50_bounds(grid, [1.0, 0.5, 0.5, 0.5])
    ref = np.tile([2.0, 2.0], (100, 1))
    high = np.tile(never, (100, 1))
    mixed = np.tile([2.1, 2.1], (100, 1))
    mixed[:5] = never  # five percent of replicates never cross
    return {
        "never_crosses_is_lower_bound": never == (4.0, np.inf),
        "early_crossing_is_upper_bound": early == (0.0, 1.0),
        "right_censored_model_is_N": status(interval(*error_bounds(high, ref))) == "N",
        "censored_tail_is_kept": status(interval(*error_bounds(mixed, ref))) == "U",
        "censored_reference_widens": interval(*error_bounds(ref, high))[0] == -1.0,
    }


def end_to_end() -> dict:
    """Runner, locks and analysis on synthetic files in a temporary folder (no graph is built)."""
    keep = (c.HERE, c.verify_manifest, c.PAIRS_PLANNED, c.sample_graph, c.graph_fingerprints,
            c.STAGE3, r9_analyze.BOOT, sys.argv)  # fmt: skip
    rng = np.random.default_rng(1)
    base = {
        "A": np.r_[1, 1, 3, 3, 3, 3, 4, 4, 4, 4],
        "B": np.r_[2, 2, 2, 2, 2, 2, 4, 4, 4, 4],
    }
    factor = {"M1": 0.4, "m1": 0.4, "M2e": 0.0}  # others carry the reference noise
    serial = [0]

    def fake_graph(block, N, kind, idx, side):
        geom = {"between": ("A", "B"), "sameA": ("A", "A"), "sameB": ("B", "B")}[kind][
            side
        ]
        serial[0] += 1
        tag = np.array([block, N, serial[0]], dtype=float)
        return geom, tag, geom, -tag, None

    def fake_fingerprints(L, U, G, grid, sref):
        noise = rng.standard_normal((len(grid), c.FP))
        w = np.array(grid)[:, None]
        fp = np.array(
            [
                base[L] + factor.get(m, 1.0) * 0.11 * w * noise + 1e-6 * noise
                for m in c.MODELS
            ]
        )
        return {"fp": fp, "sizes": np.ones((len(grid), 3), int), "n0": 1}

    def runner(N, role) -> str:
        sys.argv = ["r9_run.py", str(N), role]
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                r9_run.main()
        except SystemExit as stop:
            return str(stop)
        return "ran"

    res: dict = {}
    try:
        with tempfile.TemporaryDirectory() as tmp:
            c.HERE = Path(tmp)
            c.verify_manifest = lambda: "smoke"
            c.PAIRS_PLANNED = {576: 40, 1156: 150, 2304: 150}
            c.sample_graph, c.graph_fingerprints = fake_graph, fake_fingerprints
            c.STAGE3 = {
                N: {"observed_w50": 1.0, "observed_ci": (0.0, 1e9), "pl_w50": 5.0}
                for N in (1156, 2304)
            }
            r9_analyze.BOOT = 200
            res["refused_without_review"] = runner(576, "calibration").startswith(
                "locked"
            )
            (c.HERE / "REVIEW_PASSED.txt").write_text("FAIL smoke\n")
            res["a_fail_line_does_not_unlock"] = runner(576, "calibration").startswith(
                "locked"
            )
            (c.HERE / "REVIEW_PASSED.txt").write_text("PASS smoke\n")
            res["refused_without_checks"] = "instrument" in runner(576, "calibration")
            sanity = {
                "passed": True,
                "matches_previous_process": True,
                "manifest": "smoke",
            }
            (c.HERE / "checks.json").write_text(json.dumps(sanity))
            res["refused_before_calibration"] = "calibration" in runner(
                1156, "validation"
            )
            res["calibration_ran"] = runner(576, "calibration") == "ran"
            cal = r9_analyze.run("calibration", [576])["results"][0]
            res["calibration_reports_no_status"] = (
                "status" not in cal and "error" not in cal
            )
            res["stage_a_ran"] = runner(1156, "validation") == "ran"
            res["stage_b_refused_before_analysis"] = "stage B" in runner(
                2304, "validation"
            )
            a = r9_analyze.run("validation", [1156])
            st = a["results"][0]["status"]
            res["synthetic_statuses"] = [st[k] for k in ("m1", "M1", "M2e", "K20", "Wa")] == [
                "N", "N", "N", "R", "R",
            ]  # fmt: skip
            res["synthetic_verdict"] = (
                a["verdict"].startswith("O6") and a["gate_open"] is True
            )
            res["stage_b_refused_without_approval"] = "approval" in runner(
                2304, "validation"
            )
            (c.HERE / "STAGE_B_APPROVED.txt").write_text("APPROVED smoke\n")
            res["stage_b_ran"] = runner(2304, "validation") == "ran"
            both = r9_analyze.run("validation", [1156, 2304])
            res["both_sizes_report"] = "error_change_1156_to_2304" in both
            cal_path = c.HERE / "analysis_calibration_576.json"
            changed = json.loads(cal_path.read_text())
            changed["results"][0]["pairs_required"]["1156"] += 10
            cal_path.write_text(json.dumps(changed))
            try:
                r9_analyze.run("validation", [1156])
                res["changed_pair_number_refused"] = False
            except SystemExit:
                res["changed_pair_number_refused"] = True
            changed["manifest"] = "other"
            cal_path.write_text(json.dumps(changed))
            res["other_manifest_calibration_refused"] = "manifest" in runner(
                1156, "validation"
            )
    finally:
        (c.HERE, c.verify_manifest, c.PAIRS_PLANNED, c.sample_graph, c.graph_fingerprints,
         c.STAGE3, r9_analyze.BOOT, sys.argv) = keep  # fmt: skip
    return res


def checks() -> dict:
    out: dict = {"bitwise_repeat": []}
    block = c.SEEDS["checks"]
    names = ("full_block_equals_M3", "solver_agreement", "ordering_violation")
    worst = dict.fromkeys((*names, "scale_distance", "scale_operator"), 0.0)

    def keep(name, value):
        worst[name] = max(worst[name], float(value))

    nested = (("K20", "K40"), ("K40", "K60"), ("K60", "K120"), ("Wa2", "Wa"))
    for N in (144, 289):
        grid, sref = c.GRIDS[576], c.lib2.s_ref(N, c.K)
        for idx in range(3):
            fps = []
            for side in (0, 1):
                _, _, L, U, G = c.sample_graph(block, N, "between", idx, side)
                ev, V = np.linalg.eigh(L)
                n0 = c.lib.n_zero(ev)
                P = V.T @ (U[:, None] * V)
                for w in (grid[1], grid[-1]):
                    a = w * sref
                    t = c.true_spectrum(L, U, a, n0)
                    full = np.linalg.eigvalsh(np.diag(ev) + a * P)[n0 : n0 + c.FP]
                    keep("full_block_equals_M3", np.max(np.abs(full - t)))
                    other = scipy_eigh(
                        L + np.diag(a * U), driver="evr", eigvals_only=True
                    )
                    keep("solver_agreement", np.max(np.abs(other[n0 : n0 + c.FP] - t)))
                g = c.graph_fingerprints(L, U, G, grid, sref)
                m = {name: g["fp"][i] for i, name in enumerate(c.MODELS)}
                # nested subspaces: exact <= larger block <= smaller block, level by level
                for small, large in nested:
                    keep("ordering_violation", np.max(m[large] - m[small]))
                    keep("ordering_violation", np.max(m["M3"] - m[large]))
                again = c.graph_fingerprints(L, U, G, grid, sref)
                out["bitwise_repeat"].append(bool(np.array_equal(again["fp"], g["fp"])))
                fps.append(g["fp"])
            d = c.distance(fps[0], fps[1])
            for scale in (1e-3, 10.0):
                scaled = c.distance(scale * fps[0], scale * fps[1])
                keep("scale_distance", np.max(np.abs(scaled - d)))
            _, _, L, U, _ = c.sample_graph(block, N, "between", idx, 0)
            a = grid[5] * sref
            lhs = np.linalg.eigvalsh(7.0 * L + np.diag(7.0 * a * U))
            rhs = 7.0 * np.linalg.eigvalsh(L + np.diag(a * U))
            keep("scale_operator", np.max(np.abs(lhs - rhs)))
    _, _, L, U, G = c.sample_graph(block, 289, "sameA", 0, 0)
    g = c.graph_fingerprints(L, U, G, c.GRIDS[576], c.lib2.s_ref(289, c.K))
    out["manifest"] = c.verify_manifest()
    out["process_hash"] = c.sha(g["fp"])
    previous = c.HERE / "checks.json"
    old = json.loads(previous.read_text()) if previous.exists() else {}
    same_freeze = old.get("manifest") == out["manifest"]
    out["matches_previous_process"] = (
        old["process_hash"] == out["process_hash"] if same_freeze else None
    )
    out["worst"] = worst
    out["blas_threads"] = [int(i["num_threads"]) for i in threadpool_info()]
    out["outcome_table_cases"] = table_cases()
    out["censoring_cases"] = censoring_cases()
    out["end_to_end"] = end_to_end()
    out["passed"] = bool(
        all(out["bitwise_repeat"])
        and set(out["blas_threads"]) == {1}
        and all(v < 1e-9 for v in worst.values())
        and out["matches_previous_process"] is not False
        and all(out["outcome_table_cases"].values())
        and all(out["censoring_cases"].values())
        and all(out["end_to_end"].values())
    )
    return out


def timing() -> dict:
    out = {}
    for N in (1156, 2304):
        _, _, L, U, G = c.sample_graph(c.SEEDS["checks"], N, "between", 0, 0)
        start = time.time()
        g = c.graph_fingerprints(L, U, G, c.GRIDS[N], c.lib2.s_ref(N, c.K))
        sec = time.time() - start
        graphs = 6 * c.PAIRS_PLANNED[N]
        out[N] = {
            "seconds_per_graph": round(sec, 1),
            "graphs": graphs,
            "hours": round(sec * graphs / 3600, 2),
            "largest_block": int(g["sizes"].max()),
        }
        print(N, out[N], flush=True)
    return out


if __name__ == "__main__":
    res = timing() if "--timing" in sys.argv else checks()
    name = "timing.json" if "--timing" in sys.argv else "checks.json"
    (c.HERE / name).write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))

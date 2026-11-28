"""C264 controls for the committed phase 4B phase diagram. Writes only into this folder.

Functions and constants are taken from the committed script by parsing it; its main block is not run,
so the committed result file is not touched.
"""

import ast
import json
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy import sparse

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SCRIPT = ROOT / "experiments" / "phase4b_phase_diagram.py"
COMMITTED = ROOT / "experiments" / "20260629-phase4b" / "phase4b_results.json"
CONSTANTS = {"W_VALUES", "N_CURVED", "PAIRS", "N_SEEDS", "SEEDS", "K"}
SEEDS10 = list(range(100, 110))


def load() -> dict:
    sys.path.insert(0, str(ROOT))
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    keep = [
        n
        for n in tree.body
        if isinstance(n, ast.Import | ast.ImportFrom | ast.FunctionDef)
        or (
            isinstance(n, ast.Assign)
            and {t.id for t in n.targets if isinstance(t, ast.Name)} <= CONSTANTS
        )
    ]
    ns: dict = {"__name__": "phase4b_functions"}
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(SCRIPT), "exec"), ns)  # noqa: S102
    return ns


def exact_diagonal(matrix, k, **_):
    """The k eigenvalues of smallest magnitude of a diagonal matrix (what which='SM' asks for)."""
    d = matrix.diagonal()
    return d[np.argsort(np.abs(d))[:k]]


def main() -> int:
    ns = load()
    fp, sd, ad, cell, k = (
        ns["get_fp"],
        ns["sd"],
        ns["ad"],
        ns["phase_cell"],
        ns["K"],
    )
    committed = {(r["pair"], r["W"]): r for r in json.loads(COMMITTED.read_text())}
    laps = ns["build_laps"](300)
    sizes = {name: m.shape[0] for name, m in laps.items()}
    out: dict = {"sizes": sizes}
    print("sizes", sizes, flush=True)

    # Q1 rerun with the committed functions and seeds
    rerun = {}
    for pair in ns["PAIRS"]:
        for W in ns["W_VALUES"]:
            c = cell(W, 300, pair, laps)
            rerun[f"{pair[0]}_vs_{pair[1]}|{W}"] = c
    agree = [
        c is not None
        and c["phase"]
        == committed[(key.split("|")[0], int(key.split("|")[1]))]["phase"]
        for key, c in rerun.items()
    ]
    out["Q1"] = {"agree": int(sum(agree)), "cells": len(agree), "rerun": rerun}
    print(f"Q1 labels agree {sum(agree)}/{len(agree)}", flush=True)

    # Q2 noise only: zero matrices of the same sizes
    zero = {name: sparse.csr_matrix((n, n)) for name, n in sizes.items()}
    real_eigsh = ns["eigsh"]
    ns["eigsh"] = exact_diagonal
    noise = {}
    for pair in ns["PAIRS"]:
        for W in [w for w in ns["W_VALUES"] if w > 0]:
            noise[f"{pair[0]}_vs_{pair[1]}|{W}"] = cell(W, 300, pair, zero)
    ns["eigsh"] = real_eigsh
    rows = []
    for key, c in noise.items():
        name, W = key.split("|")
        ref = committed[(name, int(W))]
        rows.append(
            (
                name,
                int(W),
                ref["phase"],
                c["phase"] if c else None,
                ref["sd_acc"],
                c["sd_acc"] if c else None,
            )
        )
    high = [r for r in rows if r[1] >= 15]
    out["Q2"] = {
        "rows": rows,
        "agree_W>=15": int(sum(r[2] == r[3] for r in high)),
        "cells_W>=15": len(high),
        "agree_all": int(sum(r[2] == r[3] for r in rows)),
        "cells_all": len(rows),
    }
    print(
        f"Q2 noise-only labels agree: W>=15 {out['Q2']['agree_W>=15']}/{len(high)}, "
        f"all W>0 {out['Q2']['agree_all']}/{len(rows)}",
        flush=True,
    )
    for r in rows:
        print("   ", r, flush=True)

    # Q3 and Q4: rate of "different" (sd > 4), shared against independent noise
    other = ns["build_laps"](300, s=1042)
    designs = {
        "S3xS1_vs_S2xS2": (laps["S3xS1"], laps["S2xS2"]),
        "same_S3xS1": (laps["S3xS1"], other["S3xS1"]),
        "same_S2xS2": (laps["S2xS2"], other["S2xS2"]),
        "same_T4": (laps["T4"], laps["T4"]),
    }
    rates: dict = {}
    for name, (a, b) in designs.items():
        for W in ns["W_VALUES"]:
            for mode, shift in (("shared", 0), ("independent", 10000)):
                hits, used = 0, 0
                for s in SEEDS10:
                    p = fp(ad(a, W, s) if W > 0 else a, k)
                    q = fp(ad(b, W, s + shift) if W > 0 else b, k)
                    if p and q:
                        used += 1
                        hits += sd(p["ev"], q["ev"]) > 4
                rates[f"{name}|{W}|{mode}"] = [int(hits), used]
                if W == 0:
                    rates[f"{name}|{W}|independent"] = [int(hits), used]
                    break
            print(
                f"{name:16s} W={W:2d} shared {rates[f'{name}|{W}|shared']} "
                f"independent {rates[f'{name}|{W}|independent']}",
                flush=True,
            )
    out["Q3_Q4"] = rates

    # Q5 which eigenvalues enter the fingerprint
    used_rows = []
    for name, L in laps.items():
        for W in ns["W_VALUES"]:
            M = ad(L, W, 42) if W > 0 else L
            p = fp(M, k)
            low = np.linalg.eigvalsh(M.toarray())[:k]
            ev = np.array(p["ev"]) if p else np.array([])
            among = int(sum(np.min(np.abs(low - x)) < 1e-6 for x in ev))
            used_rows.append((name, W, len(ev), among, float(low[0])))
            print(
                f"Q5 {name:6s} W={W:2d} used {len(ev):2d}, among the 15 lowest {among:2d}",
                flush=True,
            )
    out["Q5"] = used_rows

    # Q6 common rescaling of the clean curved pair
    scale_rows = []
    for c_ in (0.25, 1.0, 4.0, 16.0):
        p, q = fp(laps["S3xS1"] * c_, k), fp(laps["S2xS2"] * c_, k)
        value = sd(p["ev"], q["ev"])
        scale_rows.append((c_, float(value), bool(value > 4)))
        print(
            f"Q6 factor {c_}: sd = {value:.3f}, called different: {value > 4}",
            flush=True,
        )
    out["Q6"] = scale_rows

    (HERE / "results_audit_phase4b.json").write_text(
        json.dumps(out, indent=1, default=str)
    )
    print("saved")
    return 0


if __name__ == "__main__":
    sys.exit(main())

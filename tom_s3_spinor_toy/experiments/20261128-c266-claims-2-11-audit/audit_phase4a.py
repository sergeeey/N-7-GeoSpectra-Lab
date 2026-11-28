"""C266 controls for registry claims 2 to 11. Writes only into this folder.

Functions and constants are taken from the committed scripts by parsing them; their top-level code is
not run, so no committed result file is touched.
"""

import ast
import json
import sys
import time
import warnings
from pathlib import Path

import numpy as np
from sklearn.ensemble import RandomForestClassifier

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OTHER = 1000  # offset of the second sample seed and of the second noise seed


def load(script: str, constants: set[str]) -> dict:
    sys.path.insert(0, str(ROOT))
    path = ROOT / "experiments" / script
    tree = ast.parse(path.read_text(encoding="utf-8"))
    keep = [
        n
        for n in tree.body
        if isinstance(n, ast.Import | ast.ImportFrom | ast.FunctionDef)
        or (
            isinstance(n, ast.Assign)
            and {t.id for t in n.targets if isinstance(t, ast.Name)}
            and {t.id for t in n.targets if isinstance(t, ast.Name)} <= constants
        )
    ]
    ns: dict = {"__name__": f"functions_of_{script}", "__file__": str(path)}
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(path), "exec"), ns)  # noqa: S102
    return ns


def ensemble() -> dict:
    ns = load(
        "phase4a_ensemble_full.py",
        {"W_VALUES", "SEEDS", "K_EIG", "T4_N", "GEOMETRY_NAMES", "PAIRS", "PAIR_NAMES"},
    )
    build = ns["build_knn_graph_laplacian"]

    def graphs(sample_seed: int) -> dict:
        laps = {"T4": ns["t4_fd_laplacian"](ns["T4_N"])}
        points = {
            "S3xS1": ns["sample_s3xs1"](50, 8, sample_seed),
            "S2xS2": ns["sample_s2xs2"](50, 8, sample_seed),
        }
        for name, pts in points.items():
            laps[name] = build(pts, k=min(12, len(pts) - 1), normalized=True).laplacian
        return laps

    first, second = graphs(42), graphs(42 + OTHER)
    different = {"spec_dens": [0, 0], "all": [0, 0]}
    same = {
        name: {"spec_dens": [0, 0], "all": [0, 0]} for name in ("S3xS1", "S2xS2", "T4")
    }
    for W in ns["W_VALUES"]:
        for seed in ns["SEEDS"]:
            fps, fps2 = {}, {}
            for name in ns["GEOMETRY_NAMES"]:
                a = ns["add_disorder"](first[name], W, seed) if W > 0 else first[name]
                b = (
                    ns["add_disorder"](second[name], W, seed + OTHER)
                    if W > 0
                    else second[name]
                )
                fps[name] = ns["get_fingerprint"](a, name, ns["K_EIG"])
                fps2[name] = ns["get_fingerprint"](b, name, ns["K_EIG"])
            usable = lambda f: f is not None and "error" not in f
            for metric in ("spec_dens", "all"):
                for n1, n2 in ns["PAIRS"]:
                    if usable(fps[n1]) and usable(fps[n2]):
                        different[metric][0] += bool(
                            ns["classify_with_metric"](fps[n1], fps[n2], metric)
                        )
                        different[metric][1] += 1
                for name in same:
                    # the torus has one construction, so its two members differ in noise only
                    if (
                        usable(fps[name])
                        and usable(fps2[name])
                        and (W > 0 or name != "T4")
                    ):
                        same[name][metric][0] += bool(
                            ns["classify_with_metric"](fps[name], fps2[name], metric)
                        )
                        same[name][metric][1] += 1
        print(f"ensemble W={W} done", flush=True)
    return {"different_pairs_[distinct, total]": different, "same_geometry": same}


def classifier() -> dict:
    ns = load(
        "phase4a_ml_classifier_ood.py", {"W_TRAIN", "W_TEST", "SEEDS", "K_EIG", "PAIRS"}
    )
    build = ns["build_knn_graph_laplacian"]

    def graphs(sample_seed: int) -> dict:
        laps = {"T4": ns["t4_lap"](6)}
        for name, pts in (
            ("S3xS1", ns["s31"](50, 8, sample_seed)),
            ("S2xS2", ns["s22"](50, 8, sample_seed)),
        ):
            laps[name] = build(pts, k=min(12, len(pts) - 1), normalized=True).laplacian
        return laps

    first, second = graphs(42), graphs(42 + OTHER)
    ad, fp, fe, K = ns["ad"], ns["get_fp"], ns["fe"], ns["K_EIG"]

    # P3: which pairs of the committed design are identical matrices
    identity = {}
    for n1, n2, label in ns["PAIRS"]:
        for W in [0, *ns["W_TEST"]]:
            a = ad(first[n1], W, 42) if W > 0 else first[n1]
            b = ad(first[n2], W, 42) if W > 0 else first[n2]
            equal = a.shape == b.shape and (a != b).nnz == 0
            identity[f"{n1}|{n2}|{W}"] = [bool(equal), label]
    identical_iff_same = all(eq == (label == 0) for eq, label in identity.values())

    def pairs(W_list, seeds):
        rows = []
        for s in seeds:
            for W in W_list:
                for n1, n2, label in ns["PAIRS"]:
                    a = ad(first[n1], W, s) if W > 0 else first[n1]
                    b = ad(first[n2], W, s) if W > 0 else first[n2]
                    p, q = fp(a, n1, K), fp(b, n2, K)
                    if p and q:
                        rows.append((fe(p, q), label, W))
        return rows

    def independent(W_list, seeds):
        rows = []
        for s in seeds:
            for W in W_list:
                for name in ("S3xS1", "S2xS2", "T4"):
                    a = ad(first[name], W, s)
                    b = ad(second[name], W, s + OTHER)
                    p, q = fp(a, name, K), fp(b, name, K)
                    if p and q:
                        rows.append((fe(p, q), name, W))
        return rows

    train = pairs(ns["W_TRAIN"], ns["SEEDS"])
    clf = RandomForestClassifier(n_estimators=50, max_depth=5, random_state=42)
    clf.fit(np.array([r[0] for r in train]), np.array([r[1] for r in train]))
    out: dict = {"identical_iff_label_same": identical_iff_same, "identity": identity}
    committed, fresh = {}, {}
    for W in ns["W_TEST"]:
        test = pairs([W], ns["SEEDS"])
        X = np.array([r[0] for r in test])
        y = np.array([r[1] for r in test])
        committed[W] = [float(clf.score(X, y)), len(test)]
        other = independent([W], ns["SEEDS"])
        predicted = clf.predict(np.array([r[0] for r in other]))
        fresh[W] = {
            name: [
                int(sum(p == 0 for p, r in zip(predicted, other) if r[1] == name)),
                int(sum(r[1] == name for r in other)),
            ]
            for name in ("S3xS1", "S2xS2", "T4")
        }
        print(
            f"classifier W={W}: committed {committed[W]}, independent 'same' {fresh[W]}",
            flush=True,
        )
    out["committed_accuracy"] = committed
    out["independent_called_same"] = fresh
    return out


def main() -> int:
    start = time.time()
    out = {"ensemble": ensemble()}
    print(json.dumps(out["ensemble"]), flush=True)
    out["classifier"] = classifier()
    print(
        "identical matrices exactly when label is 'same':",
        out["classifier"]["identical_iff_label_same"],
    )
    out["seconds"] = round(time.time() - start)
    (HERE / "results_audit_phase4a.json").write_text(json.dumps(out, indent=1))
    print(f"saved, {out['seconds']} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

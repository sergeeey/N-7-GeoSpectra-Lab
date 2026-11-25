"""C253 addendum: cutoff dependence of the small singular values, sparse shift-invert."""

import json
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I
from subelliptic_index_s3 import cg_half, sector_basis

CASES = {  # name: (beta, alpha, power of g, formula |index|)
    "P3": (1.0, 0.5, 1, 1),
    "Q7": (0.0, 3.5, 1, 4),
    "Q8": (0.0, 2.0, 2, 4),
    "Q1": (2.0, 1.5, 1, 2),
    "Q6b": (1.6, 0.5, 1, 0),
    "Q9": (2.0, 0.5, 1, 0),
}
CUTOFFS = (16, 28, 40, 56, 72)
QMAX2 = 11


def sparse_g(states):
    index = {s: i for i, s in enumerate(states)}
    rows, cols, vals = [], [], []
    for col, (j2, a2, m2, q2) in enumerate(states):
        for p2 in (1, -1):
            for J2 in (j2 - 1, j2 + 1):
                row = index.get((J2, a2 + p2, m2 + q2, p2)) if J2 >= 0 else None
                if row is None:
                    continue
                v = np.sqrt((j2 + 1) / (J2 + 1)) * cg_half(j2, a2, p2, J2) * cg_half(j2, m2, q2, J2)
                rows.append(row)
                cols.append(col)
                vals.append(v)
    return sp.csr_matrix((vals, (rows, cols)), shape=(len(states), len(states)))


def smallest(P, k=5):
    H = (P.T @ P).tocsc()
    _, vecs = eigsh(H, k=min(k, H.shape[0] - 2), sigma=-1e-7, which="LM")
    return sorted(float(np.linalg.norm(P @ v)) for v in vecs.T)


def main(names) -> int:
    out = {}
    for J in CUTOFFS:
        for Q2 in range(-QMAX2, QMAX2 + 1, 2):
            states = sector_basis(Q2, 2 * J + 2)
            G = sparse_g(states)
            lv = np.array([s[0] for s in states])
            j = lv / 2
            m = np.array([s[2] for s in states]) / 2
            delta = sp.diags(j * (j + 1) - m**2)
            K = sp.diags(m)
            eye = sp.identity(len(states))
            for name in names:
                beta, alpha, power, _ = CASES[name]
                Gm = G if power == 1 else (G @ G).tocsr()
                mix = beta * eye + alpha * Gm
                dom = np.flatnonzero(lv <= 2 * J)
                cod = np.flatnonzero(lv <= 2 * J + power)
                for key, M in (("P", delta + mix @ K), ("Pdag", delta + K @ mix.T)):
                    s = smallest(M.tocsr()[cod][:, dom])
                    out.setdefault(name, {}).setdefault(J, {}).setdefault(key, []).extend(
                        (x, Q2 / 2) for x in s if x < 0.5
                    )
        for name in names:
            d = out[name][J]
            low = [sum(x < 1e-3 for x, _ in d.get(k, [])) for k in ("P", "Pdag")]
            moving = {
                k: [f"{x:.1e}@{q:+}" for x, q in sorted(d.get(k, [])) if 1e-3 <= x < 0.15]
                for k in ("P", "Pdag")
            }
            print(
                f"{name} J={J}: <1e-3 P={low[0]} P+={low[1]} diff={low[0] - low[1]} "
                f"(formula {CASES[name][3]}) between 1e-3 and 0.15: {moving}",
                flush=True,
            )
        Path(__file__).resolve().parent.parent.joinpath(
            f"results_convergence_{'_'.join(names)}.json"
        ).write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or list(CASES)))

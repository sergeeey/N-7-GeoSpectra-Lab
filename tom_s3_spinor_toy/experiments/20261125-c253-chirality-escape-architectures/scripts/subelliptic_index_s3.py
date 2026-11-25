"""C253: index of P = Delta_H + gamma(x) (i T) on S^3 = SU(2), gamma = beta I + alpha g(x).

Exact rectangular truncations in the Peter-Weyl basis; block diagonal in Q = q + m - a.
All j, a, m, q are stored doubled (integers). Predictions are fixed in claim.md.
Exit code is non-zero if the harness control fails or a prediction is not met.
"""

import json
import sys
from math import sqrt
from pathlib import Path

import numpy as np

CUTOFFS = (8, 12, 16)  # J
ZERO_TOL, GAP_TOL = 1e-3, 1e-2
CASES = {  # name: (beta, alpha, dagger, elliptic, predicted signed index in units of s)
    "N0": (0.0, 0.0, False, False, 0),
    "N1": (0.5, 0.0, False, False, 0),
    "N2": (0.0, 0.5, False, False, 0),
    "P3": (1.0, 0.5, False, False, 1),
    "P4": (-1.0, 0.5, False, False, 1),
    "P5": (0.0, 2.0, False, False, 2),
    "P6": (3.0, 0.5, False, False, 1),
    "P7": (1.0, 0.5, True, False, -1),
    "E8": (1.0, 0.5, False, True, 0),
    "E9": (0.0, 2.0, False, True, 0),
}


def cg_half(j2, m2, mu2, J2):
    """<j m ; 1/2 mu | J m+mu>, all arguments doubled (Condon-Shortley, j coupled first)."""
    j, M, mu = j2 / 2, (m2 + mu2) / 2, mu2 / 2
    if abs(m2 + mu2) > J2:
        return 0.0
    if J2 == j2 + 1:
        return sqrt(max(j + 2 * mu * M + 0.5, 0.0) / (2 * j + 1))
    if J2 == j2 - 1:
        return -2 * mu * sqrt(max(j - 2 * mu * M + 0.5, 0.0) / (2 * j + 1))
    return 0.0


def sector_basis(Q2, jmax2):
    """States (j, a, m, q) of the charge sector Q = q + m - a with j <= jmax."""
    states = []
    for j2 in range(jmax2 + 1):
        for q2 in (1, -1):
            for m2 in range(-j2, j2 + 1, 2):
                a2 = q2 + m2 - Q2
                if abs(a2) <= j2 and (j2 - a2) % 2 == 0:
                    states.append((j2, a2, m2, q2))
    return states


def mult_g(states):
    """Matrix of psi_q -> (g psi)_p = sum_q g_pq psi_q inside one charge sector."""
    index = {s: i for i, s in enumerate(states)}
    G = np.zeros((len(states), len(states)))
    for col, (j2, a2, m2, q2) in enumerate(states):
        for p2 in (1, -1):
            for J2 in (j2 - 1, j2 + 1):
                if J2 < 0:
                    continue
                row = index.get((J2, a2 + p2, m2 + q2, p2))
                if row is None:
                    continue
                G[row, col] = (
                    sqrt((j2 + 1) / (J2 + 1))
                    * cg_half(j2, a2, p2, J2)
                    * cg_half(j2, m2, q2, J2)
                )
    return G


def sector_singular_values(states, G, J, beta, alpha, dagger, elliptic):
    levels = np.array([s[0] for s in states])
    dom, cod = levels <= 2 * J, levels <= 2 * J + 1
    j = levels / 2
    m = np.array([s[2] for s in states]) / 2
    delta = np.diag(j * (j + 1) - (0 if elliptic else m**2))
    K = np.diag(m)
    Gm = G.T if dagger else G  # g is real in this basis, so g^dagger is the transpose
    mix = beta * np.eye(len(states)) + alpha * Gm
    P = delta + mix @ K
    Pdag = delta + K @ mix.T
    return (
        np.linalg.svd(P[np.ix_(cod, dom)], compute_uv=False),
        np.linalg.svd(Pdag[np.ix_(cod, dom)], compute_uv=False),
    )


def main() -> int:
    Jmax = max(CUTOFFS)
    jmax2 = 2 * Jmax + 2
    sectors = {}
    worst_iso = 0.0
    for Q2 in range(-2 * jmax2 - 1, 2 * jmax2 + 2, 2):
        states = sector_basis(Q2, jmax2)
        if not states:
            continue
        G = mult_g(states)
        levels = np.array([s[0] for s in states])
        dom, cod = levels <= 2 * Jmax, levels <= 2 * Jmax + 1
        if dom.any():
            block = G[np.ix_(cod, dom)]
            worst_iso = max(
                worst_iso, np.abs(block.T @ block - np.eye(dom.sum())).max()
            )
            back = G.T[np.ix_(cod, dom)]
            worst_iso = max(worst_iso, np.abs(back.T @ back - np.eye(dom.sum())).max())
        sectors[Q2] = (states, G)
    harness = worst_iso < 1e-10
    print(
        f"harness: isometry error of multiplication by g and g^dagger = {worst_iso:.2e} "
        f"-> {'PASS' if harness else 'FAIL'}  (sectors: {len(sectors)})"
    )
    if not harness:
        return 2

    results = {}
    for name, (beta, alpha, dagger, elliptic, predicted) in CASES.items():
        per_J = {}
        for J in CUTOFFS:
            smalls = {"P": [], "Pdag": []}
            for Q2, (states, G) in sectors.items():
                sub = [i for i, s in enumerate(states) if s[0] <= 2 * J + 2]
                if not any(states[i][0] <= 2 * J for i in sub):
                    continue
                st = [states[i] for i in sub]
                sP, sD = sector_singular_values(
                    st, G[np.ix_(sub, sub)], J, beta, alpha, dagger, elliptic
                )
                smalls["P"] += [(float(x), Q2 / 2) for x in sP if x < 0.5]
                smalls["Pdag"] += [(float(x), Q2 / 2) for x in sD if x < 0.5]
            per_J[J] = {k: sorted(v) for k, v in smalls.items()}
        top = per_J[Jmax]
        counts, conclusive = {}, True
        for k in ("P", "Pdag"):
            zeros = [v for v in top[k] if v[0] < ZERO_TOL]
            rest = [v[0] for v in top[k] if v[0] >= ZERO_TOL]
            counts[k] = len(zeros)
            if rest and min(rest) <= GAP_TOL:
                conclusive = False
        history = {
            J: [sum(v[0] < ZERO_TOL for v in per_J[J][k]) for k in ("P", "Pdag")]
            for J in CUTOFFS
        }
        results[name] = {
            "beta": beta,
            "alpha": alpha,
            "dagger": dagger,
            "elliptic": elliptic,
            "predicted_in_units_of_s": predicted,
            "zero_modes_P": counts["P"],
            "zero_modes_Pdag": counts["Pdag"],
            "index": counts["P"] - counts["Pdag"],
            "conclusive": conclusive,
            "counts_by_J": history,
            "zero_charges_P": [v[1] for v in top["P"] if v[0] < ZERO_TOL],
            "zero_charges_Pdag": [v[1] for v in top["Pdag"] if v[0] < ZERO_TOL],
            "smallest_P": {J: [v[0] for v in per_J[J]["P"][:6]] for J in CUTOFFS},
            "smallest_Pdag": {J: [v[0] for v in per_J[J]["Pdag"][:6]] for J in CUTOFFS},
        }
        r = results[name]
        print(
            f"{name}: beta={beta:+} alpha={alpha} dagger={dagger} elliptic={elliptic} | "
            f"ker P={r['zero_modes_P']} ker P+={r['zero_modes_Pdag']} index={r['index']:+d} "
            f"conclusive={conclusive} by J {history}"
        )
        for k in ("smallest_P", "smallest_Pdag"):
            print(
                f"    {k}: "
                + " | ".join(
                    f"J={J}: " + " ".join(f"{x:.1e}" for x in r[k][J][:4])
                    for J in CUTOFFS
                )
            )

    s = results["P3"]["index"]
    ok = abs(s) == 1
    for name, r in results.items():
        good = r["conclusive"] and r["index"] == r["predicted_in_units_of_s"] * s
        print(
            f"{'PASS' if good else 'FAIL'} {name}: index {r['index']:+d}, "
            f"predicted {r['predicted_in_units_of_s'] * s:+d}"
        )
        ok = ok and good
    Path(__file__).resolve().parent.parent.joinpath("results_c253.json").write_text(
        json.dumps(
            {"isometry_error": worst_iso, "sign_s": s, "cases": results}, indent=1
        ),
        encoding="utf-8",
    )
    print("ALL_PASS" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

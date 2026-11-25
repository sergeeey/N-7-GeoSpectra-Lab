"""C251: dim Hom_g(V_i, V_j) for the three 8-dim so(8) modules restricted to declared subalgebras.

Model: Cl(8,0) from octonion left multiplications, gamma_a = [[0, L_a], [L_a^T, 0]], a = 0..7.
Vector module: E_ab = e_a e_b^T - e_b e_a^T.  Half-spinor modules: S+_ab = 1/2 L_a L_b^T,
S-_ab = 1/2 L_a^T L_b (blocks of 1/2 gamma_a gamma_b).  All matrices are real 8x8.

Pre-registered predictions are in claim.md and are encoded in PRED below; the script prints the full
observed table first and then exits non-zero if any prediction, control or dimension check fails.
Run: python -I scripts/triality_isotypic_table.py
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

FAILURES: list[str] = []
NUMERIC_TOL = 1e-9


def check(label: str, truth: bool) -> None:
    status = "PASS" if truth else "FAIL"
    print(f"[{status}] {label}")
    if not truth:
        FAILURES.append(label)


# ---------- octonions (Cayley-Dickson) ----------
def conj(x: np.ndarray) -> np.ndarray:
    y = -x.copy()
    y[0] = x[0]
    return y


def cd_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    n = a.shape[0]
    if n == 1:
        return a * b
    h = n // 2
    a1, a2 = a[:h], a[h:]
    b1, b2 = b[:h], b[h:]
    first = cd_mul(a1, b1) - cd_mul(conj_h(b2), a2)
    second = cd_mul(b2, a1) + cd_mul(a2, conj_h(b1))
    return np.concatenate([first, second])


def conj_h(x: np.ndarray) -> np.ndarray:
    return conj(x)


def left_mult_matrices() -> list[np.ndarray]:
    basis = np.eye(8)
    mats = []
    for a in range(8):
        cols = [cd_mul(basis[a], basis[j]) for j in range(8)]
        mats.append(np.array(cols).T)
    return mats


def build_modules():
    L = left_mult_matrices()
    # normed-composition identity: L_a L_b^T + L_b L_a^T = 2 delta_ab I
    ok = all(
        np.allclose(L[a] @ L[b].T + L[b] @ L[a].T, 2.0 * (a == b) * np.eye(8))
        for a in range(8)
        for b in range(8)
    )
    check("Clifford relations from octonion left multiplications", ok)
    pairs = list(itertools.combinations(range(8), 2))
    Rv, Rp, Rm = [], [], []
    for a, b in pairs:
        E = np.zeros((8, 8))
        E[a, b] = 1.0
        E[b, a] = -1.0
        Rv.append(E)
        Rp.append(0.5 * L[a] @ L[b].T)
        Rm.append(0.5 * L[a].T @ L[b])
    return pairs, Rv, Rp, Rm


def structure_constants(R: list[np.ndarray]) -> np.ndarray:
    n = len(R)
    A = np.array([r.reshape(-1) for r in R]).T  # 64 x 28
    f = np.zeros((n, n, n))
    worst = 0.0
    for k in range(n):
        for l in range(n):
            com = R[k] @ R[l] - R[l] @ R[k]
            coef, *_ = np.linalg.lstsq(A, com.reshape(-1), rcond=None)
            worst = max(worst, float(np.abs(A @ coef - com.reshape(-1)).max()))
            f[k, l] = coef
    return f, worst


def nullspace(M: np.ndarray, tol: float = NUMERIC_TOL):
    _, s, vt = np.linalg.svd(M)
    rank = int((s > tol * max(1.0, s.max())).sum())
    return vt[rank:].T, s, rank


def sub_basis(maps: list[np.ndarray], n: int = 28) -> np.ndarray:
    """Coefficient vectors c in R^28 with every linear map in `maps` annihilating c."""
    if not maps:
        return np.eye(n)
    ns, _, _ = nullspace(np.vstack(maps))
    return ns


def stab_map(R: list[np.ndarray], w: np.ndarray) -> np.ndarray:
    return np.array([r @ w for r in R]).T  # 8 x 28


def hom_dim(Agens: list[np.ndarray], Bgens: list[np.ndarray]):
    """dim of {T : B_k T = T A_k for all k}; returns (dim, sigma_min_above_tol, sigma_max_below_tol)."""
    I = np.eye(8)
    rows = [np.kron(I, B) - np.kron(A.T, I) for A, B in zip(Agens, Bgens)]
    M = np.vstack(rows)
    s = np.linalg.svd(M, compute_uv=False)
    thresh = NUMERIC_TOL * max(1.0, s.max())
    below = s[s <= thresh]
    above = s[s > thresh]
    dim = 64 - len(above)
    return (
        dim,
        float(above.min()) if len(above) else float("nan"),
        float(below.max()) if len(below) else 0.0,
    )


def gens(coefs: np.ndarray, R: list[np.ndarray]) -> list[np.ndarray]:
    return [sum(c[k] * R[k] for k in range(len(R))) for c in coefs.T]


def main() -> int:
    pairs, Rv, Rp, Rm = build_modules()
    n = len(pairs)
    check("28 generators", n == 28)

    fv, resv = structure_constants(Rv)
    fp, resp = structure_constants(Rp)
    fm, resm = structure_constants(Rm)
    check(
        f"closure residuals small (v {resv:.1e}, s {resp:.1e}, c {resm:.1e})",
        max(resv, resp, resm) < 1e-12,
    )
    # homomorphism: same structure constants up to a global sign convention
    sign_p = 1.0 if np.allclose(fp, fv) else (-1.0 if np.allclose(fp, -fv) else 0.0)
    sign_m = 1.0 if np.allclose(fm, fv) else (-1.0 if np.allclose(fm, -fv) else 0.0)
    check("half-spinor S+ structure constants equal +/- vector ones", sign_p != 0.0)
    check("half-spinor S- structure constants equal +/- vector ones", sign_m != 0.0)
    if sign_p == 0.0 or sign_m == 0.0:
        print("cannot continue without a homomorphism")
        return 1
    Rs = [sign_p * r for r in Rp]
    Rc = [sign_m * r for r in Rm]
    print(f"convention signs used: S+ {sign_p:+.0f}, S- {sign_m:+.0f}")

    e0 = np.zeros(8)
    e0[0] = 1.0
    e1 = np.zeros(8)
    e1[1] = 1.0

    # ----- subalgebras as coefficient bases in R^28 -----
    full = np.eye(n)
    so7_v = sub_basis([stab_map(Rv, e0)])
    so7_s = sub_basis([stab_map(Rs, e0)])
    so7_c = sub_basis([stab_map(Rc, e0)])
    g2 = sub_basis([stab_map(Rv, e0), stab_map(Rs, e0), stab_map(Rc, e0)])
    su3 = sub_basis(
        [stab_map(Rv, e0), stab_map(Rs, e0), stab_map(Rc, e0), stab_map(Rv, e1)]
    )
    so6 = np.zeros((n, 15))
    col = 0
    for k, (a, b) in enumerate(pairs):
        if a >= 2 and b >= 2:
            so6[k, col] = 1.0
            col += 1
    subs = {
        "so(8)": (full, 28),
        "so(7)_v": (so7_v, 21),
        "so(7)_s": (so7_s, 21),
        "so(7)_c": (so7_c, 21),
        "g2": (g2, 14),
        "su(3)": (su3, 8),
        "so(6)": (so6, 15),
    }
    for name, (basis, dim) in subs.items():
        check(f"dim {name} = {dim} (got {basis.shape[1]})", basis.shape[1] == dim)

    # closure of each declared subspace as a Lie subalgebra (vector rep)
    for name, (basis, _) in subs.items():
        mats = gens(basis, Rv)
        A = np.array([m.reshape(-1) for m in mats]).T
        worst = 0.0
        for X, Y in itertools.combinations(mats, 2):
            com = (X @ Y - Y @ X).reshape(-1)
            coef, *_ = np.linalg.lstsq(A, com, rcond=None)
            worst = max(worst, float(np.abs(A @ coef - com).max()))
        check(f"{name} closed under bracket (residual {worst:.1e})", worst < 1e-10)

    PRED = {
        "so(8)": {"vs": 0, "vc": 0, "sc": 0},
        "so(7)_v": {"vs": 0, "vc": 0, "sc": 1},
        "so(7)_s": {"vs": 0, "vc": 1, "sc": 0},
        "so(7)_c": {"vs": 1, "vc": 0, "sc": 0},
        "g2": {"vs": 2, "vc": 2, "sc": 2},
        "su(3)": {"vs": 6, "vc": 6, "sc": 6},
        "so(6)": {"vs": 0, "vc": 0, "sc": 2},
    }
    PRED_CLASSES = {
        "so(8)": 3,
        "so(7)_v": 2,
        "so(7)_s": 2,
        "so(7)_c": 2,
        "g2": 1,
        "su(3)": 1,
        "so(6)": 2,
    }
    reps = {"v": Rv, "s": Rs, "c": Rc}
    results: dict = {}
    for name, (basis, _) in subs.items():
        g = {r: gens(basis, R) for r, R in reps.items()}
        selfdim = {r: hom_dim(g[r], g[r])[0] for r in reps}
        row = {"self": selfdim}
        gaps = {}
        for pair in ("vs", "vc", "sc"):
            i, j = pair[0], pair[1]
            d, smin, smax = hom_dim(g[i], g[j])
            row[pair] = d
            gaps[pair] = [smin, smax]
        # isomorphism classes via Cauchy-Schwarz equality
        parent = {r: r for r in reps}

        def find(x, parent=parent):
            while parent[x] != x:
                x = parent[x]
            return x

        for pair in ("vs", "vc", "sc"):
            i, j = pair[0], pair[1]
            if row[pair] == selfdim[i] == selfdim[j]:
                parent[find(i)] = find(j)
        classes = {}
        for r in reps:
            classes.setdefault(find(r), []).append(r)
        row["classes"] = sorted(classes.values())
        row["n_classes"] = len(classes)
        row["sv_gap"] = gaps
        results[name] = row
        print(
            f"{name:8s} Hom: vs={row['vs']} vc={row['vc']} sc={row['sc']}  "
            f"self v/s/c={selfdim['v']}/{selfdim['s']}/{selfdim['c']}  classes={row['classes']}"
        )
        for pair, (smin, smax) in gaps.items():
            check(
                f"{name} {pair}: singular-value gap clear ({smax:.1e} vs {smin:.1e})",
                np.isnan(smin) or smin > 1e3 * max(smax, 1e-16),
            )
        for pair in ("vs", "vc", "sc"):
            check(
                f"{name} Hom({pair}) = {PRED[name][pair]} (got {row[pair]})",
                row[pair] == PRED[name][pair],
            )
        check(
            f"{name} number of iso classes = {PRED_CLASSES[name]} (got {row['n_classes']})",
            row["n_classes"] == PRED_CLASSES[name],
        )

    # ----- controls -----
    check(
        "Schur positive control: Hom_so8(V_i, V_i) = 1 for i = v, s, c",
        all(results["so(8)"]["self"][r] == 1 for r in reps),
    )
    rng = np.random.default_rng(20261125)
    Q, _ = np.linalg.qr(rng.normal(size=(8, 8)))
    gs7 = gens(so7_v, Rv)
    conj_gens = [Q @ X @ Q.T for X in gs7]
    d_conj, _, _ = hom_dim(gs7, conj_gens)
    d_self, _, _ = hom_dim(gs7, gs7)
    check(
        f"conjugated-copy control: Hom(V, Q V Q^T) = Hom(V, V) = {d_self} (got {d_conj})",
        d_conj == d_self,
    )
    junk = []
    for _ in gs7:
        M = rng.normal(size=(8, 8))
        junk.append(M - M.T)
    d_junk, _, _ = hom_dim(gs7, junk)
    check(
        f"negative control: Hom(vector rep, random antisymmetric non-rep) = 0 (got {d_junk})",
        d_junk == 0,
    )

    # ----- side check (KT-8 context; arithmetic only, spectrum formula taken from literature [MEMORY]) -----
    scal = Fraction(3 * 2) + Fraction(6 * 5)
    n_dim = 9
    bound = Fraction(n_dim, 4 * (n_dim - 1)) * scal
    min_d2 = Fraction(3, 2) ** 2 + Fraction(3) ** 2
    check(
        f"Lichnerowicz/Friedrich bound {bound} <= min D^2 {min_d2} on round S^3 x S^6, both positive",
        0 < bound <= min_d2,
    )

    out = {
        "claim": "C251",
        "date": "2026-11-25",
        "model": "Cl(8,0) from octonion left multiplications; real 8x8 so(8) modules",
        "signs": {"S+": sign_p, "S-": sign_m},
        "table": results,
        "side_check": {"scal": str(scal), "bound": str(bound), "min_D2": str(min_d2)},
        "failures": FAILURES,
    }
    Path(__file__).resolve().parent.parent.joinpath("results_c251.json").write_text(
        json.dumps(out, indent=2, default=str), encoding="utf-8"
    )
    if FAILURES:
        print(f"\n{len(FAILURES)} FAILED:")
        for f in FAILURES:
            print(" -", f)
        return 1
    print("\nALL_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

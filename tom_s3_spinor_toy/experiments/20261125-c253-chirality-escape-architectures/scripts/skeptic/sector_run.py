# ruff: noqa
"""Sector version of the independent monomial check, for large N.
Conserved charge I = h - l + c (h Hopf charge, l left charge, c = +-1 component), derived
independently from the monomial selection rules. Every sector with a domain state is used.
Precision is monitored per sector (isometry of g, adjoint identity, Delta_H spectrum)."""

import sys, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from fractions import Fraction as F
import indep_index as I


def charges(m):
    return m[0] + m[1] - m[2] - m[3], m[0] - m[2] - m[1] + m[3]


def sector_states(S, I0, c_sign):
    # component index p in {0,1} -> c = +1, -1
    return [
        (i, p)
        for p in (0, 1)
        for i, m in enumerate(S.ms)
        if (lambda h, l: h - l + (1 if p == 0 else -1))(*charges(m)) == I0
    ]


def T(S):
    return S.LT, S.LinvT, S.Dsq


def sector_ops(N, d, I0, kind):
    Sd, Sc = I.space(N), I.space(N + d)
    dom = sector_states(Sd, I0, None)
    cod = sector_states(Sc, I0, None)
    if not dom:
        return None
    nd, nc = len(dom), len(cod)
    di = {s: k for k, s in enumerate(dom)}
    ci = {s: k for k, s in enumerate(cod)}

    # orthonormal transforms restricted to sector (blocks (h,l) lie inside)
    def tr(S, states):
        ids = [i for i, p in states]
        LT = S.LT[np.ix_(ids, ids)] * np.equal.outer([p for _, p in states], [p for _, p in states])
        LinvT = S.LinvT[np.ix_(ids, ids)] * np.equal.outer(
            [p for _, p in states], [p for _, p in states]
        )
        return LT, LinvT, S.Dsq[ids]

    LTc, _, Dc = tr(Sc, cod)
    _, LinvTd, Dd = tr(Sd, dom)
    Rc = Dc[:, None] * LTc
    Cd = LinvTd / Dd[None, :]
    LTd, _, Ddd = tr(Sd, dom)
    Rd = Ddd[:, None] * LTd
    LinvTc = tr(Sc, cod)[1]
    Cc = LinvTc / Dc[None, :]
    A_D = np.zeros((nc, nd))
    A_E = np.zeros((nc, nd))
    A_K = np.zeros((nc, nd))
    A_I = np.zeros((nc, nd))
    for (i, p), k in di.items():
        m = Sd.ms[i]
        for mm, c in I.LS(m).items():
            A_E[ci[(Sc.idx[mm], p)], k] += float(c) / 4
        hm = float(I.hopf_m(m))
        A_D[ci[(Sc.idx[m], p)], k] -= hm * hm
        A_K[ci[(Sc.idx[m], p)], k] = hm
        A_I[ci[(Sc.idx[m], p)], k] = 1.0
    A_D += A_E

    def multA(kd, S_from, states_from, S_to, idx_to, n_to):
        A = np.zeros((n_to, len(states_from)))
        g = I.gmat(kd)
        for k, (i, q) in enumerate(states_from):
            m = S_from.ms[i]
            for p in range(2):
                for c, s in g[p][q]:
                    for mm, cc in I.reduce({tuple(x + y for x, y in zip(m, s)): F(c)}).items():
                        A[idx_to[(S_to.idx[mm], p)], k] += float(cc)
        return A

    A_M = multA(kind, Sd, dom, Sc, ci, nc)
    A_Md = multA(I.DAG[kind], Sd, dom, Sc, ci, nc)
    o = lambda A: Rc @ A @ Cd
    D, E, K, Id, M, Md = map(o, (A_D, A_E, A_K, A_I, A_M, A_Md))
    # K on codomain (for adjoint): codomain-to-codomain
    A_Kc = np.zeros((nc, nc))
    for (i, p), k in ci.items():
        A_Kc[k, k] = float(I.hopf_m(Sc.ms[i]))
    Kc = Rc @ A_Kc @ Cc
    KN = Id.T @ K  # V_N -> V_N
    return dict(D=D, E=E, K=KN, Id=Id, M=M, Md=Md, Kc=Kc)


def run(N, beta, alpha, kind, ell, Irange, checks):
    d = I.DEG[kind]
    small_P, small_D = [], []
    worst = {"iso": 0.0, "adj": 0.0}
    rng = np.random.default_rng(1)
    for I0 in Irange:
        o = sector_ops(N, d, I0, kind)
        if o is None:
            continue
        D0 = o["E"] if ell else o["D"]
        P = D0 + beta * o["Id"] @ o["K"] + alpha * o["M"] @ o["K"]
        Pd = D0 + np.conj(beta) * o["Kc"] @ o["Id"] + np.conj(alpha) * o["Kc"] @ o["Md"]
        if checks:
            worst["iso"] = max(
                worst["iso"], float(np.abs(o["M"].T @ o["M"] - np.eye(P.shape[1])).max())
            )
            u = rng.normal(size=P.shape[1]) + 1j * rng.normal(size=P.shape[1])
            v = rng.normal(size=P.shape[1]) + 1j * rng.normal(size=P.shape[1])
            l, r = np.vdot(P @ u, o["Id"] @ v), np.vdot(o["Id"] @ u, Pd @ v)
            worst["adj"] = max(worst["adj"], float(abs(l - r) / abs(l)))
        sP = np.linalg.svd(P, compute_uv=False)
        sD = np.linalg.svd(Pd, compute_uv=False)
        small_P += [(float(x), I0) for x in sP if x < 0.05]
        small_D += [(float(x), I0) for x in sD if x < 0.05]
    return sorted(small_P), sorted(small_D), worst


if __name__ == "__main__":
    NS = [int(x) for x in sys.argv[1].split(",")]
    cases = json.loads(Path(sys.argv[2]).read_text())
    for name, beta, alpha, kind, ell, pred in cases:
        beta = complex(*beta) if isinstance(beta, list) else beta
        alpha = complex(*alpha) if isinstance(alpha, list) else alpha
        print(f"{name} beta={beta} alpha={alpha} {kind} ell={ell} PRED={pred}")
        for N in NS:
            Ir = range(-2 * N - 8, 2 * N + 9)
            sP, sD, w = run(N, beta, alpha, kind, ell, Ir, checks=True)
            nP = sum(x < 1e-3 for x, _ in sP)
            nD = sum(x < 1e-3 for x, _ in sD)
            print(
                f"   N={N}: kerP={nP} kerP+={nD} ind={nP - nD:+d} | P small {[(f'{x:.1e}', q) for x, q in sP[:5]]} | P+ small {[(f'{x:.1e}', q) for x, q in sD[:5]]} | iso {w['iso']:.1e} adj {w['adj']:.1e}"
            )
            sys.stdout.flush()

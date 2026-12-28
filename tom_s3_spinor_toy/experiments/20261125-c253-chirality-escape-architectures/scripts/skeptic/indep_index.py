# ruff: noqa
"""Independent check of C253: P = Delta_H + gamma(x)(iT) on S^3 subset C^2.

Basis: monomials z1^a1 z2^a2 zb1^b1 zb2^b2 restricted to S^3, reduced by |z2|^2 = 1 - |z1|^2
(min(a2, b2) = 0). Exact rational Gram matrix, exact LDL, operators built from
derivatives (L_S f = k(k+2) f - Delta_R4 f), Hopf charge, and explicit multiplication by
g = [[z1, -zb2], [z2, zb1]]. No Peter-Weyl, no Clebsch-Gordan, no charge sectors in the SVD.
Normalisation: Delta_H = L_S/4 - m^2, iT = m = (deg z - deg zb)/2 (same as claim).
"""

import sys
from fractions import Fraction as F
from math import factorial
import numpy as np


def monos(N):
    out = []
    for k in range(N + 1):
        for a1 in range(k + 1):
            for a2 in range(k + 1 - a1):
                for b1 in range(k + 1 - a1 - a2):
                    b2 = k - a1 - a2 - b1
                    if min(a2, b2) == 0:
                        out.append((a1, a2, b1, b2))
    return out


def integral(s1, s2):
    return F(factorial(s1) * factorial(s2), factorial(s1 + s2 + 1))


def gram_entry(u, v):  # <u, v> = int conj(u) v
    a1, a2, b1, b2 = v
    c1, c2, d1, d2 = u
    # conj(u) = z^d zb^c ; product z^(a+d) zb^(b+c)
    if a1 + d1 != b1 + c1 or a2 + d2 != b2 + c2:
        return F(0)
    return integral(a1 + d1, a2 + d2)


def reduce(poly):
    """dict mono->coef, eliminate z2 zb2 = 1 - z1 zb1."""
    out = {}
    stack = list(poly.items())
    while stack:
        (a1, a2, b1, b2), c = stack.pop()
        if c == 0:
            continue
        if min(a2, b2) == 0:
            out[(a1, a2, b1, b2)] = out.get((a1, a2, b1, b2), 0) + c
        else:
            stack.append(((a1, a2 - 1, b1, b2 - 1), c))
            stack.append(((a1 + 1, a2 - 1, b1 + 1, b2 - 1), -c))
    return {k: v for k, v in out.items() if v != 0}


def LS(m):
    a1, a2, b1, b2 = m
    k = sum(m)
    p = {m: F(k * (k + 2))}
    if a1 and b1:
        p[(a1 - 1, a2, b1 - 1, b2)] = p.get((a1 - 1, a2, b1 - 1, b2), 0) - 4 * a1 * b1
    if a2 and b2:
        p[(a1, a2 - 1, b1, b2 - 1)] = p.get((a1, a2 - 1, b1, b2 - 1), 0) - 4 * a2 * b2
    return reduce(p)


def hopf_m(m):
    return F(m[0] + m[1] - m[2] - m[3], 2)


# entries of g as (coef, mono shift)
Z1, Z2, ZB1, ZB2 = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)


def gmat(kind):
    if kind == "g":
        return [[[(1, Z1)], [(-1, ZB2)]], [[(1, Z2)], [(1, ZB1)]]]
    if kind == "gd":
        return [[[(1, ZB1)], [(1, ZB2)]], [[(-1, Z2)], [(1, Z1)]]]
    if kind == "g2":
        g = gmat("g")
        res = [[[], []], [[], []]]
        for p in range(2):
            for q in range(2):
                for r in range(2):
                    for c1, s1 in g[p][r]:
                        for c2, s2 in g[r][q]:
                            res[p][q].append((c1 * c2, tuple(x + y for x, y in zip(s1, s2))))
        return res
    if kind == "g2d":
        g = gmat("gd")
        res = [[[], []], [[], []]]
        for p in range(2):
            for q in range(2):
                for r in range(2):
                    for c1, s1 in g[p][r]:
                        for c2, s2 in g[r][q]:
                            res[p][q].append((c1 * c2, tuple(x + y for x, y in zip(s1, s2))))
        return res


DAG = {"g": "gd", "gd": "g", "g2": "g2d", "g2d": "g2"}
DEG = {"g": 1, "gd": 1, "g2": 2, "g2d": 2}


class Space:
    def __init__(self, N):
        ms = monos(N)
        key = lambda m: (m[0]+m[1]-m[2]-m[3], m[0]-m[2]-m[1]+m[3], sum(m), m)
        ms.sort(key=key)
        self.ms = ms
        self.idx = {m: i for i, m in enumerate(ms)}
        n = len(ms); self.n = n
        self.LT = np.zeros((n, n)); self.LinvT = np.zeros((n, n)); self.Dsq = np.zeros(n)
        blocks = {}
        for i, m in enumerate(ms):
            blocks.setdefault(key(m)[:2], []).append(i)
        self.maxcond = 0.0
        for b, ids in blocks.items():
            sub = [ms[i] for i in ids]; k = len(sub)
            G = [[gram_entry(u, v) for v in sub] for u in sub]
            L = [[F(0)] * k for _ in range(k)]; D = [F(0)] * k
            for i in range(k):
                for j in range(i + 1):
                    s = G[i][j] - sum(L[i][t] * L[j][t] * D[t] for t in range(j))
                    if i == j:
                        D[i] = s; L[i][i] = F(1)
                    else:
                        L[i][j] = s / D[j]
            assert all(d > 0 for d in D), ("Gram not PD", b)
            Linv = [[F(0)] * k for _ in range(k)]
            for i in range(k):
                Linv[i][i] = F(1)
                for j in range(i):
                    Linv[i][j] = -sum(L[i][t] * Linv[t][j] for t in range(j, i))
            ix = np.ix_(ids, ids)
            self.LT[ix] = np.array([[float(x) for x in r] for r in L]).T
            self.LinvT[ix] = np.array([[float(x) for x in r] for r in Linv]).T
            self.Dsq[ids] = np.sqrt([float(d) for d in D])
            self.maxcond = max(self.maxcond, float(max(D) / min(D)))

def to_orth(Sc, Sd, A):
    """A: monomial-coefficient matrix (cod mono x dom mono). Return orthonormal matrix."""
    return (Sc.Dsq[:, None] * (Sc.LT @ A)) @ (Sd.LinvT / Sd.Dsq[None, :])


def build(N, Nc):
    Sd, Sc = SPACES[N], SPACES[Nc]
    nd, nc = Sd.n, Sc.n
    Delta = np.zeros((nc, nd))
    Ell = np.zeros((nc, nd))
    K = np.zeros((nc, nd))
    for j, m in enumerate(Sd.ms):
        for mm, c in LS(m).items():
            Ell[Sc.idx[mm], j] += float(c) / 4
        Delta[Sc.idx[m], j] -= float(hopf_m(m)) ** 2
        K[Sc.idx[m], j] = float(hopf_m(m))
    Delta += Ell
    return Sd, Sc, to_orth(Sc, Sd, Delta), to_orth(Sc, Sd, Ell), to_orth(Sc, Sd, K)


def mult(N, Nc, kind):
    Sd, Sc = SPACES[N], SPACES[Nc]
    M = np.zeros((2 * Sc.n, 2 * Sd.n))
    g = gmat(kind)
    for p in range(2):
        for q in range(2):
            blk = np.zeros((Sc.n, Sd.n))
            for j, m in enumerate(Sd.ms):
                for c, s in g[p][q]:
                    for mm, cc in reduce({tuple(x + y for x, y in zip(m, s)): F(c)}).items():
                        blk[Sc.idx[mm], j] += float(cc)
            M[p * Sc.n : (p + 1) * Sc.n, q * Sd.n : (q + 1) * Sd.n] = to_orth(Sc, Sd, blk)
    return M


def embed(Nsmall, Nbig):
    """inclusion V_Nsmall -> V_Nbig in orthonormal coords (identity operator)."""
    Sd, Sc = SPACES[Nsmall], SPACES[Nbig]
    A = np.zeros((Sc.n, Sd.n))
    for j, m in enumerate(Sd.ms):
        A[Sc.idx[m], j] = 1.0
    return to_orth(Sc, Sd, A)


SPACES = {}


def space(N):
    if N not in SPACES:
        SPACES[N] = Space(N)
    return SPACES[N]

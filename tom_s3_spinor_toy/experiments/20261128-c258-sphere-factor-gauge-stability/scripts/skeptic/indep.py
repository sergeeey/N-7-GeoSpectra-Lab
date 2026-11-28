# ruff: noqa
# Written by the context-blind skeptic agent of C258 (2026-11-28); rerun by the author.
# Independent check: straight-line YM Hessian of the Levi-Civita (canonical SO(n)) connection on unit S^n
# along a_a = i_{V_a} F, V_a = grad x_a.  Hess(a) = d^2/de^2 int |F + e d_A a + e^2 a^a|^2 = 2 int(|d_A a|^2 + 2<F, a^a>)
# with d_A a = -2 x_a F (Hess x_a = -x_a g on the unit sphere), (a^a)(X,Y) = [a(X), a(Y)].
# Claim predicts: sum_a Hess = -4(n-4) int |F|^2.
import itertools, numpy as np
rng = np.random.default_rng(1)
def wedge(X, Y): return np.outer(X, Y) - np.outer(Y, X)
for n in (3, 4, 5, 6, 7):
    worst = 0.0
    for _ in range(20):
        p = rng.standard_normal(n + 1); p /= np.linalg.norm(p)
        E = np.linalg.qr(np.column_stack([p, rng.standard_normal((n + 1, n))]))[0][:, 1:]
        pairs = list(itertools.combinations(range(n), 2))
        F2 = sum(np.sum(wedge(E[:, i], E[:, j]) ** 2) for i, j in pairs)
        tot = 0.0
        for a in range(n + 1):
            ea = np.zeros(n + 1); ea[a] = 1.0
            x = p[a]; V = ea - x * p
            dA2 = 4 * x * x * F2
            q = sum(np.sum(wedge(E[:, i], E[:, j]) * (wedge(V, E[:, i]) @ wedge(V, E[:, j]) - wedge(V, E[:, j]) @ wedge(V, E[:, i]))) for i, j in pairs)
            tot += 2 * (dA2 + 2 * q)
        worst = max(worst, abs(tot / F2 - (-4 * (n - 4))))
    print(f"n={n}: pointwise sum_a Hess / |F|^2 vs -4(n-4)={-4*(n-4)}: max dev {worst:.2e}")
# n=7 analogue of T4: op(a,b) = *(phi ^ a ^ b), phi standard G2 3-form
def perm_sign(s):
    s = list(s); sg = 1
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[i] > s[j]: sg = -sg
    return sg
def wf(a, b):
    out = {}
    for ia, va in a.items():
        for ib, vb in b.items():
            if set(ia) & set(ib): continue
            k = tuple(sorted(ia + ib)); out[k] = out.get(k, 0) + perm_sign(ia + ib) * va * vb
    return out
phi = {}
for t in [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]:
    pass
# phi = e123 + e145 + e167 + e246 - e257 - e347 - e356 (1-based)
for t, s in [((1,2,3),1),((1,4,5),1),((1,6,7),1),((2,4,6),1),((2,5,7),-1),((3,4,7),-1),((3,5,6),-1)]:
    phi[tuple(i - 1 for i in t)] = float(s)
pairs7 = list(itertools.combinations(range(7), 2))
top = tuple(range(7))
op = np.array([[wf(phi, wf({a: 1.0}, {b: 1.0})).get(top, 0.0) for b in pairs7] for a in pairs7])
ev = np.linalg.eigvalsh(op)
print("n=7 spectrum of *(phi^a^b):", {round(v): int((abs(ev - round(v)) < 1e-9).sum()) for v in set(np.round(ev))})
print("min eig of 1+op/c for c giving kernel:", np.linalg.eigvalsh(np.eye(21) + op).min(), np.linalg.eigvalsh(np.eye(21) - op).min())
# quartic weight: sum_a d^2 h^{-k} = k(k-n), k = n-8 for (|F_SS|^2)^2
for n in (5, 6, 7, 9): print(f"n={n}: quadratic SS {(n-4)*(-4)}, quartic SS {(n-8)*(-8)}")

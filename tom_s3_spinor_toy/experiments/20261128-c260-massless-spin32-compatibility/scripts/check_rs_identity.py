"""C260 checks.

T1-T3: for an algebraic curvature tensor R (pair antisymmetry, pair symmetry, first Bianchi),
    Q^a = sum_{b,c,d,e} gamma^{abc} R_{bcde} gamma^{de}  equals  +4 G^a_e gamma^e (sign fixed after a first run with -4; see the decision),
so the gauge variation delta psi = nabla eps of the minimal Rarita-Schwinger term, which is
gamma^{abc} nabla_b nabla_c eps = (1/8) Q^a eps, is proportional to the Einstein tensor.
Euclidean signature (the identity is algebraic). T4: smallest number of real supercharges with one
time, from the spinor dimensions.
"""

import itertools
import sys

import numpy as np

rng = np.random.default_rng(260)
results: list[bool] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")


def gammas(d: int) -> list[np.ndarray]:
    """Hermitian gamma matrices with {g_a, g_b} = 2 delta_ab."""
    sx = np.array([[0, 1], [1, 0]], complex)
    sy = np.array([[0, -1j], [1j, 0]])
    sz = np.diag([1, -1]).astype(complex)
    n = d // 2
    out = []
    for k in range(n):
        for s in (sx, sy):
            m = np.eye(1, dtype=complex)
            for j in range(n):
                m = np.kron(m, sz if j < k else (s if j == k else np.eye(2)))
            out.append(m)
    if d % 2:
        m = np.eye(1, dtype=complex)
        for _ in range(n):
            m = np.kron(m, sz)
        out.append(m)
    return out


def curvature(d: int) -> np.ndarray:
    """Random algebraic curvature tensor: sum of Kulkarni-Nomizu products of symmetric matrices."""
    r = np.zeros((d, d, d, d))
    for _ in range(4):
        h = rng.standard_normal((d, d))
        k = rng.standard_normal((d, d))
        h, k = h + h.T, k + k.T
        r += (
            np.einsum("ac,bd->abcd", h, k)
            + np.einsum("bd,ac->abcd", h, k)
            - np.einsum("ad,bc->abcd", h, k)
            - np.einsum("bc,ad->abcd", h, k)
        )
    return r


def residual(d: int, r: np.ndarray) -> float:
    g = gammas(d)
    ric = np.einsum("abcb->ac", r)
    ein = ric - 0.5 * np.trace(ric) * np.eye(d)
    pair = {(c, e): g[c] @ g[e] for c in range(d) for e in range(d) if c != e}
    worst = 0.0
    scale = 0.0
    for a in range(d):
        q = np.zeros_like(g[0])
        for b, c in itertools.permutations([i for i in range(d) if i != a], 2):
            inner = sum(r[b, c, x, y] * pair[x, y] for x, y in pair)
            q = q + g[a] @ g[b] @ g[c] @ inner
        target = 4 * sum(ein[a, e] * g[e] for e in range(d))
        worst = max(worst, np.linalg.norm(q - target))
        scale = max(scale, np.linalg.norm(target))
    return float(worst / scale)


for dim in (4, 5, 6, 7):
    r = curvature(dim)
    bianchi = np.abs(r + r.transpose(0, 2, 3, 1) + r.transpose(0, 3, 1, 2)).max()
    res = residual(dim, r)
    check(f"T1 identity D={dim}", bianchi < 1e-9 and res < 1e-10, f"relative residual {res:.1e}")

# T2 negative control: add a totally antisymmetric piece, which violates the first Bianchi identity
dim = 5
r = curvature(dim)
four = np.zeros((dim,) * 4)
for perm in itertools.permutations(range(4)):
    sign = np.linalg.det(np.eye(4)[list(perm)])
    four[perm] = sign
bad = residual(dim, r + 5.0 * four)
check("T2 negative control (Bianchi violated)", bad > 1e-3, f"relative residual {bad:.2e}")

# T3: maximally symmetric curvature, where G is nonzero and the identity must still hold
sphere = np.einsum("ac,bd->abcd", np.eye(5), np.eye(5)) - np.einsum(
    "ad,bc->abcd", np.eye(5), np.eye(5)
)
res = residual(5, sphere)
check("T3 maximally symmetric", res < 1e-10, f"G != 0 there; relative residual {res:.1e}")

# T4: one time, smallest real supercharge count (the reality rule below is used for D = 11..14
# only; it ignores pseudo-Majorana cases relevant in other dimensions). Dirac complex dimension 2^floor(D/2); a Weyl
# projection halves it for even D; a Majorana(-Weyl) condition exists with one time only for
# D mod 8 in {2, 3, 4} (Majorana) and D mod 8 == 2 (Majorana-Weyl).
counts = {}
for d in (11, 12, 13, 14):
    real = 2 * 2 ** (d // 2)
    if d % 8 == 2:
        real //= 4
    elif d % 8 in (3, 4) or d % 2 == 0:
        real //= 2
    counts[d] = real
check(
    "T4 supercharges",
    counts[11] == 32 and counts[12] == 64 and counts[13] == 128 and counts[14] == 128,
    f"minimal real components {counts}",
)

print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)

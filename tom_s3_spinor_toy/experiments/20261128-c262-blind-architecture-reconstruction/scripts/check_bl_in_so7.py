"""C262: is there a u(1) commuting with the colour su(3) inside the round-S^6 isometry algebra so(7)?

su(3) is taken as in the construction under audit: the stabiliser, inside g2, of a point e0 of S^6
(g2 = stabiliser of the associative 3-form phi on R^7). All objects are built from phi.
Q1 dim g2 = 14 and dim su(3) = 8.
Q2 centraliser of su(3) in so(7): dimension, whether it fixes e0, whether it lies in g2.
Q3 whether it preserves phi, and its weights on the 8-component spinor of Spin(7).
Q4 its action on the tangent space at e0.
Control: the centraliser of su(3) inside g2 must be zero.
"""

import itertools
import sys

import numpy as np

TOL = 1e-10
results: list[bool] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")


def null_space(m: np.ndarray) -> np.ndarray:
    _, s, vh = np.linalg.svd(m)
    rank = int((s > TOL).sum())
    return vh[rank:].T


phi = np.zeros((7, 7, 7))
for a, b, c in [(i % 7, (i + 1) % 7, (i + 3) % 7) for i in range(7)]:
    for p in itertools.permutations((a, b, c)):
        sign = np.linalg.det(np.eye(3)[[(a, b, c).index(x) for x in p]])
        phi[p] = sign

pairs = list(itertools.combinations(range(7), 2))
basis = []
for i, j in pairs:
    m = np.zeros((7, 7))
    m[i, j], m[j, i] = 1.0, -1.0
    basis.append(m)


def act_on_phi(x: np.ndarray) -> np.ndarray:
    return (
        np.einsum("ia,ajk->ijk", x, phi)
        + np.einsum("ja,iak->ijk", x, phi)
        + np.einsum("ka,ija->ijk", x, phi)
    )


def combine(coeffs: np.ndarray) -> np.ndarray:
    return sum(c * b for c, b in zip(coeffs, basis))


phi_rows = np.array([act_on_phi(b).ravel() for b in basis]).T
g2 = null_space(phi_rows)
e0 = np.eye(7)[0]
point_rows = np.array([b @ e0 for b in basis]).T
su3 = null_space(np.vstack([phi_rows, point_rows]))
check(
    "Q1 dimensions",
    g2.shape[1] == 14 and su3.shape[1] == 8,
    f"g2 {g2.shape[1]}, su3 {su3.shape[1]}",
)

su3_mats = [combine(su3[:, k]) for k in range(su3.shape[1])]
comm_rows = np.vstack(
    [np.array([(b @ h - h @ b).ravel() for b in basis]).T for h in su3_mats]
)
cent = null_space(comm_rows)
u1 = combine(cent[:, 0])
fixes_point = np.linalg.norm(u1 @ e0) < TOL
in_g2 = np.linalg.norm(act_on_phi(u1)) < TOL
check(
    "Q2 centraliser in so(7)",
    cent.shape[1] == 1 and fixes_point and not in_g2,
    f"dim {cent.shape[1]}, fixes e0: {fixes_point}, preserves phi: {in_g2}",
)

# Q4: on the tangent space at e0 the generator squares to a negative multiple of the identity and
# commutes with su(3): it is the u(1) of u(3) = su(3) + u(1), a complex structure at that point
t6 = u1[1:, 1:]
sq = t6 @ t6
lam = -np.trace(sq) / 6
tangent_comm = max(np.linalg.norm(t6 @ h[1:, 1:] - h[1:, 1:] @ t6) for h in su3_mats)
check(
    "Q4 complex structure at e0",
    lam > 0.1 * np.linalg.norm(t6) ** 2 / 6
    and np.linalg.norm(sq + lam * np.eye(6)) < TOL
    and tangent_comm < TOL,
    f"square = -{lam:.4f} * 1 on the tangent space, commutator with su(3) {tangent_comm:.1e}",
)

cent_g2 = null_space(np.vstack([comm_rows, phi_rows]))
check("control centraliser in g2", cent_g2.shape[1] == 0, f"dim {cent_g2.shape[1]}")

# spinor representation of so(7): X = sum_{i<j} X_ij E_ij maps to (1/4) sum X_ij [g_i, g_j]/2
sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.diag([1, -1]).astype(complex)
one = np.eye(2)


def kron3(a, b, c):
    return np.kron(np.kron(a, b), c)


gam = [
    kron3(sx, one, one),
    kron3(sy, one, one),
    kron3(sz, sx, one),
    kron3(sz, sy, one),
    kron3(sz, sz, sx),
    kron3(sz, sz, sy),
    kron3(sz, sz, sz),
]


def spin(x: np.ndarray) -> np.ndarray:
    return sum(x[i, j] * (gam[i] @ gam[j] - gam[j] @ gam[i]) / 4 for i, j in pairs)


h_u1 = spin(u1)
commutes = max(np.linalg.norm(h_u1 @ spin(h) - spin(h) @ h_u1) for h in su3_mats)
casimir = sum(spin(h) @ spin(h) for h in su3_mats)
w, v = np.linalg.eigh(-1j * h_u1)
rows = []
for value in sorted(set(np.round(w, 8))):
    block = v[:, np.isclose(w, value, atol=1e-6)]
    singlet = np.linalg.norm(casimir @ block) < 1e-8
    rows.append((float(value), block.shape[1], bool(singlet)))
scale = max(abs(r[0]) for r in rows)
pattern = [(round(r[0] / scale, 6), r[1], r[2]) for r in rows]
# the expected pattern was written knowing the branching it tests for
expected = [
    (-1.0, 1, True),
    (-0.333333, 3, False),
    (0.333333, 3, False),
    (1.0, 1, True),
]
check(
    "Q3 spinor weights",
    commutes < 1e-8 and pattern == expected,
    f"(weight/max, multiplicity, su3 singlet) = {pattern}",
)

print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)

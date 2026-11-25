"""Independent check of the 13D -> 4D chirality balance claim (own construction, numpy)."""

import itertools

import numpy as np

s0 = np.eye(2)
sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.array([[1, 0], [0, -1]], complex)


def kron(*a):
    r = np.eye(1)
    for m in a:
        r = np.kron(r, m)
    return r


def euclid_gammas(n):
    """2^(n//2)-dim Euclidean gammas for n = 2m or 2m+1."""
    m = n // 2
    gs = []
    for k in range(m):
        gs.append(kron(*([sz] * k + [sx] + [s0] * (m - k - 1))))
        gs.append(kron(*([sz] * k + [sy] + [s0] * (m - k - 1))))
    if n % 2:
        gs.append(kron(*([sz] * m)))
    return gs


def clifford_ok(gs):
    d = gs[0].shape[0]
    return all(
        np.allclose(a @ b + b @ a, 2 * (i == j) * np.eye(d))
        for (i, a), (j, b) in itertools.product(enumerate(gs), repeat=2)
    )


g4 = euclid_gammas(4)
g5 = g4[0] @ g4[1] @ g4[2] @ g4[3]  # chirality, g5^2 = 1
assert np.allclose(g5 @ g5, np.eye(4)) and all(
    np.allclose(g5 @ g + g @ g5, 0) for g in g4
)
g9 = euclid_gammas(9)
assert g9[0].shape == (16, 16) and clifford_ok(g9)
# 13D gammas: 4D ones act on the first factor, internal ones carry g5 (standard product construction)
G = [np.kron(g, np.eye(16)) for g in g4] + [np.kron(g5, g) for g in g9]
print("13 gammas, size", G[0].shape, "Clifford:", clifford_ok(G))
PL = np.kron((np.eye(4) + g5) / 2, np.eye(16))
PR = np.kron((np.eye(4) - g5) / 2, np.eye(16))
print("rank PL, PR:", np.linalg.matrix_rank(PL), np.linalg.matrix_rank(PR))
print(
    "internal gammas commute with 4D chirality:",
    all(np.allclose(PL @ g, g @ PL) for g in G[4:]),
)
# internal operator D9 (hermitian 16x16) with an exact 3-dim kernel; 13D operator at zero 4D momentum = g5 (x) D9
rng = np.random.default_rng(1)
U, _ = np.linalg.qr(rng.normal(size=(16, 16)) + 1j * rng.normal(size=(16, 16)))
ev = np.concatenate([np.zeros(3), rng.uniform(1, 3, 13) * rng.choice([-1, 1], 13)])
D9 = U @ np.diag(ev) @ U.conj().T
M = np.kron(g5, D9)
u, s, vh = np.linalg.svd(M)
ker = vh[np.sum(s > 1e-9) :].conj().T  # kernel basis, 64 x k
NL = np.linalg.matrix_rank(PL @ ker, tol=1e-9)
NR = np.linalg.matrix_rank(PR @ ker, tol=1e-9)
print(
    "kernel dim",
    ker.shape[1],
    " left components",
    NL,
    " right components",
    NR,
    " -> per internal zero mode L, R =",
    NL / 3,
    NR / 3,
)
# also: does chirality, as a D9-independent operator, ever distinguish internal states? chirality acts only on first factor
print(
    "chirality is (g5 x 1_16): commutes with every internal operator 1 x A:",
    np.allclose(
        np.kron(g5, np.eye(16)) @ np.kron(np.eye(4), D9),
        np.kron(np.eye(4), D9) @ np.kron(g5, np.eye(16)),
    ),
)

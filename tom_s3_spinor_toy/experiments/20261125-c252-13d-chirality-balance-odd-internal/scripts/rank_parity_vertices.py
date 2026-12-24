"""Signed L/R comparison of vertices with one 4D gamma and k internal gammas."""

import contextlib
import io
import itertools
import pathlib
import runpy

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    _ns = runpy.run_path(str(pathlib.Path(__file__).with_name("chir13.py")))
G, g4, g5 = _ns["G"], _ns["g4"], _ns["g5"]
# L/R bases of the 4D factor, paired by gamma^0 so that the internal identification is the same on both sides
w, v = np.linalg.eigh(g5)
uL = v[:, w > 0]
uR = g4[0] @ uL
assert np.allclose(g5 @ uL, uL) and np.allclose(g5 @ uR, -uR)
I16 = np.eye(16)


def bl(W, u):
    return np.kron(u, I16).conj().T @ W @ np.kron(u, I16)


rng = np.random.default_rng(0)
for k in range(
    6
):  # k internal gammas in the vertex  G^0 * (G^0 G^{a1..ak})  ->  T = G^{a1..ak}
    sets = list(itertools.combinations(range(9), k))[:10]
    T = sum(
        rng.normal()
        * (
            np.linalg.multi_dot([np.eye(64)] + [G[4 + a] for a in s])
            if s
            else np.eye(64)
        )
        for s in sets
    )
    W = G[0] @ (
        G[0] @ T
    )  # Gamma^0 times the vertex Gamma^0 T of the Dirac operator = T
    BL, BR = bl(W, uL), bl(W, uR)
    kind = (
        "vector (gL = gR)"
        if np.allclose(BL, BR, atol=1e-10)
        else ("axial (gL = -gR)" if np.allclose(BL, -BR, atol=1e-10) else "mixed")
    )
    print(f"vertex rank {1 + k} (k={k} internal gammas): {kind}")

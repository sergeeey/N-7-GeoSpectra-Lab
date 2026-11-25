"""C254 B2: chirality under conjugation in (1, D-1), and the top A-roof coefficient."""

import sys
from functools import reduce

import numpy as np
import sympy as sp

X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
ONE = np.eye(2)


def gammas(dim):
    n = dim // 2
    g = []
    for k in range(n):
        for p in (X, Y):
            g.append(reduce(np.kron, [Z] * k + [p] + [ONE] * (n - k - 1), np.eye(1)))
    g[0] = 1j * g[0]  # one generator squares to -1: signature (1, dim - 1)
    return g


def conjugation_action(dim):
    g = gammas(dim)
    one = np.eye(len(g[0]))
    for i, a in enumerate(g):
        for j, b in enumerate(g):
            want = (0 if i != j else (-2 if i == 0 else 2)) * one
            assert np.allclose(a @ b + b @ a, want)
    chi = reduce(np.matmul, g)
    chi = chi / np.sqrt(complex((chi @ chi)[0, 0]))
    real = [a for a in g if np.allclose(a.conj(), a)]
    imag = [a for a in g if np.allclose(a.conj(), -a)]
    assert len(real) + len(imag) == dim
    out = []
    for group in (real, imag):
        b_mat = reduce(np.matmul, group, one)
        for eta in (1, -1):
            if all(np.allclose(b_mat @ a.conj(), eta * a @ b_mat) for a in g):
                lhs = b_mat @ chi.conj()
                if np.allclose(lhs, chi @ b_mat):
                    out.append((eta, "preserves"))
                elif np.allclose(lhs, -chi @ b_mat):
                    out.append((eta, "flips"))
    return out


def top_ahat(form_degree):
    """Coefficient of x^(form_degree/2) in (x/2)/sinh(x/2): one nonzero curvature root."""
    x = sp.symbols("x")
    n = form_degree // 2
    return sp.series((x / 2) / sp.sinh(x / 2), x, 0, n + 1).removeO().coeff(x, n)


def main() -> int:
    ok = True
    for dim, expect in ((4, "flips"), (10, "preserves"), (12, "flips"), (14, "preserves")):
        res = conjugation_action(dim)
        good = bool(res) and all(r[1] == expect for r in res)
        ok &= good
        print(
            f"D={dim}: intertwiners (eta, action on chirality) = {res} expected {expect} -> "
            f"{'PASS' if good else 'FAIL'}"
        )
    c = top_ahat(16)
    ok &= c != 0
    print(f"A-roof, degree 16, one curvature root (x^8): {c} -> {'nonzero' if c != 0 else 'ZERO'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

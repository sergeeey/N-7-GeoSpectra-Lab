"""C256: algebraic inputs of the Dai-Freed argument for the C255 witness (exact, light).

Characters are Laurent polynomials stored as {weight: multiplicity}, weight = (n2, m1, m2, q):
SU(2) weight, two SU(3) weights, U(1) charge. ch_j is tested at random integer Chern roots.
"""

import json
import random
import sys
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import factorial
from pathlib import Path

import numpy as np

C255 = (
    Path(__file__).resolve().parents[2]
    / "20261125-c255-i16-anomaly-vs-chiral-index"
    / "scripts"
)
B = (1, 5, -7, -8, 9)
B_BAD = (1, 5, -7, -8, 8)


def add(*terms):
    out = Counter()
    for coeff, char in terms:
        for w, m in char.items():
            out[w] += coeff * m
    return {w: m for w, m in out.items() if m}


def mul(*chars):
    def two(a, b):
        out = Counter()
        for u, m in a.items():
            for v, n in b.items():
                out[tuple(i + j for i, j in zip(u, v, strict=True))] += m * n
        return {w: m for w, m in out.items() if m}

    return reduce(two, chars)


def u1(q):
    return {(0, 0, 0, q): 1}


ONE = u1(0)
DOUBLET = {(1, 0, 0, 0): 1, (-1, 0, 0, 0): 1}
TRIPLET = {(0, 1, 0, 0): 1, (0, 0, 1, 0): 1, (0, -1, -1, 0): 1}
A = add((1, DOUBLET), (-2, ONE))
V1 = add((1, u1(1)), (-1, u1(-1)))
S = add((1, u1(1)), (1, u1(-1)), (-2, ONE))


def conj(char):
    return {tuple(-i for i in w): m for w, m in char.items()}


def charge_odd(charges):
    return add(*[(1, u1(q)) for q in charges], *[(-1, u1(-q)) for q in charges])


def divide_by_v_in_s(w):
    """Write w = V1 * sum p_k S^k with integer p_k (w odd in L). Returns the list p."""
    rest, p = dict(w), {}
    while rest:
        top = max(k[3] for k in rest)
        coeff = rest[(0, 0, 0, top)]
        degree = top - 1
        p[degree] = coeff
        rest = add((1, rest), (-coeff, mul(V1, reduce(mul, [S] * degree, ONE))))
    return [p.get(k, 0) for k in range(max(p) + 1)]


def ch(char, root, j):
    return Fraction(
        sum(
            m * sum(a * b for a, b in zip(w, root, strict=True)) ** j
            for w, m in char.items()
        ),
        factorial(j),
    )


def low_ch_zero(char, roots, jmax=8):
    return all(ch(char, r, j) == 0 for r in roots for j in range(jmax + 1))


def c255_content(charges):
    """The character of the C255 witness, built from its list of 14D summands."""
    sys.path.insert(0, str(C255))
    from witness_i16 import witness

    terms = []
    for chirality, dim2, sign3, q in witness(charges):
        rep2 = DOUBLET if dim2 == 2 else ONE
        rep3 = TRIPLET if sign3 == 1 else conj(TRIPLET)
        terms.append((chirality, mul(rep2, rep3, u1(q))))
    return add(*terms)


def split(charges):
    """The decomposition of claim.md step 4 for the content a . 3 . w."""
    w = charge_odd(charges)
    p = divide_by_v_in_s(w)
    c = p[2] if len(p) > 2 else 0
    lead = mul(V1, S, S)
    v = mul(A, TRIPLET, w)
    t1 = mul(A, add((1, TRIPLET), (-3, ONE)), w)
    t2 = mul(A, add((1, w), (-c, lead)), add((3, ONE)))
    t3 = add((3 * c, mul(A, lead)))
    return v, p, c, t1, t2, t3


def intertwiners(dim):
    """Signs (e, r) with Bm conj(g) Bm^-1 = e g for all Euclidean gammas and Bm conj(Bm) = r."""
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    one = np.eye(2)
    n = dim // 2
    g = []
    for k in range(n):
        for pauli in (x, y):
            g.append(
                reduce(np.kron, [z] * k + [pauli] + [one] * (n - k - 1), np.eye(1))
            )
    g.append(reduce(np.kron, [z] * n, np.eye(1)))
    ident = np.eye(len(g[0]))
    for i, a in enumerate(g):
        for j, b in enumerate(g):
            assert np.allclose(a @ b + b @ a, 2 * (i == j) * ident)
    real = [a for a in g if np.allclose(a.conj(), a)]
    imag = [a for a in g if np.allclose(a.conj(), -a)]
    assert len(real) + len(imag) == dim
    found = set()
    for group in (real, imag):
        bm = reduce(np.matmul, group, ident)
        for e in (1, -1):
            if all(np.allclose(bm @ a.conj(), e * a @ bm) for a in g):
                square = bm @ bm.conj()
                r = 1 if np.allclose(square, ident) else -1
                assert np.allclose(square, r * ident)
                found.add((e, r))
    return sorted(found)


def main() -> int:
    rng = random.Random(256)
    roots = [tuple(rng.randint(-60, 60) for _ in range(4)) for _ in range(25)]
    v, p, c, t1, t2, t3 = split(B)
    res = {
        "K1_identity": add((1, v), (-1, t1), (-1, t2), (-1, t3)) == {},
        "K1_c_is_105": c == sum(q**5 for q in B) // 120 == 105,
        "K1_p0_p1_zero": p[0] == 0 and p[1] == 0,
        "K1_V_equals_C255_content": v == c255_content(B),
        "K2_t1_low_ch_zero": low_ch_zero(t1, roots),
        "K2_t2_low_ch_zero": low_ch_zero(t2, roots),
        "K2_t1_nonzero_at_9": any(ch(t1, r, 9) != 0 for r in roots),
        "K2_t3_anti_self_conjugate": conj(t3) == add((-1, t3)) and t3 != {},
        "V_even_ch_zero": all(ch(v, r, j) == 0 for r in roots for j in (0, 2, 4, 6, 8)),
    }
    # K3: the sign that the argument uses is e = -1 in dimension 15
    signs = {d: intertwiners(d) for d in (9, 11, 13, 15)}
    res["K3_dim15_anticommuting_intertwiner"] = any(e == -1 for e, _ in signs[15])
    res["K3_control_dim13_only_plus"] = all(e == 1 for e, _ in signs[13])
    # negative control: charges that are not anomaly-free break the filtration step
    _, p_bad, _, _, t2_bad, _ = split(B_BAD)
    res["Cbad_filtration_fails"] = not low_ch_zero(t2_bad, roots)
    # control that the method can refuse to certify: one SU(2) doublet (4D Witten anomaly)
    res["Cwitten_doublet_not_certified"] = (
        conj(DOUBLET) == DOUBLET and ch(DOUBLET, roots[0], 0) != 0
    )
    for key, val in res.items():
        print(f"{key}: {val}")
    print(f"w = v * sum p_k s^k, p = {p}")
    print(f"bad charges p = {p_bad}")
    print(f"intertwiner signs (e, B conj B) by dimension: {signs}")
    ok = all(res.values())
    print("ALL_PASS" if ok else "FAILED")
    Path(__file__).resolve().parent.parent.joinpath("results_c256.json").write_text(
        json.dumps({"checks": res, "p": p, "intertwiners": signs}, indent=1),
        encoding="utf-8",
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

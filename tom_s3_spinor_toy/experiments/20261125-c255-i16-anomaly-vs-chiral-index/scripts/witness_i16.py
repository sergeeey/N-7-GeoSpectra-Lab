"""C255: exact check of a 14D spin-1/2 content with I16 = 0 and a nonzero protected chiral index.

A degree-2k form is homogeneous of degree k in the Chern roots, so every identity is tested as the
coefficient of t^k after scaling random integer roots by t. Exact rational arithmetic.
"""

import json
import random
import sys
from fractions import Fraction
from math import factorial
from pathlib import Path

ORDER = 10  # powers of t kept
B = (1, 5, -7, -8, 9)
TRIALS = 20


def ahat_series(z_roots):
    """prod (z t / 2) / sinh(z t / 2) up to t^ORDER."""
    total = [Fraction(1)] + [Fraction(0)] * ORDER
    for z in z_roots:
        sinh_over_u = [Fraction(0)] * (ORDER + 1)
        for n in range(ORDER // 2 + 1):
            sinh_over_u[2 * n] = Fraction(z, 2) ** (2 * n) / factorial(2 * n + 1)
        inv = [Fraction(1)] + [Fraction(0)] * ORDER
        for k in range(1, ORDER + 1):
            inv[k] = -sum(sinh_over_u[i] * inv[k - i] for i in range(1, k + 1))
        total = [sum(total[i] * inv[k - i] for i in range(k + 1)) for k in range(ORDER + 1)]
    return total


def weights(field, x, y, f):
    """Chern roots of one 14D summand (dim of SU(2) rep, +1 for 3 or -1 for 3bar, U(1) charge)."""
    _, dim2, sign3, q = field
    w2 = (x, -x) if dim2 == 2 else (0,)
    w3 = (y[0], y[1], -y[0] - y[1])
    return [a + sign3 * b + q * f for a in w2 for b in w3]


def ch(content, x, y, f, k):
    """ch_k of V = sum of chirality * summand, as the coefficient of t^k."""
    return sum(
        Fraction(field[0] * sum(w**k for w in weights(field, x, y, f)), factorial(k))
        for field in content
    )


def i16(content, z, x, y, f):
    a = ahat_series(z)
    return sum(a[j] * ch(content, x, y, f, 8 - j) for j in range(9))


def witness(charges=B, singlets=True):
    """(chirality, SU(2) dim, 3 or 3bar, charge) for V = (2 - 1 - 1) x 3 x (B - Bbar)."""
    out = []
    for q in charges:
        for chirality, charge in ((1, q), (-1, -q)):
            out.append((chirality, 2, 1, charge))
            if singlets:
                out += [(-chirality, 1, 1, charge)] * 2
    return out


def net_index(content, k4, k6):
    """n_q: index on S^3 x S^1 x S^6 per U(1) charge; singlets give 0, 3bar flips the S^6 sign."""
    n = {}
    for chirality, dim2, sign3, q in content:
        n[q] = n.get(q, 0) + chirality * (k4 if dim2 == 2 else 0) * sign3 * k6
    return n


def chi(content, k4, k6):
    n = net_index(content, k4, k6)
    keys = sorted({abs(q) for q in n})
    return {q: n.get(q, 0) - n.get(-q, 0) for q in keys}


def canon(field):
    """Representation up to conjugation (the SU(2) factor is self-conjugate)."""
    _, dim2, sign3, q = field
    return min((dim2, sign3, q), (dim2, -sign3, -q))


def main() -> int:
    rng = random.Random(255)

    def point():
        z = [rng.randint(-40, 40) for _ in range(7)]
        return z, rng.randint(1, 40), (rng.randint(1, 40), rng.randint(1, 40)), rng.randint(1, 40)

    pts = [point() for _ in range(TRIALS)]
    v = witness()
    single = [(1, 2, 1, 1)]
    bad_b = witness((1, 5, -7, -8, 8))
    no_singlets = witness(singlets=False)
    relabelled = [(v[0][0], v[0][1], -v[0][2], -v[0][3])] + v[1:]
    flipped = [(-v[0][0],) + v[0][1:]] + v[1:]

    res = {}
    res["P1_i16_zero"] = all(i16(v, *p) == 0 for p in pts)
    res["P1_even_ch_zero"] = all(
        ch(v, x, y, f, k) == 0 for _, x, y, f in pts for k in (0, 2, 4, 6, 8)
    )
    both = v + [(c, d, -s, -q) for c, d, s, q in v]
    res["P2_VplusVbar_zero_below_10"] = all(
        ch(both, x, y, f, k) == 0 for _, x, y, f in pts for k in range(10)
    )
    res["P2_VplusVbar_degree10_nonzero"] = any(ch(both, x, y, f, 10) != 0 for _, x, y, f in pts)
    k4, k6 = 1, 1
    c = chi(v, k4, k6)
    n = net_index(v, k4, k6)
    moments = {m: sum(nq * q**m for q, nq in n.items()) for m in (0, 1, 3, 5)}
    res["P2_chi_equals_2k4k6_on_B"] = all(c[abs(q)] == (2 if q > 0 else -2) for q in B)
    res["P2_moments_0_1_3_zero_5_nonzero"] = (
        moments[0] == moments[1] == moments[3] == 0 and moments[5] != 0
    )
    pos = {canon(fl) for fl in v if fl[0] > 0}
    neg = {canon(fl) for fl in v if fl[0] < 0}
    res["P3_no_bare_mass"] = not (pos & neg)
    res["Cplus_single_weyl_anomalous"] = any(i16(single, *p) != 0 for p in pts)
    res["C1_bad_charges_anomalous"] = any(i16(bad_b, *p) != 0 for p in pts)
    res["C2_no_singlets_anomalous"] = any(i16(no_singlets, *p) != 0 for p in pts)
    res["C3_relabel_invariant"] = (
        all(i16(relabelled, *p) == 0 for p in pts) and chi(relabelled, k4, k6) == c
    )
    res["C4_flip_changes_chi"] = chi(flipped, k4, k6) != c

    components = {s: sum(d * 3 for ch_, d, _, _ in v if ch_ == s) for s in (1, -1)}
    for key, val in res.items():
        print(f"{key}: {val}")
    print(f"chi (k4=k6=1) per |q|, sign relative to +|q|: {c}")
    print(f"moments of n_q: {moments}")
    print(f"Weyl components by chirality: {components}")
    ok = all(res.values())
    print("ALL_PASS" if ok else "FAILED")
    Path(__file__).resolve().parent.parent.joinpath("results_c255.json").write_text(
        json.dumps(
            {"checks": res, "chi": c, "moments": moments, "components": components}, indent=1
        ),
        encoding="utf-8",
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

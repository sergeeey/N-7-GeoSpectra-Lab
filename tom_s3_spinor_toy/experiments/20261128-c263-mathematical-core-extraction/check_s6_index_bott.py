"""C263: the recorded S^6 index formula I(p,q) against the equal-rank index theorem on G2/SU(3).

Exact integer arithmetic. Weights are written in the basis of the two G2 fundamental weights
(w1 short, w2 long). SU(3) is the subgroup of the long roots. For an SU(3) irreducible representation
(p, q) the theorem (Bott; Landweber, math/0005056, Theorem 3) says: reflect mu + rho_H into the
dominant G2 chamber by w; the index is det(w) V_(w(mu+rho_H) - rho_G), or zero if the weight is
singular. The script compares the dimension with the formula recorded in the project,
I(p,q) = (p-q)(p+1)(q+1)(p+q+2)(p+2q+3)(2p+q+3)/120.

Scope: both sides are polynomials in (p, q), so the agreement is an algebraic identity between the
recorded formula and the Weyl dimension at the shifted weight. The overall sign is not tested: the
dual-spinor convention of the theorem and the exchange of p and q each flip it.
"""

import sys
from fractions import Fraction as F

# simple roots in the fundamental-weight basis: <root, simple coroot_i> (Cartan matrix of G2)
SHORT = (2, -1)
LONG = (-3, 2)


def add(u, v, k=1):
    return (u[0] + k * v[0], u[1] + k * v[1])


# positive roots as (coefficient of short, coefficient of long) in simple roots
POSITIVE = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)]


def is_long(root):
    return root in {(0, 1), (3, 1), (3, 2)}


def pairing(weight, root):
    """<weight, root^vee> for weight in the fundamental basis, root in the simple-root basis."""
    a, b = root
    # root^vee = (a |short|^2 short^vee + b |long|^2 long^vee) / |root|^2, |short|^2 = 1, |long|^2 = 3
    norm = 3 if is_long(root) else 1
    value = F(a * 1 * weight[0] + b * 3 * weight[1], norm)
    assert value.denominator == 1
    return int(value)


def to_weight(root):
    return add((0, 0), add((root[0] * SHORT[0], root[0] * SHORT[1]), LONG, root[1]))


# SU(3) = long roots; simple roots of that A2 are (0,1) and (3,1), their sum is (3,2)
H_SIMPLE = [(0, 1), (3, 1)]


def h_fundamental():
    """Fundamental weights of the long-root A2, found by solving the pairings exactly."""
    out = []
    for target in ((1, 0), (0, 1)):
        found = [
            (x, y)
            for x in range(-4, 5)
            for y in range(-4, 5)
            if (pairing((x, y), H_SIMPLE[0]), pairing((x, y), H_SIMPLE[1])) == target
        ]
        assert len(found) == 1, found
        out.append(found[0])
    return out


def make_dominant(weight):
    """Reflect into the dominant chamber with simple reflections; return (weight, sign)."""
    sign, w = 1, weight
    for _ in range(50):
        if w[0] < 0:
            w = add(w, SHORT, -w[0])
        elif w[1] < 0:
            w = add(w, LONG, -w[1])
        else:
            return w, sign
        sign = -sign
    raise RuntimeError("no dominant representative found")


def weyl_dim(lam):
    num, den = F(1), F(1)
    for root in POSITIVE:
        num *= pairing(add(lam, (1, 1)), root)
        den *= pairing((1, 1), root)
    value = num / den
    assert value.denominator == 1
    return int(value)


def bott_index(p, q):
    """Signed dimension of the G2 index representation and its highest weight."""
    w1, w2 = h_fundamental()
    v = add(add((0, 0), w1, p + 1), w2, q + 1)  # mu + rho_H
    dom, sign = make_dominant(v)
    if 0 in dom:
        return 0, None
    lam = (dom[0] - 1, dom[1] - 1)
    return sign * weyl_dim(lam), lam


def recorded(p, q):
    value = F(
        (p - q) * (p + 1) * (q + 1) * (p + q + 2) * (p + 2 * q + 3) * (2 * p + q + 3),
        120,
    )
    assert value.denominator == 1
    return int(value)


def main() -> int:
    results = []

    def check(name, ok, detail):
        results.append(bool(ok))
        print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")

    check(
        "root data",
        [to_weight(r) for r in ((1, 0), (0, 1))] == [SHORT, LONG]
        and [weyl_dim(w) for w in ((0, 0), (1, 0), (0, 1), (2, 0))] == [1, 7, 14, 27],
        "G2 dimensions 1, 7, 14, 27",
    )
    grid = [(p, q) for p in range(31) for q in range(31)]
    signs = {bott_index(p, q)[0] // recorded(p, q) for p, q in grid if p != q}
    same_dim = all(abs(bott_index(p, q)[0]) == abs(recorded(p, q)) for p, q in grid)
    check(
        "theorem equals formula",
        same_dim and len(signs) == 1,
        f"|index| = |I(p,q)| on {len(grid)} weights, one global sign {signs}",
    )
    weights_ok = all(bott_index(p, q)[1] == (p - q - 1, q) for p, q in grid if p > q)
    check("highest weight", weights_ok, "index representation is (p-q-1, q) for p > q")
    check(
        "zero set",
        all((bott_index(p, q)[0] == 0) == (p == q) for p, q in grid),
        "index vanishes exactly when p = q",
    )
    shown = {
        pq: (abs(bott_index(*pq)[0]), bott_index(*pq)[1])
        for pq in ((1, 0), (2, 0), (1, 1), (3, 0))
    }
    check(
        "recorded values",
        [shown[k][0] for k in ((1, 0), (2, 0), (1, 1), (3, 0))] == [1, 7, 0, 27],
        f"{shown}",
    )
    # negative control: without the shift by rho_H the agreement must fail
    w1, w2 = h_fundamental()

    def unshifted(p, q):
        dom, sign = make_dominant(add(add((0, 0), w1, p), w2, q))
        return 0 if 0 in dom else sign * weyl_dim((dom[0] - 1, dom[1] - 1))

    check(
        "control",
        any(abs(unshifted(p, q)) != abs(recorded(p, q)) for p, q in grid),
        "dropping rho_H breaks the equality",
    )
    print(f"{sum(results)}/{len(results)} PASS")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())

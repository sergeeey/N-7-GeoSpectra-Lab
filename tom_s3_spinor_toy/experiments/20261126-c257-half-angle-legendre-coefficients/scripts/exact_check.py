"""C257: exact rational check of the half-angle Legendre coefficients, l = 0..40.

With w = sqrt(1 + x), x = w^2 - 1, every integral over -1 <= x <= 1 becomes a polynomial integral
over 0 <= w <= sqrt(2), whose value is sqrt(2) times a rational number. No floating point is used.

I_l = int P_l w dx, J_l = int P_l / w dx, Q_l = int (1 - x) w P_l' dx.
Not covered here: the limit t -> -1 and the vanishing of end terms for symbolic l (analytic).
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

LMAX = 40


def add(a, b, scale=Fraction(1)):
    out = [Fraction(0)] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += scale * c
    return out


def mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[i + j] += c * d
    return out


def deriv(a):
    return [i * c for i, c in enumerate(a)][1:] or [Fraction(0)]


def legendre(lmax):
    polys = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    for n in range(1, lmax):
        high = mul([Fraction(0), Fraction(2 * n + 1, n + 1)], polys[n])
        polys.append(add(high, polys[n - 1], Fraction(-n, n + 1)))
    return polys


def compose(poly, inner):
    out = [Fraction(0)]
    for c in reversed(poly):
        out = add(mul(out, inner), [c])
    return out


def integral_to_root2(poly):
    """int_0^sqrt2 of a polynomial in w with even powers only, divided by sqrt(2)."""
    total = Fraction(0)
    for i, c in enumerate(poly):
        if c:
            assert i % 2 == 0, "odd power: value would not be sqrt(2) times a rational"
            total += c * Fraction(2 ** (i // 2), i + 1)
    return total


def integral_sym(poly):
    """int_-1^1 of a polynomial in x."""
    return sum(c * Fraction(2, i + 1) for i, c in enumerate(poly) if i % 2 == 0)


def main() -> int:
    x_of_w = [Fraction(-1), Fraction(0), Fraction(1)]
    one_minus_x2 = [Fraction(1), Fraction(0), Fraction(-1)]
    results = {}

    def note(key, ok):
        results[key] = results.get(key, True) and bool(ok)

    # derivative identity: d/dx = 1/(2w) d/dw, and (1 - x^2) w' = (2 - w^2) w / 2
    flux = [Fraction(0), Fraction(1), Fraction(0), Fraction(-1, 2)]  # w - w^3/2
    lhs_times_w = [c / 2 for c in deriv(flux)]  # w * d/dx(flux)
    rhs_times_w = [Fraction(1, 2), Fraction(0), Fraction(-3, 4)]  # 1/2 - 3 w^2/4
    note("derivative identity", add(lhs_times_w, rhs_times_w, Fraction(-1)) == [0, 0, 0])
    one_minus_x = add([Fraction(1)], x_of_w, Fraction(-1))  # 2 - w^2
    note("flux is (1-x^2) w'", [c / 2 for c in mul(one_minus_x, [0, Fraction(1)])] == flux)

    polys = legendre(LMAX + 1)
    for l in range(LMAX + 1):
        p = polys[l]
        dp = deriv(p)
        ode = add(deriv(mul(one_minus_x2, dp)), p, Fraction(l * (l + 1)))
        note("Legendre equation", not any(ode))
        in_w = compose(p, x_of_w)
        i_l = integral_to_root2(mul(in_w, [0, 0, Fraction(2)]))  # w * 2w dw
        j_l = integral_to_root2([2 * c for c in in_w])  # (1/w) * 2w dw
        sign = (-1) ** l
        denom = 4 * l * (l + 1) - 3
        note("J_l = (-1)^l 2 sqrt2/(2l+1)", j_l == Fraction(2 * sign, 2 * l + 1))
        note("-l(l+1) I = -3I/4 + J/2", -l * (l + 1) * i_l == Fraction(-3, 4) * i_l + j_l / 2)
        note("I_l = -2 J/((2l-1)(2l+3))", i_l == -2 * j_l / ((2 * l - 1) * (2 * l + 3)))
        note("norm Y_l0", Fraction(2 * l + 1, 2) * integral_sym(mul(p, p)) == 1)
        # c_l0 / sqrt(pi) = sqrt(2l+1) * (I/sqrt2); closed form 4(-1)^(l+1)/(sqrt(2l+1) D)
        note("c_l0 closed form", (2 * l + 1) * i_l == Fraction(-4 * sign, denom))
        if l == 0:
            note("l = 0 values", i_l == Fraction(4, 3) and j_l == 2)
            continue
        weight = Fraction(2 * l + 1, 2 * l * (l + 1))
        note("norm Y_l1", weight * integral_sym(mul(one_minus_x2, mul(dp, dp))) == 1)
        in_w_dp = compose(dp, x_of_w)
        q_l = integral_to_root2(mul(mul(one_minus_x, in_w_dp), [0, 0, Fraction(2)]))
        note("Q_l = 2 l(l+1) I_l", q_l == 2 * l * (l + 1) * i_l)
        # c_l1/sqrt(pi) = -sqrt((2l+1)/(l(l+1))) q ; 21.11 form 8(-1)^l sqrt(l(l+1))/(sqrt(2l+1) D)
        note("c_l1 closed form", -(2 * l + 1) * q_l == Fraction(8 * sign * l * (l + 1), denom))

    # negative control: the opposite sign of c_l1 must fail
    l = 3
    in_w_dp = compose(deriv(polys[l]), x_of_w)
    q_l = integral_to_root2(mul(mul(one_minus_x, in_w_dp), [0, 0, Fraction(2)]))
    note(
        "control: wrong sign rejected",
        -(2 * l + 1) * q_l != Fraction(-8 * (-1) ** l * l * (l + 1), 4 * l * (l + 1) - 3),
    )

    for key, ok in results.items():
        print(f"{'PASS' if ok else 'FAIL'}  {key}")
    ok = all(results.values())
    print(f"l = 0..{LMAX}: " + ("ALL_PASS" if ok else "FAILED"))
    Path(__file__).resolve().parent.parent.joinpath("results_c257.json").write_text(
        json.dumps({"lmax": LMAX, "checks": results}, indent=1), encoding="utf-8"
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

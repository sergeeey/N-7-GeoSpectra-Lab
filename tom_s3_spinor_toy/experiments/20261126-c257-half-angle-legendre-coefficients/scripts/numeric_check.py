"""C257: numerical check of the displayed identities against direct integrals, l = 0..30.

Not checked here: the limit t -> -1 as an analytic step (only the integral for |t| < 1 and the
resulting closed form).
"""

import sys
from math import factorial, pi, sqrt

import numpy as np
from scipy.special import eval_legendre, lpmv

n_x, n_w = np.polynomial.legendre.leggauss(600)
theta = (n_x + 1) * pi / 2
wt = n_w * pi / 2 * np.sin(theta)  # dx = sin(theta) dtheta
x = np.cos(theta)
g = np.sqrt(1 + x)
err = {}


def note(key, value):
    err[key] = max(err.get(key, 0.0), float(value))


def integral(values):
    return np.sum(wt * values)


# derivative identity of step 2, at interior points, by central differences of (1 - x^2) g'
h = 1e-5
for point in np.linspace(-0.9, 0.9, 19):

    def flux(u):
        return (1 - u * u) * 0.5 / sqrt(1 + u)

    lhs = (flux(point + h) - flux(point - h)) / (2 * h)
    note("derivative identity", abs(lhs - (-0.75 * sqrt(1 + point) + 0.5 / sqrt(1 + point))))
    # the identity (1-x) sqrt(1+x) = 2 (1-x^2) g'
    note("product identity", abs((1 - point) * sqrt(1 + point) - 2 * flux(point)))

for l in range(31):
    p = eval_legendre(l, x)
    a = integral(p * g)
    b = integral(p / g)
    b_formula = (-1) ** l * 2 * sqrt(2) / (2 * l + 1)
    note("B_l", abs(b - b_formula))
    note("parts: -l(l+1)A = -3A/4 + B/2", abs(-l * (l + 1) * a - (-0.75 * a + 0.5 * b)))
    note("A_l", abs(a - (-2 * b / ((2 * l - 1) * (2 * l + 3)))))
    y0 = sqrt((2 * l + 1) / (4 * pi)) * p
    note("norm Y_l0", abs(2 * pi * integral(y0**2) - 1))
    f_minus, f_plus = np.sqrt((1 + x) / 2), np.sqrt((1 - x) / 2)
    note(
        "half angles",
        max(
            np.max(np.abs(f_minus - np.cos(theta / 2))), np.max(np.abs(f_plus - np.sin(theta / 2)))
        ),
    )
    c0 = 2 * pi * integral(y0 * f_minus)
    note("c_l0 via A", abs(c0 - sqrt(pi * (2 * l + 1) / 2) * a))
    c0_formula = 4 * (-1) ** (l + 1) * sqrt(pi) / (sqrt(2 * l + 1) * (4 * l * (l + 1) - 3))
    note("c_l0 closed form", abs(c0 - c0_formula))
    for t in (-0.7, 0.4):
        value = integral(p / np.sqrt(1 - 2 * x * t + t * t))
        note("generating integral", abs(value - 2 * t**l / (2 * l + 1)))
    if l == 0:
        continue
    dp = -lpmv(1, l, x) / np.sqrt(1 - x * x)  # P_l'(x), Condon-Shortley convention of scipy
    ell = np.polynomial.legendre.Legendre.basis(l).deriv()(x)
    note("derivative of P_l", np.max(np.abs(dp - ell)) / (l * (l + 1)))
    y1 = -sqrt((2 * l + 1) / (4 * pi * l * (l + 1))) * np.sqrt(1 - x * x) * ell
    reference = sqrt((2 * l + 1) / (4 * pi) * factorial(l - 1) / factorial(l + 1)) * lpmv(1, l, x)
    note("Y_l1 formula", np.max(np.abs(y1 - reference)))
    note("norm Y_l1", abs(2 * pi * integral(y1**2) - 1))
    j = integral((1 - x) * g * ell)
    note("J = 2 l(l+1) A", abs(j - 2 * l * (l + 1) * a))
    c1 = 2 * pi * integral(y1 * f_plus)
    note("c_l1 via J", abs(c1 + sqrt(pi * (2 * l + 1) / (2 * l * (l + 1))) * j))
    note("c_l1 = -2 sqrt(l(l+1)) c_l0", abs(c1 + 2 * sqrt(l * (l + 1)) * c0))

for key, value in err.items():
    print(f"{key:34s} max error {value:.2e}")
limits = {"derivative identity": 1e-6}
ok = all(value < limits.get(key, 1e-10) for key, value in err.items())
print("ALL_PASS" if ok else "FAILED")
sys.exit(0 if ok else 1)

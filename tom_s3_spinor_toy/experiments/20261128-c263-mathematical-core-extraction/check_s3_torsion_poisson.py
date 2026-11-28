"""C263: shifted round-S^3 spectral sum against its leading Poisson terms, Gaussian cutoff only.

Spectrum: eigenvalues +-k + x with k = n + 3/2, each with multiplicity (n+1)(n+2), x = 3(t - 1/2).
g(u) = exp(-u^2), so the leading terms are L^3 sqrt(pi)/2 + L sqrt(pi) (x^2 - 1/4). The printed
differences are the remainder; no error bound is claimed here. Pure Python, double precision.
"""

from math import exp, pi, sqrt


def direct(x: float, lam: float, nmax: int = 400) -> float:
    total = 0.0
    for n in range(nmax):
        k = n + 1.5
        total += (
            (n + 1)
            * (n + 2)
            * (exp(-(((k + x) / lam) ** 2)) + exp(-(((-k + x) / lam) ** 2)))
        )
    return total


def formula(x: float, lam: float) -> float:
    return lam**3 * sqrt(pi) / 2 + lam * sqrt(pi) * (x * x - 0.25)


for lam in (1.0, 2.0, 5.0):
    worst = max(
        abs(direct(x, lam) - formula(x, lam)) for x in (-1.5, -0.7, 0.0, 0.4, 1.5, 2.2)
    )
    print(f"L={lam}: max |direct - leading terms| over 6 shifts = {worst:.3e}")
# negative control: dropping the -1/4 must show up
print(
    "control without -1/4:",
    f"{abs(direct(0.4, 5.0) - formula(0.4, 5.0) - 5.0 * sqrt(pi) / 4):.3e}",
)

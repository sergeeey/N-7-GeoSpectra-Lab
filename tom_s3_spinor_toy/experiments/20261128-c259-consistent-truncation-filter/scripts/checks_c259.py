"""C259 checks of S1: when is g(K_A, K_B) = x^T A^T B x constant on the unit sphere S^n?

K_A(x) = A x with A antisymmetric. The form x^T A^T B x is constant on the sphere iff the symmetric
part of A^T B is a multiple of the identity. T1-T8 below; each prints PASS or FAIL and the script
exits non-zero on any FAIL.
"""

import sys
from fractions import Fraction as F

import numpy as np

rng = np.random.default_rng(259)
results: list[bool] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")


def antisym(n: int) -> np.ndarray:
    m = rng.standard_normal((n, n))
    return m - m.T


def nonconstancy(a: np.ndarray, b: np.ndarray) -> float:
    """Norm of the traceless symmetric part of A^T B, relative to |A||B|; 0 iff constant."""
    s = (a.T @ b + b.T @ a) / 2
    s = s - np.trace(s) / len(s) * np.eye(len(s))
    return float(np.linalg.norm(s) / (np.linalg.norm(a) * np.linalg.norm(b)))


def sphere_spread(a: np.ndarray, samples: int = 4000) -> float:
    """Direct evaluation: relative spread of |A x|^2 over random points of the unit sphere."""
    x = rng.standard_normal((samples, len(a)))
    x /= np.linalg.norm(x, axis=1)[:, None]
    v = np.sum((x @ a.T) ** 2, axis=1)
    return float((v.max() - v.min()) / v.max())


# T1: every A in so(7) is singular, and |A x|^2 is not constant on S^6
smallest, spreads, forms = [], [], []
for _ in range(500):
    a = antisym(7)
    ev = np.linalg.eigvalsh(a.T @ a)
    smallest.append(ev[0] / ev[-1])
    forms.append(nonconstancy(a, a))
for _ in range(20):
    spreads.append(sphere_spread(antisym(7)))
check(
    "T1 so(7) on S^6",
    max(map(abs, smallest)) < 1e-12 and min(forms) > 1e-3 and min(spreads) > 0.5,
    f"max |lambda_min/lambda_max| = {max(map(abs, smallest)):.1e}, "
    f"min traceless part = {min(forms):.3f}, min spread = {min(spreads):.3f}",
)

# self-dual and anti-self-dual bases of so(4)
EPS = {(0, 1): (2, 3, 1), (0, 2): (1, 3, -1), (0, 3): (1, 2, 1)}


def e(i: int, j: int) -> np.ndarray:
    m = np.zeros((4, 4))
    m[i, j], m[j, i] = 1.0, -1.0
    return m


plus = [e(*p) + s * e(k, m) for p, (k, m, s) in EPS.items()]
minus = [e(*p) - s * e(k, m) for p, (k, m, s) in EPS.items()]


def combo(basis: list[np.ndarray]) -> np.ndarray:
    return sum(c * b for c, b in zip(rng.standard_normal(3), basis))


closed = max(
    np.linalg.norm(x @ y - y @ x - sum(np.sum((x @ y - y @ x) * b) / np.sum(b * b) * b for b in bs))
    for bs in (plus, minus)
    for x in bs
    for y in bs
)
cross = max(np.linalg.norm(x @ y - y @ x) for x in plus for y in minus)
check(
    "T2 two commuting su(2)",
    closed < 1e-12 and cross < 1e-12,
    f"closure {closed:.1e}, [+,-] {cross:.1e}",
)

# T3: within one factor every pair gives a constant
worst = max(nonconstancy(combo(bs), combo(bs)) for bs in (plus, minus) for _ in range(200))
check("T3 one factor constant", worst < 1e-12, f"max traceless part = {worst:.1e}")

# T4: mixed pairs and mixed generators are not constant
mixed_pair = min(nonconstancy(combo(plus), combo(minus)) for _ in range(200))
mixed_one = min(sphere_spread(combo(plus) + combo(minus)) for _ in range(20))
check(
    "T4 both factors not constant",
    mixed_pair > 0.1 and mixed_one > 1e-3,
    f"min traceless part of (+,-) pair = {mixed_pair:.3f}, min spread of A+ + A- = {mixed_one:.4f}",
)

# T5 positive control for the direct evaluation: a constant-length field on S^3 has zero spread
flat = max(sphere_spread(combo(plus)) for _ in range(20))
check("T5 positive control", flat < 1e-12, f"max spread for A in one factor = {flat:.1e}")

# T6 negative control: a generic element of so(4) must fail the constancy test
generic = min(nonconstancy(a, a) for a in (antisym(4) for _ in range(200)))
check(
    "T6 negative control", generic > 1e-6, f"min traceless part for generic so(4) = {generic:.2e}"
)

# T7: a generator (A, B) of so(4) + so(7) has constant length only if B = 0
x = rng.standard_normal((4000, 4))
x /= np.linalg.norm(x, axis=1)[:, None]
z = rng.standard_normal((4000, 7))
z /= np.linalg.norm(z, axis=1)[:, None]
spread_with_b, spread_without_b = [], []
for _ in range(20):
    a, b = combo(plus), antisym(7)
    for bb, out in ((b, spread_with_b), (0 * b, spread_without_b)):
        v = np.sum((x @ a.T) ** 2, axis=1) + np.sum((z @ bb.T) ** 2, axis=1)
        out.append(float((v.max() - v.min()) / v.max()))
check(
    "T7 diagonal generators",
    min(spread_with_b) > 0.1 and max(spread_without_b) < 1e-12,
    f"min spread with B != 0 = {min(spread_with_b):.3f}, max with B = 0 = {max(spread_without_b):.1e}",
)

# T8: exact ratios m^2 / H^2 of the degree-two (spin-two) modes in the control model, in units of L
L = F(1)
inv_r3, inv_r6, hubble2 = L / 11, 2 * L / 55, 2 * L / 33
einstein = 2 * L / 11
ok_background = 2 * inv_r3 == einstein and 5 * inv_r6 == einstein and 3 * hubble2 == einstein
m3 = 2 * (2 + 3 - 1) * inv_r3 / hubble2
m6 = 2 * (2 + 6 - 1) * inv_r6 / hubble2
check(
    "T8 mass ratios",
    ok_background and m3 == F(12) and m6 == F(42, 5),
    f"m^2/H^2 = {m3} on S^3 and {m6} on S^6",
)

print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)

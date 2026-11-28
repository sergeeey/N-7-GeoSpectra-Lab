"""C258 checks T1-T5. Single process, light load. Writes ../results_c258.json."""

import itertools
import json
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import quad

results = {}


def report(name, ok, detail):
    results[name] = {"ok": bool(ok), "detail": detail}
    print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}")


# T1: sum over a = 1..n+1 of d^2/dt^2 h^(-k) at t = 0, using sum x_a^2 = 1
t, x, k, n = sp.symbols("t x k n")
second = sp.expand(sp.simplify(sp.diff((sp.cosh(t) + x * sp.sinh(t)) ** (-k), t, 2).subs(t, 0)))
summed = sp.expand(second.coeff(x, 2) + (n + 1) * second.subs(x, 0))
report("T1_identity", sp.simplify(summed - k * (k - n)) == 0, f"sum = {sp.factor(summed)}")
values = {
    f"n={m}": {
        "MM": int(summed.subs({k: m, n: m})),
        "MS": int(summed.subs({k: m - 2, n: m})),
        "SS": int(summed.subs({k: m - 4, n: m})),
    }
    for m in (3, 4, 5, 6, 7)
}
report(
    "T1_signs",
    all(values[f"n={m}"]["SS"] < 0 and values[f"n={m}"]["MS"] < 0 for m in (5, 6, 7))
    and values["n=3"]["SS"] > 0
    and values["n=4"]["SS"] == 0,
    json.dumps(values),
)


# T2: the dilation of S^n towards the pole e_1 and its conformal factor
def dilation(p, s):
    pole = np.zeros_like(p)
    pole[0] = 1.0
    x1 = p[0]
    perp = p - x1 * pole
    den = np.cosh(s) + x1 * np.sinh(s)
    return (np.sinh(s) + x1 * np.cosh(s)) / den * pole + perp / den


rng = np.random.default_rng(258)
good = bad = 0.0
for _ in range(40):
    p = rng.standard_normal(7)
    p /= np.linalg.norm(p)
    s = rng.uniform(-1.2, 1.2)
    frame = np.linalg.qr(np.column_stack([p, rng.standard_normal((7, 6))]))[0][:, 1:]
    eps = 1e-6
    push = np.column_stack(
        [
            (
                dilation(np.cos(eps) * p + np.sin(eps) * v, s)
                - dilation(np.cos(eps) * p - np.sin(eps) * v, s)
            )
            / (2 * eps)
            for v in frame.T
        ]
    )
    gram = push.T @ push
    h = np.cosh(s) + p[0] * np.sinh(s)
    good = max(good, np.abs(gram - np.eye(6) / h**2).max())
    bad = max(bad, np.abs(gram - np.eye(6) / h).max())
report("T2_conformal_factor", good < 1e-6 and bad > 1e-2, f"err h^-2 {good:.2e}, h^-1 {bad:.2e}")


# T3: finite deformation for constant |F_SS|: E(t)/E(0)
def ratio(m, s):
    w = lambda y: (1 - y * y) ** ((m - 2) / 2)
    top = quad(lambda y: (np.cosh(s) + y * np.sinh(s)) ** (-(m - 4)) * w(y), -1, 1)[0]
    return top / quad(w, -1, 1)[0]


r6 = {s: ratio(6, s) for s in (0.25, 0.5, 1.0, 2.0)}
r3 = {s: ratio(3, s) for s in (0.25, 0.5, 1.0, 2.0)}
step = 1e-3
curv = (ratio(6, step) - 2 + ratio(6, -step)) / step**2
report(
    "T3_finite_deformation",
    all(v < 1 for v in r6.values())
    and all(v > 1 for v in r3.values())
    and abs(curv - (-8 / 7)) < 1e-4,
    f"n=6 {r6}; n=3 {r3}; curvature {curv:.6f} (identity: -8/7)",
)

# T4, T5: added term omega ^ tr(F ^ F) on R^6
pairs = list(itertools.combinations(range(6), 2))


def perm_sign(seq):
    sign = 1
    seq = list(seq)
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                sign = -sign
    return sign


def wedge(a, b):
    """Forms as {sorted index tuple: coefficient}."""
    out = {}
    for ia, va in a.items():
        for ib, vb in b.items():
            if set(ia) & set(ib):
                continue
            key = tuple(sorted(ia + ib))
            out[key] = out.get(key, 0) + perm_sign(ia + ib) * va * vb
    return out


top = (0, 1, 2, 3, 4, 5)
omega = {(0, 1): 1.0, (2, 3): 1.0, (4, 5): 1.0}
op = np.array(
    [[wedge(omega, wedge({a: 1.0}, {b: 1.0})).get(top, 0.0) for b in pairs] for a in pairs]
)
eig = np.linalg.eigvalsh(op)
spectrum = {int(v): int((np.abs(eig - v) < 1e-9).sum()) for v in (-1, 1, 2)}
plus = np.linalg.eigvalsh(np.eye(15) + op)
minus = np.linalg.eigvalsh(np.eye(15) - op)
report(
    "T4_added_term",
    spectrum == {-1: 8, 1: 6, 2: 1} and plus.min() > -1e-9 and minus.min() < -0.5,
    f"spectrum {spectrum}; min(1+op) {plus.min():.2e}; control min(1-op) {minus.min():.2f}",
)

vals, vecs = np.linalg.eigh(op)
kernel = vecs[:, np.abs(vals + 1) < 1e-9]
J = np.zeros((6, 6))
for i, j in omega:
    J[i, j], J[j, i] = 1.0, -1.0
comm = 0.0
for col in kernel.T:
    m = np.zeros((6, 6))
    for (i, j), c in zip(pairs, col, strict=True):
        m[i, j], m[j, i] = c, -c
    comm = max(comm, np.abs(m @ J - J @ m).max(), abs(np.trace(J @ m)))
# Omega = (e1 + i e2) ^ (e3 + i e4) ^ (e5 + i e6)
Omega = {(): 1.0 + 0j}
for a in (0, 2, 4):
    Omega = wedge(Omega, {(a,): 1.0, (a + 1,): 1j})


def omega_wedge_norm(coeffs):
    two = {p: complex(c) for p, c in zip(pairs, coeffs, strict=True)}
    return max(
        (
            abs(v)
            for part in ("real", "imag")
            for v in wedge({k_: getattr(v_, part) for k_, v_ in Omega.items()}, two).values()
        ),
        default=0.0,
    )


on_kernel = max(omega_wedge_norm(col) for col in kernel.T)
generic = omega_wedge_norm(rng.standard_normal(15))
report(
    "T5_instanton_equations",
    comm < 1e-9 and on_kernel < 1e-9 and generic > 1e-2,
    f"su(3) test {comm:.1e}; Omega^beta on kernel {on_kernel:.1e}; generic {generic:.2f}",
)

out = Path(__file__).resolve().parent.parent / "results_c258.json"
out.write_text(json.dumps(results, indent=1), encoding="utf-8")
print("all PASS" if all(v["ok"] for v in results.values()) else "SOME FAIL")

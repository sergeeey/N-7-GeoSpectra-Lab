"""C250: exact SymPy check of the SU(2)_L x SU(2)_R Casimirs on a separable scalar on S^3.

Hopf coordinates on the unit S^3, metric g = da^2 + sin^2 a dth^2 + cos^2 a dtt^2.
Generators J_k (k = 1, 2, 3) for each factor are first-order operators; the script checks
that their vector parts are Killing fields of g, that they close into su(2) + su(2), and then
derives the alpha-equation of J^2 on phi = A(a) exp(i[mR(th + tt) + mL(th - tt)]).
Positive control: x4 = cos a cos tt (j_L = j_R = 1/2). Negative control: the same equation
without the first-derivative term must fail on that harmonic.
Run: python -I scalar_casimir_alpha_ode.py
"""

import sys

import sympy as sp

a, th, tt = sp.symbols("alpha theta thetat", real=True)
mR, mL, j = sp.symbols("m_R m_L j")
I = sp.I
N_PASS = 0


def check(label, truth):
    global N_PASS
    # WHY: exit non-zero instead of assert, which python -O strips
    if not truth:
        print("FAIL", label)
        sys.exit(1)
    N_PASS += 1
    for k, v in enumerate(NUMERIC_ONLY):
        if v == "":
            NUMERIC_ONLY[k] = label
    print("PASS", label)


NUMERIC_ONLY = []
T = sp.symbols("t", positive=True)


def rat0(e):
    """Symbolic zero test for expressions in alpha only: t = tan(a/2) makes them rational."""
    r = sp.expand_trig(e.rewrite(sp.sin).rewrite(sp.cos))
    r = r.subs({sp.sin(a): 2 * T / (1 + T**2), sp.cos(a): (1 - T**2) / (1 + T**2)})
    return sp.cancel(sp.together(r)) == 0


def is0(e, label=""):
    e = sp.simplify(e)
    if e == 0 or sp.simplify(e.rewrite(sp.exp)) == 0:
        return True
    NUMERIC_ONLY.append(label)
    pts = [(0.31, 0.7, 1.3), (0.9, 2.1, -0.4), (1.27, -1.1, 0.5)]
    return all(abs(complex(e.subs({a: p, th: q, tt: r}).evalf())) < 1e-12 for p, q, r in pts)


def vec(group, k):
    """Components (a, th, tt) of the vector field X with J = (i/2) X (k=1,2) or J3 = -(i/2) X."""
    s = 1 if group == "R" else -1
    ph = th + tt if group == "R" else th - tt
    if k == 1:
        return (sp.sin(ph), sp.cos(ph) * sp.cot(a), -s * sp.cos(ph) * sp.tan(a))
    if k == 2:
        return (-sp.cos(ph), sp.sin(ph) * sp.cot(a), -s * sp.sin(ph) * sp.tan(a))
    return (sp.Integer(1) * 0, sp.Integer(1), sp.Integer(s))


def J(group, k, f):
    X = vec(group, k)
    d = X[0] * sp.diff(f, a) + X[1] * sp.diff(f, th) + X[2] * sp.diff(f, tt)
    return I / 2 * d if k in (1, 2) else -I / 2 * d


coords = (a, th, tt)
G = sp.diag(1, sp.sin(a) ** 2, sp.cos(a) ** 2)
for grp in "RL":
    for k in (1, 2, 3):
        X = vec(grp, k)
        lie = sp.zeros(3, 3)
        for m in range(3):
            for n in range(3):
                lie[m, n] = sum(X[p] * sp.diff(G[m, n], coords[p]) for p in range(3)) + sum(
                    G[p, n] * sp.diff(X[p], coords[m]) + G[m, p] * sp.diff(X[p], coords[n])
                    for p in range(3)
                )
        check(f"Killing {grp}{k}", all(is0(z) for z in lie))

g = sp.Function("g")(a, th, tt)
for grp in "RL":
    for i, jj, k in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
        check(f"[J{i},J{jj}] = iJ{k} ({grp})", is0(J(grp, i, J(grp, jj, g)) - J(grp, jj, J(grp, i, g)) - I * J(grp, k, g)))
for i in (1, 2, 3):
    for k in (1, 2, 3):
        check(f"[J{i}R, J{k}L] = 0", is0(J("R", i, J("L", k, g)) - J("L", k, J("R", i, g))))

A = sp.Function("A")(a)
chi = sp.exp(I * (mR * (th + tt) + mL * (th - tt)))
phi = A * chi
casR = sp.expand(sum(J("R", k, J("R", k, phi)) for k in (1, 2, 3)) / chi)
casL = sp.expand(sum(J("L", k, J("L", k, phi)) for k in (1, 2, 3)) / chi)
check("J_R^2 = J_L^2 on the separable scalar (forces j_L = j_R)", is0(casR - casL))
V = (mR + mL) ** 2 / sp.sin(a) ** 2 + (mR - mL) ** 2 / sp.cos(a) ** 2 - 4 * j * (j + 1)
full = A.diff(a, 2) + (sp.cot(a) - sp.tan(a)) * A.diff(a) - V * A
check("-4 (J^2 - j(j+1)) phi / chi = A'' + (cot a - tan a) A' - V A", is0(-4 * (casR - j * (j + 1) * A) - full))
Vsq = ((mR + mL) * sp.cot(a) - (mR - mL) * sp.tan(a)) ** 2 + 4 * mR**2 - 4 * j * (j + 1)
diff_br = sp.expand(Vsq - V)
check(
    "V equals the squared-bracket form, symbolic in mR, mL, j (t = tan(a/2))",
    all(rat0(c) for c in sp.Poly(diff_br, mR, mL, j).coeffs()),
)
check("cot a - tan a = 2 cot 2a (symbolic, t = tan(a/2))", rat0(sp.cot(a) - sp.tan(a) - 2 * sp.cot(2 * a)))

# positive control: x4 = cos a cos tt = cos a (e^{i tt} + e^{-i tt})/2 ; e^{i tt} has mR = 1/2, mL = -1/2
x4 = sp.cos(a) * sp.cos(tt)
check("positive control: J_R^2 x4 = (3/4) x4", is0(sum(J("R", k, J("R", k, x4)) for k in (1, 2, 3)) - sp.Rational(3, 4) * x4))
Ac = sp.cos(a)
sub = {mR: sp.Rational(1, 2), mL: sp.Rational(-1, 2), j: sp.Rational(1, 2)}
check("positive control: full alpha-equation holds for A = cos a", is0(full.subs(sub).subs(A, Ac).doit()))
nodrv = (A.diff(a, 2) - V * A).subs(sub).subs(A, Ac).doit()
check("negative control: without the A' term the equation fails for A = cos a", not is0(nodrv))
print("residual without A' term, A = cos a:", sp.simplify(nodrv))

# Liouville form B = sqrt(sin a cos a) A removes A' but changes the potential
B = sp.Function("B")(a)
w = 1 / sp.sqrt(sp.sin(a) * sp.cos(a))
lv = sp.expand(full.subs(A, B * w).doit() / w)
check("Liouville form: no B' term", is0(lv.coeff(B.diff(a))))
extra = sp.simplify(lv.coeff(B) + V)
check(
    "Liouville form: B'' = [V - 1 - 1/sin^2(2a)] B (symbolic, t = tan(a/2))",
    rat0(extra - 1 - 1 / sp.sin(2 * a) ** 2),
)
print("extra potential subtracted from V in the B-equation:", sp.trigsimp(extra))
print("checks that passed only by the three-point numeric fallback:", NUMERIC_ONLY or "none")
print(f"{N_PASS} checks passed")
print("ALL_PASS")

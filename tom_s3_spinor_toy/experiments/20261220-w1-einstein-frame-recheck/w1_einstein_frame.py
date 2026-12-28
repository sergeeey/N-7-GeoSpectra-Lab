"""W1: Einstein-frame potential on M4 x S^3 x S^6, derived two ways. See claim.md."""

import json
from math import exp, gamma, log, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, fsolve, minimize_scalar

OUT = Path(__file__).with_name("results_w1.json")


def unit_volume(n: int) -> float:
    return 2 * pi ** ((n + 1) / 2) / gamma((n + 1) / 2)


# Method 1: D-dimensional Einstein equations (no reduction, no Weyl factor).
def field_equations(vars_, dims, charges):
    """Residuals of R_MN = T_MN - g T/(D-2) for M4 x product of spheres with one flux each."""
    r4, *radii = vars_
    blocks = [4, *dims]
    f2 = [(q / (unit_volume(n) * r**n)) ** 2 for n, r, q in zip(dims, radii, charges)]
    total = sum(f2)
    # T_MN = (1/2) F_M.F_N/(p-1)! - (1/4) g |F|^2 summed over fluxes; value per block
    t_vals = [-0.25 * total] + [0.5 * f - 0.25 * total for f in f2]
    trace = sum(d * t for d, t in zip(blocks, t_vals))
    dim_total = sum(blocks)
    ricci = [r4 / 4] + [(n - 1) / r**2 for n, r in zip(dims, radii)]
    return [ric - (t - trace / (dim_total - 2)) for ric, t in zip(ricci, t_vals)]


# Method 2: reduced potential. power = 2 is the claim, power = 1 is the project's convention.
def potential(logr, dims, charges, v0, power=2):
    radii = [exp(x) for x in logr]
    vol = 1.0
    for n, r in zip(dims, radii):
        vol *= unit_volume(n) * r**n
    u = 0.0
    for n, r, q in zip(dims, radii, charges):
        u += -n * (n - 1) / r**2 + 0.5 * (q / (unit_volume(n) * r**n)) ** 2
    return (v0 / vol) ** power * vol * u


def gradient(fun, x, h=1e-5):
    x = np.asarray(x, float)
    out = []
    for i in range(len(x)):
        e = np.zeros_like(x)
        e[i] = h
        out.append((fun(x - 2 * e) - 8 * fun(x - e) + 8 * fun(x + e) - fun(x + 2 * e)) / (12 * h))
    return np.array(out)


def hessian(fun, x, h=1e-4):
    x = np.asarray(x, float)
    return np.array(
        [(gradient(fun, x + h * e) - gradient(fun, x - h * e)) / (2 * h) for e in np.eye(len(x))]
    )


def solve_field_equations(dims, charges):
    """Multi-start Newton in log radii; returns distinct solutions [(r4, radii...)]."""
    found = []

    def res(z):
        return field_equations([z[0], *np.exp(z[1:])], dims, charges)

    for start in np.linspace(-3.0, 2.0, 11):
        for shift in (-0.8, 0.0, 0.8):
            radii0 = np.array([start + shift * i for i in range(len(dims))])
            for r4_0 in (-1.0, -100.0):
                z0 = np.concatenate([[r4_0], radii0])
                z, _, ier, _ = fsolve(res, z0, full_output=True, xtol=1e-13)
                if ier != 1 or np.any(np.abs(z[1:]) > 8):
                    continue
                scale = max(1.0, sum((n - 1) * exp(-2 * x) for n, x in zip(dims, z[1:])))
                if max(abs(v) for v in res(z)) / scale > 1e-9:
                    continue
                if not any(np.allclose(z[1:], s[1:], atol=1e-5) for s in found):
                    found.append(z)
    return found


def analyse(dims, charges):
    rows = []
    for z in solve_field_equations(dims, charges):
        logr = z[1:]
        vol = 1.0
        for n, x in zip(dims, logr):
            vol *= unit_volume(n) * exp(n * x)

        def reduced(y, vol=vol):
            return potential(y, dims, charges, vol, 2) / vol

        def wrong(y, vol=vol):
            return potential(y, dims, charges, vol, 1)

        value = reduced(logr)
        kinetic = np.diag([float(n) for n in dims]) + np.outer(dims, dims) / 2
        hess = hessian(reduced, logr)
        mass2 = np.linalg.eigvals(0.5 * np.linalg.solve(kinetic, hess)).real
        l2 = -6 / value if value < 0 else None
        rows.append(
            {
                "radii": [float(exp(x)) for x in logr],
                "R4_field_eqs": float(z[0]),
                "Vc_reduced": float(value),
                "R4_minus_2Vc": float(z[0] - 2 * value),
                "grad_V2_rel": float(np.max(np.abs(gradient(reduced, logr))) / abs(value)),
                "grad_V1_rel": float(np.max(np.abs(gradient(wrong, logr))) / abs(wrong(logr))),
                "m2": sorted(float(m) for m in mass2),
                "m2L2": sorted(float(m) * l2 for m in mass2) if l2 else None,
            }
        )
    return rows


def scale_separation_check(n=2001):
    """All S^3 x S^6 two-flux solutions, parametrised by t = f6^2/f3^2 (added after the run).

    Solving the field equations for f3^2 = 1: 2/r3^2 = (9 - 5t)/22, 5/r6^2 = (3t - 1)/11,
    R4 = -(4 + 10t)/11, so radii are real only for 1/3 < t < 9/5.
    """
    worst, low3, low6 = 0.0, np.inf, np.inf
    for t in np.linspace(1 / 3, 9 / 5, n)[1:-1]:
        r3, r6 = sqrt(44 / (9 - 5 * t)), sqrt(55 / (3 * t - 1))
        r4 = -(4 + 10 * t) / 11
        q3 = unit_volume(3) * r3**3
        q6 = sqrt(t) * unit_volume(6) * r6**6
        worst = max(worst, max(abs(v) for v in field_equations([r4, r3, r6], [3, 6], [q3, q6])))
        low3, low6 = min(low3, abs(r4) * r3**2), min(low6, abs(r4) * r6**2)
    return {"max_residual": worst, "inf_R4_r3sq": low3, "inf_R4_r6sq": low6}


def family_stability(n=401):
    """Added after blind review: homogeneous m^2 L^2 and Q6/Q3^(5/2) along the whole family."""
    dims = [3, 6]
    kinetic = np.diag([3.0, 6.0]) + np.outer(dims, dims) / 2
    m2l2, ratios = [], []
    for t in np.linspace(1 / 3, 9 / 5, n)[1:-1]:
        r3, r6 = sqrt(44 / (9 - 5 * t)), sqrt(55 / (3 * t - 1))
        q3 = unit_volume(3) * r3**3
        q6 = sqrt(t) * unit_volume(6) * r6**6
        logr = np.log([r3, r6])
        vol = unit_volume(3) * r3**3 * unit_volume(6) * r6**6

        def reduced(y, vol=vol, charges=(q3, q6)):
            return potential(y, dims, charges, vol, 2) / vol

        value = reduced(logr)
        mass2 = np.linalg.eigvals(0.5 * np.linalg.solve(kinetic, hessian(reduced, logr))).real
        m2l2 += [float(m) * (-6 / value) for m in mass2]
        ratios.append(q6 / q3**2.5)
    return {
        "min_m2L2": min(m2l2),
        "max_m2L2": max(m2l2),
        "charge_ratio_strictly_decreasing": bool(np.all(np.diff(ratios) < 0)),
        "charge_ratio_range": [float(ratios[-1]), float(ratios[0])],
    }


def solution_at_published_radius(r6=1.179, c=0.986):
    """Charges that put a classical stationary point at the published radius (added after review)."""
    r3 = c * r6**2
    a, b = 44 / r3**2, 55 / r6**2  # a = s(9 - 5t), b = s(3t - 1) with s = f3^2, st = f6^2
    s = (3 * a + 5 * b) / 22
    t = (b / s + 1) / 3
    q3 = sqrt(s) * unit_volume(3) * r3**3
    q6 = sqrt(s * t) * unit_volume(6) * r6**6
    r4 = -s * (4 + 10 * t) / 11
    residual = max(abs(v) for v in field_equations([r4, r3, r6], [3, 6], [q3, q6]))
    return {
        "r3": r3,
        "r6": r6,
        "f3_sq": s,
        "f6_sq": s * t,
        "Q3": q3,
        "Q6": q6,
        "R4": r4,
        "residual": residual,
    }


def path_potential(r6, curvature=True, c=0.986):
    r3 = c * r6**2
    vol3, vol6 = unit_volume(3) * r3**3, unit_volume(6) * r6**6
    u = 0.5 / vol3**2 + 0.5 / vol6**2
    if curvature:
        u += -6 / r3**2 - 30 / r6**2
    return u / (vol3 * vol6)


def local_minima(fun, lo, hi, n=4000):
    xs = np.linspace(lo, hi, n)
    ys = np.array([fun(x) for x in xs])
    out = []
    for i in range(1, n - 1):
        if ys[i] < ys[i - 1] and ys[i] < ys[i + 1]:
            res = minimize_scalar(fun, bounds=(xs[i - 1], xs[i + 1]), method="bounded")
            out.append(float(res.x))
    return out


def np_ansatz_minimum(p, lam=1 / 3, rstar=1.090):
    def dv(r):
        f = 1 - exp(lam * (1 / rstar**2 - 1 / r**2))
        df = -exp(lam * (1 / rstar**2 - 1 / r**2)) * 2 * lam / r**3
        return df * r - p * f

    return brentq(dv, rstar * 1.0001, rstar * 1.4)


def g62_potential(r6, power, curvature, c=0.986, lam=1 / 3, rstar=1.090):
    """G62/G63 potential as coded in the project (V_FLUX, A_NP, K_VOL), curvature optional."""
    v_flux = 15 * c**3 / (16 * pi)
    k_vol = 2 * pi**2 * 16 * pi**3 / 15
    a_np = v_flux * exp(lam / rstar**2)
    numer = v_flux - a_np * exp(-lam / r6**2)
    vol = k_vol * r6**12
    curv = -(6 / (c**2 * r6**4) + 30 / r6**2) if curvature else 0.0
    # curvature per unit volume is already the density; integrated energy is vol * curv
    return (vol * curv + numer) / vol**power


def main():
    results = {"controls": {}, "claims": {}}

    for q in range(2, 8):
        results["controls"][f"single_sphere_q{q}"] = analyse([q], [1.0])

    results["claims"]["two_flux_q3_q6_unit"] = analyse([3, 6], [1.0, 1.0])
    results["claims"]["charge_scan"] = {
        f"{q3}_{q6}": analyse([3, 6], [q3, q6])
        for q3, q6 in [
            (1.0, 10.0),
            (10.0, 1.0),
            (10.0, 10.0),
            (100.0, 100.0),
            (1.0, 1000.0),
            (1000.0, 1.0),
        ]
    }

    results["claims"]["scale_separation"] = scale_separation_check()
    print("scale separation:", results["claims"]["scale_separation"])
    results["claims"]["family_stability"] = family_stability()
    print("family stability:", results["claims"]["family_stability"])
    results["claims"]["published_radius"] = solution_at_published_radius()
    print("published radius:", results["claims"]["published_radius"])

    results["claims"]["C2_path_minima_0.7_1.5"] = {
        "with_curvature": local_minima(path_potential, 0.7, 1.5),
        "without_curvature": local_minima(lambda r: path_potential(r, curvature=False), 0.7, 1.5),
        "with_curvature_wide_0.05_10": local_minima(path_potential, 0.05, 10, 20000),
    }

    results["claims"]["C4_np_ansatz"] = {
        f"p{p}": {
            "rho_min": np_ansatz_minimum(p),
            "ratio_sq": (np_ansatz_minimum(p) / 1.090) ** 2,
            "leading_order": (p + 2) / p,
        }
        for p in (12, 24)
    }

    results["claims"]["C5_g62_minima"] = {
        f"power{power}_curv{int(curv)}": local_minima(
            lambda r, power=power, curv=curv: g62_potential(r, power, curv), 0.05, 5, 40000
        )
        for power in (1, 2)
        for curv in (False, True)
    }

    results["meta"] = {"sqrt_13_12_times_rstar": sqrt(13 / 12) * 1.090, "ln2": log(2)}
    OUT.write_text(json.dumps(results, indent=1), encoding="utf-8")

    for name, rows in results["controls"].items():
        for row in rows:
            print(
                name,
                f"r={row['radii'][0]:.6g}",
                f"dR={row['R4_minus_2Vc']:.1e}",
                f"g2={row['grad_V2_rel']:.1e}",
                f"g1={row['grad_V1_rel']:.2f}",
                "m2L2=",
                row["m2L2"],
            )
    print("two flux:", json.dumps(results["claims"]["two_flux_q3_q6_unit"]))
    for name, rows in results["claims"]["charge_scan"].items():
        print(name, [(r["radii"], r["m2L2"]) for r in rows])
    for key in ("C2_path_minima_0.7_1.5", "C4_np_ansatz", "C5_g62_minima"):
        print(key, results["claims"][key])


if __name__ == "__main__":
    main()

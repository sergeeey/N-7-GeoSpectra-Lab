"""C262 exact checks of the coupling ratio and of the G97 charge table (rational arithmetic).

C1 the ratio 15 r3^3 / (16 pi r6^6) changes under a common rescaling of the radii.
C2 the ratio is proportional to the spinor count used on the S3 factor.
C3 Y = T3R + (B-L)/2 holds for all seven fields with SU(2)_R eigenvalues.
C4 the T3R column used by G97 contains the hypercharges for the right-handed fields.
C5 the preprint's two Weinberg-angle expressions (SU(5) normalisation, lines 328-334; mixing
   formula, lines 420-424) agree only at g2 = g3.
C6 Y = T3R + c (B-L) satisfies the four anomaly conditions for every tested c, while only
   c = 1/2 gives the observed hypercharges.
"""

import sys
from fractions import Fraction as F

results: list[bool] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")


def ratio_times_pi(r3: F, r6: F, n_s3: int = 2, n_s6: int = 8) -> F:
    """pi * g2^2/g3^2 = pi * (c3 N_s3 V3) / (c2 N_s6 V6), c2 = 1/2, c3 = 1."""
    v3_over_pi2 = 2 * r3**3
    v6_over_pi3 = F(16, 15) * r6**6
    return (F(1) * n_s3 * v3_over_pi2) / (F(1, 2) * n_s6 * v6_over_pi3)


base = ratio_times_pi(F(1), F(1))
scaled = {s: ratio_times_pi(F(s), F(s)) for s in (F(2), F(1, 2), F(3))}
check(
    "C1 units",
    base == F(15, 16) and all(v == base * s**-3 for s, v in scaled.items()),
    f"pi*ratio = {base} at unit radii; at radius 2 it is {scaled[F(2)]} (factor s^-3)",
)
four = ratio_times_pi(F(1), F(1), n_s3=4)
check(
    "C2 spinor count", four == 2 * base == F(15, 8), f"N_s3 = 4 gives pi*ratio = {four}"
)

bl = {"u": F(1, 3), "d": F(1, 3), "e": F(-1), "nu": F(-1)}
# field: (hypercharge, T3R eigenvalue, B-L key, T3R entered in G97)
fields = {
    "u_L": (F(1, 6), F(0), "u", F(0)),
    "d_L": (F(1, 6), F(0), "d", F(0)),
    "u_R": (F(2, 3), F(1, 2), "u", F(2, 3)),
    "d_R": (F(-1, 3), F(-1, 2), "d", F(-1, 3)),
    "e_L": (F(-1, 2), F(0), "e", F(0)),
    "nu_L": (F(-1, 2), F(0), "nu", F(0)),
    "e_R": (F(-1), F(-1, 2), "e", F(-1)),
}
good = [k for k, (y, t, q, _) in fields.items() if t + bl[q] / 2 == y]
check(
    "C3 formula with SU(2) values", len(good) == 7, f"{len(good)}/7 fields satisfy it"
)
bad = [k for k, (y, _, q, entered) in fields.items() if entered + bl[q] / 2 != y]
copied = [
    k for k, (y, _, _, entered) in fields.items() if k.endswith("R") and entered == y
]
check(
    "C4 G97 column",
    bad == ["u_R", "d_R", "e_R"] and copied == bad,
    f"G97 entries fail for {bad}; their entered T3R equals Y",
)
su5 = F(3, 5) / (1 + F(3, 5))


def mixing(r: F) -> F:
    """sin^2 theta_W = 3 / (6 + 2 r), r = g2^2 / g3^2."""
    return F(3) / (6 + 2 * r)


r_geo = 15 / (16 * 3.141592653589793)
check(
    "C5 two Weinberg values",
    su5 == F(3, 8) and mixing(F(1)) == su5 and 3 / (6 + 2 * r_geo) > float(su5) + 0.07,
    f"SU(5) normalisation gives {su5}; mixing formula gives {3 / (6 + 2 * r_geo):.4f} at "
    f"r = {r_geo:.4f} and {mixing(F(1))} at r = 1",
)
# left-handed Weyl states of one generation: (T3L, T3R, B-L, colour multiplicity)
weyl = []
for colour, charge in ((3, F(1, 3)), (1, F(-1))):
    for iso in (F(1, 2), F(-1, 2)):
        weyl.append((iso, F(0), charge, colour))  # doublet
        weyl.append((F(0), -iso, -charge, colour))  # conjugate of a right-handed state


def anomalies(c: F) -> list[F]:
    """grav^2 Y, Y^3, SU(3)^2 Y, SU(2)_L^2 Y."""
    ys = [(t3r + c * q, n, t3l, q) for t3l, t3r, q, n in weyl]
    return [
        sum(n * y for y, n, _, _ in ys),
        sum(n * y**3 for y, n, _, _ in ys),
        sum(y for y, n, _, _ in ys if n == 3),
        sum(n * y for y, n, t3l, _ in ys if t3l != 0),
    ]


trial = [F(0), F(1, 2), F(1), F(7, 3), F(-5)]
u_conj = {c: F(-1, 2) + c * F(-1, 3) for c in trial}  # observed value -2/3
check(
    "C6 coefficient not fixed by anomalies",
    len(weyl) == 8
    and sum(w[3] for w in weyl) == 16
    and all(a == 0 for c in trial for a in anomalies(c))
    and [c for c in trial if u_conj[c] == F(-2, 3)] == [F(1, 2)],
    f"all four vanish for c in {[str(c) for c in trial]}; only c = 1/2 gives the u conjugate -2/3",
)
print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)

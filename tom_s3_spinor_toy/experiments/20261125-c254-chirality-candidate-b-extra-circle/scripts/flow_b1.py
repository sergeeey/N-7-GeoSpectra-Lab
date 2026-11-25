"""C254 B1: spectral flow of the S^3 Dirac family with an SU(2) winding background (exact blocks)."""

import json
import sys
from pathlib import Path

import numpy as np

KMAX2 = 16  # 2k <= 16; the locality bound needs only 2k <= 2t + 1
TOL = 1e-9


def spin(j2):
    """Hermitian spin matrices (Jx, Jy, Jz) of spin j2/2."""
    j = j2 / 2
    m = j - np.arange(j2 + 1)
    jp = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return ((jp + jp.T) / 2, (jp - jp.T) / 2j, np.diag(m))


def block(k2, reps, sign=1.0):
    """A and B of D(tau) = A + tau B in the block of spin k2/2, gauge reps given as list of 2t."""
    s, big_k = spin(1), spin(k2)
    dims = [t2 + 1 for t2 in reps]
    nk, nt = k2 + 1, sum(dims)
    t = []
    for a in range(3):
        m = np.zeros((nt, nt), complex)
        off = 0
        for t2, d in zip(reps, dims):
            m[off : off + d, off : off + d] = spin(t2)[a]
            off += d
        t.append(m)
    a_mat = 1.5 * np.eye(2 * nk * nt) + sum(
        4 * np.kron(np.kron(s[a], big_k[a]), np.eye(nt)) for a in range(3)
    )
    b_mat = sum(4 * sign * np.kron(np.kron(s[a], np.eye(nk)), t[a]) for a in range(3))
    return a_mat, b_mat


def harness(reps, sign=1.0):
    """H1: spectrum of A. H2: spec D(1) == spec D(0) inside a window the k cutoff cannot affect."""
    nt = sum(t2 + 1 for t2 in reps)
    cut = KMAX2 - 2 * max(reps) - 1  # integer; eigenvalues are half-integers
    h1, d0, d1 = True, [], []
    for k2 in range(KMAX2 + 1):
        a_mat, b_mat = block(k2, reps, sign)
        e0 = np.linalg.eigvalsh(a_mat)
        up = np.abs(e0 - (k2 + 1.5)) < TOL
        down = np.abs(e0 + (k2 + 0.5)) < TOL
        h1 &= int(up.sum()) == (k2 + 2) * nt and int(down.sum()) == k2 * nt
        for store, e in ((d0, e0), (d1, np.linalg.eigvalsh(a_mat + b_mat))):
            store.extend(np.repeat(e[np.abs(e) < cut], k2 + 1))
    d0, d1 = np.sort(d0), np.sort(d1)
    h2 = len(d0) == len(d1) and bool(np.allclose(d0, d1, atol=1e-8))
    return bool(h1), h2, len(d0), cut


def flow(reps, coupling=1.0):
    total, crossings, degenerate = 0, [], False
    for k2 in range(KMAX2 + 1):
        a_mat, b_mat = block(k2, reps)
        b_mat = coupling * b_mat
        mu = np.linalg.eigvals(-np.linalg.solve(a_mat, b_mat))  # tau = 1 / mu
        roots = []
        for z in mu:
            if abs(z.imag) < 1e-7 and z.real > 1 + TOL:
                tau = float(1 / z.real)
                if all(abs(tau - r) > 1e-6 for r in roots):
                    roots.append(tau)
        for tau in sorted(roots):
            w, v = np.linalg.eigh(a_mat + tau * b_mat)
            null = v[:, np.abs(w) < 1e-6]
            q = np.linalg.eigvalsh(null.conj().T @ b_mat @ null)
            degenerate |= null.shape[1] == 0 or bool(np.any(np.abs(q) < 1e-6))
            sig = int(np.sum(q > 0) - np.sum(q < 0))
            total += sig * (k2 + 1)
            crossings.append(
                {
                    "k": k2 / 2,
                    "tau": round(tau, 9),
                    "null_dim": int(null.shape[1]),
                    "signature": sig,
                    "multiplicity": k2 + 1,
                }
            )
    return total, crossings, degenerate


CASES = {  # name: (list of 2t, coupling, predicted |flow|)
    "Z0": ([1], 0.0, 0),
    "T0": ([0], 1.0, 0),
    "T1": ([1], 1.0, 1),
    "T2": ([2], 1.0, 4),
    "T3": ([3], 1.0, 10),
    "R2": ([1, 1], 1.0, 2),
}


def main() -> int:
    out, ok_h, ok_p, signs = {}, True, True, set()
    for name, (reps, coupling, pred) in CASES.items():
        h1, h2, n, cut = harness(reps)
        h3 = harness(reps, -1.0)[1] if max(reps) else None
        valid = h1 and h2 and h3 is not True
        total, cr, deg = flow(reps, coupling)
        local = all(c["k"] <= max(reps) / 2 + 0.75 for c in cr)
        good = abs(total) == pred and local and not deg
        if total:
            signs.add(1 if total > 0 else -1)
        ok_h &= valid
        ok_p &= good
        out[name] = {
            "2t": reps,
            "coupling": coupling,
            "flow": total,
            "predicted_abs": pred,
            "H1": h1,
            "H2": h2,
            "H2_with_minus_t": h3,
            "eigenvalues_compared": n,
            "window": cut,
            "crossings": cr,
            "within_bound": local,
            "degenerate": deg,
        }
        print(
            f"{name}: 2t={reps} coupling={coupling} H1={h1} H2={h2} H2(-t)={h3} n={n} "
            f"flow={total:+d} predicted |{pred}| local={local} degenerate={deg} "
            f"-> {'PASS' if good else 'FAIL'}"
        )
        for c in cr:
            print(f"    {c}")
    ok_p &= len(signs) <= 1
    print(f"harness valid: {ok_h}; predictions met: {ok_p}; signs seen: {sorted(signs)}")
    Path(__file__).resolve().parent.parent.joinpath("results_b1.json").write_text(
        json.dumps(out, indent=1), encoding="utf-8"
    )
    if not ok_h:
        return 2
    return 0 if ok_p else 1


if __name__ == "__main__":
    sys.exit(main())

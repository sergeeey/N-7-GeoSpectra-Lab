# ruff: noqa
import sys, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import indep_index as I

NS = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [6, 8, 10]
rng = np.random.default_rng(0)


def op(N, beta, alpha, kind, elliptic=False):
    d = I.DEG[kind]
    I.space(N)
    I.space(N + d)
    Sd, Sc, Delta, Ell, K = I.build(N, N + d)
    E = I.embed(N, N + d)  # V_N -> V_{N+d}
    D0 = Ell if elliptic else Delta
    D2 = np.kron(np.eye(2), D0)
    # K in V_N: K_N = E^T K (K preserves V_N)
    KN = E.T @ K
    K2 = np.kron(np.eye(2), KN)
    M = I.mult(N, N + d, kind)  # V_N -> V_{N+d}
    Md = I.mult(N, N + d, I.DAG[kind])
    E2 = np.kron(np.eye(2), E)
    P = D2 + beta * E2 @ K2 + alpha * M @ K2
    # candidate adjoint Delta + (iT) gamma^dagger ; need K on V_{N+d}
    _, _, _, _, Kbig = I.build(N + d, N + d)
    Kb2 = np.kron(np.eye(2), Kbig)
    Pd = D2 + np.conj(beta) * Kb2 @ E2 + np.conj(alpha) * Kb2 @ Md
    return P, Pd, M, E2


def harness(N):
    out = {}
    for kind in ("g", "gd", "g2"):
        P, Pd, M, E2 = op(N, 0.7 + 0.3j, 1.3 - 0.4j, kind)
        out[f"isometry_{kind}"] = float(np.abs(M.conj().T @ M - np.eye(M.shape[1])).max())
        # adjoint identity on V_{N-2} (so that P u, Pd v both lie in V_N codomain-checked space)
        u = rng.normal(size=P.shape[1]) + 1j * rng.normal(size=P.shape[1])
        v = rng.normal(size=P.shape[1]) + 1j * rng.normal(size=P.shape[1])
        lhs = np.vdot(P @ u, E2 @ v)  # <Pu, v>
        rhs = np.vdot(E2 @ u, Pd @ v)  # <u, P^dag v>
        out[f"adjoint_{kind}"] = float(abs(lhs - rhs) / abs(lhs))
    # Delta_H spectrum vs j(j+1)-m^2
    Sd, Sc, Delta, Ell, K = I.build(N, N)
    ev = np.sort(np.linalg.eigvalsh((Delta + Delta.T) / 2))
    pred = sorted(
        (k / 2) * (k / 2 + 1) - ((p - (k - p)) / 2) ** 2
        for k in range(N + 1)
        for p in range(k + 1)
        for _ in range(k + 1)
    )
    out["DeltaH_spectrum_err"] = float(np.abs(ev - np.array(pred)).max())
    out["Delta_symmetric_err"] = float(np.abs(Delta - Delta.T).max())
    return out


def count(N, beta, alpha, kind, elliptic=False):
    P, Pd, _, _ = op(N, beta, alpha, kind, elliptic)
    s1 = np.linalg.svd(P, compute_uv=False)
    s2 = np.linalg.svd(Pd, compute_uv=False)
    return np.sort(s1)[:6], np.sort(s2)[:6]


if __name__ == "__main__":
    print("harness", NS[-1], json.dumps(harness(NS[-1])))
    CASES = json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv) > 2 else []
    for name, beta, alpha, kind, ell, pred in CASES:
        beta = complex(*beta) if isinstance(beta, list) else beta
        alpha = complex(*alpha) if isinstance(alpha, list) else alpha
        line = []
        for N in NS:
            a, b = count(N, beta, alpha, kind, ell)
            na, nb = int((a < 1e-3).sum()), int((b < 1e-3).sum())
            line.append(
                f"N={N}: kerP={na} kerP+={nb} ind={na - nb:+d} sP={' '.join(f'{x:.1e}' for x in a[:4])} sP+={' '.join(f'{x:.1e}' for x in b[:4])}"
            )
        print(f"{name} beta={beta} alpha={alpha} {kind} ell={ell} PRED={pred}")
        for l in line:
            print("   ", l)
        sys.stdout.flush()

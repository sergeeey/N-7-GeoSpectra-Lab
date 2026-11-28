"""C267 v2: models, metrics and locks of the R9 protocol. Frozen with claim.md; see manifest.sha256.

The sampler, the Laplacian, the noise scale and the distance come from the 2026-10-15 study (lib.py,
lib2.py, s_ref.json), imported by path. One thread, for bitwise repeatability: import this module
before numpy.
"""

import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[3] / "GeoSpectra_independent_study_2026-10-15"
sys.path.insert(0, str(STUDY))
import lib
import lib2

K = 12  # neighbours
FP = 10  # fingerprint length
FIXED = ("K20", "K40", "K60", "K120")  # blocks with a fixed number of lowest modes
WINDOWS = ("Wa2", "Wa")  # blocks of all modes with lambda <= a/2 and lambda <= a
COUPLED = ("M2e", *FIXED, *WINDOWS)
MODELS = ("M3", "M1", "m1", *COUPLED)
KINDS = ("between", "sameA", "sameB")
SEEDS = {"validation": 9_990_000, "calibration": 9_991_000, "checks": 9_992_000}
PAIRS_PLANNED = {576: 40, 1156: 100, 2304: 80}
PAIRS_CAP_FACTOR = (
    2  # calibration may raise the number of pairs at most to this multiple
)
# the study's stage 3 grids (frozen there before its truth data), extended upward by factors of 1.12
GRIDS = {
    576: [0.0, 1.9165, 2.1465, 2.4041, 2.6926, 3.0157, 3.3775, 3.7829, 4.2368, 4.7452, 5.3146,
          5.9524, 6.6667, 7.4667, 8.3627, 9.3662, 10.4902],
    1156: [0.0, 2.799, 3.1349, 3.5111, 3.9324, 4.4043, 4.9328, 5.5247, 6.1877, 6.9302, 7.7618,
           8.6932, 9.7364, 10.9048, 12.2134, 13.679, 15.3205],
    2304: [0.0, 4.2079, 4.7129, 5.2784, 5.9118, 6.6213, 7.4158, 8.3057, 9.3024, 10.4187,
           11.6689, 13.0692, 14.6375, 16.394, 18.3613, 20.5646],
}  # fmt: skip
STAGE3 = {  # prior results of the study, used for the replication check and the extrapolation rival
    1156: {"observed_w50": 5.670, "observed_ci": (5.338, 5.990), "pl_w50": 5.419408},
    2304: {"observed_w50": 7.856, "observed_ci": (7.362, 8.443), "pl_w50": 7.608118},
}


# ------------------------------------------------------------------ locks
def verify_manifest() -> str:
    """Every frozen file must match; returns the hash of the manifest itself."""
    manifest = HERE / "manifest.sha256"
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        if hashlib.sha256((HERE / rel).resolve().read_bytes()).hexdigest() != digest:
            raise SystemExit(f"frozen file changed: {rel}")
    return hashlib.sha256(manifest.read_bytes()).hexdigest()


def has_line(name: str, line: str) -> bool:
    path = HERE / name
    return path.exists() and line in path.read_text(encoding="utf-8").splitlines()


def read_json(name: str) -> dict | None:
    path = HERE / name
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def calibration_reason(digest: str) -> str | None:
    """None when a calibration of this manifest exists and its own checks passed."""
    cal = read_json("analysis_calibration_576.json")
    if cal is None:
        return "locked: calibration has not been analysed"
    checks = cal["results"][0]["checks"]
    if cal.get("manifest") != digest:
        return "locked: the calibration belongs to another manifest"
    # the calibration is not asked to be precise: with its small number of pairs it only has to be
    # sound and to reach the half-point of the reference inside the grid
    if not (checks["pipeline_ok"] and not checks["reference_point_censored"]):
        return "locked: the calibration failed its own checks"
    return None


def lock_reason(N: int, role: str, digest: str) -> str | None:
    """Why a generation or an analysis may not proceed; None when it may."""
    if (role, N) not in (
        ("calibration", 576),
        ("validation", 1156),
        ("validation", 2304),
    ):
        return "role must be calibration (N = 576) or validation (N = 1156 or 2304)"
    if not has_line("REVIEW_PASSED.txt", f"PASS {digest}"):
        return "locked: no passed review for this manifest"
    sanity = read_json("checks.json")
    if not (
        sanity
        and sanity.get("passed") is True
        and sanity.get("matches_previous_process") is True
        and sanity.get("manifest") == digest
    ):
        return "locked: instrument checks have not passed twice for this manifest"
    if role == "calibration":
        return None
    reason = calibration_reason(digest)
    if reason:
        return reason
    if N == 2304:
        a = read_json("analysis_validation_1156.json")
        if a is None:
            return "stage B is locked: stage A has not been analysed"
        if not (a.get("gate_open") is True and a.get("manifest") == digest):
            return "stage B is locked: the stage A gate is closed or belongs to another manifest"
        if not has_line("STAGE_B_APPROVED.txt", f"APPROVED {digest}"):
            return "stage B is locked: no approval by the owner for this manifest"
    return None


def pairs_for(N: int, role: str, digest: str) -> int:
    """Calibration: the planned number. Validation: the number the calibration requires."""
    if role == "calibration":
        return PAIRS_PLANNED[N]
    reason = calibration_reason(digest)
    if reason:
        raise SystemExit(reason)
    n = int(
        read_json("analysis_calibration_576.json")["results"][0]["pairs_required"][
            str(N)
        ]
    )
    if not PAIRS_PLANNED[N] <= n <= PAIRS_CAP_FACTOR * PAIRS_PLANNED[N]:
        raise SystemExit("the required number of pairs is outside the declared range")
    return n


# ------------------------------------------------------------------ data and models
def sha(a: np.ndarray) -> str:
    return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()[:16]


def sample_graph(block: int, N: int, kind: str, idx: int, side: int):
    """Clean Laplacian, noise vector and the draw for the isotropic model of one graph of one pair."""
    geom = {"between": ("A", "B"), "sameA": ("A", "A"), "sameB": ("B", "B")}[kind][side]
    base = ("r9", block, N, kind, idx, side)
    pts = lib.sample_geometry(
        np.random.default_rng(lib._seed(*base, "pts")), geom, N, "iid"
    )
    L, _ = lib.knn_laplacian(pts, K)
    U = np.random.default_rng(lib._seed(*base, "U")).uniform(-1, 1, N)
    G = np.random.default_rng(lib._seed(*base, "G")).standard_normal(FP + 60)
    return geom, pts, L, U, G


def true_spectrum(L: np.ndarray, U: np.ndarray, a: float, n0: int) -> np.ndarray:
    """M3: the process itself."""
    return np.linalg.eigvalsh(L + np.diag(a * U))[n0 : n0 + FP]


def graph_fingerprints(
    L: np.ndarray, U: np.ndarray, G: np.ndarray, grid, sref: float
) -> dict:
    """All models for one graph, same noise draw for every model and every w."""
    N = len(U)
    ev, V = np.linalg.eigh(L)
    n0 = lib.n_zero(ev)
    low = n0 + FP
    top = ev[low - 1]
    iprbar = float(np.mean(N * np.sum(V[:, n0:low] ** 4, axis=0)))
    amax = max(grid) * sref
    sig_max = amax * np.sqrt(iprbar / (3.0 * N))
    kmax = max(
        low, 120, int(np.sum(ev <= amax)), int(np.sum(ev <= top + 2.0 * sig_max))
    )
    kmax = min(kmax, N)
    P = V[:, :kmax].T @ (U[:, None] * V[:, :kmax])
    out = np.zeros((len(MODELS), len(grid), FP))
    sizes = np.zeros((len(grid), 3), dtype=int)  # M2e, Wa2, Wa

    def block(size: int, a: float) -> np.ndarray:
        return np.linalg.eigvalsh(np.diag(ev[:size]) + a * P[:size, :size])[n0:low]

    for iw, w in enumerate(grid):
        if w == 0:
            out[:, iw] = ev[n0:low]
            continue
        a = w * sref
        sig = a * np.sqrt(iprbar / (3.0 * N))
        ke = max(low, int(np.sum(ev <= top + 2.0 * sig)))  # within two matrix elements
        kh = max(low, int(np.sum(ev <= a / 2)))
        ka = max(low, int(np.sum(ev <= a)))  # modes within one noise amplitude of zero
        sizes[iw] = ke, kh, ka
        nb = n0 + FP + 3
        fp = {
            "M3": true_spectrum(L, U, a, n0),
            "M1": np.sort(ev[:ka] + a * np.diag(P)[:ka])[n0:low],
            "m1": np.sort(ev[:nb] + sig * G[:nb])[n0:low],
            "M2e": block(ke, a),
            "K20": block(max(low, 20), a),
            "K40": block(max(low, 40), a),
            "K60": block(max(low, 60), a),
            "K120": block(max(low, 120), a),
            "Wa2": block(kh, a),
            "Wa": block(ka, a),
        }
        for im, name in enumerate(MODELS):
            out[im, iw] = fp[name]
    return {"fp": out, "sizes": sizes, "n0": n0, "iprbar": iprbar}


# ------------------------------------------------------------------ metrics
def distance(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """D_shape: mean absolute difference of z-scored fingerprints (last axis)."""

    def z(v):
        sd = v.std(-1, keepdims=True)
        if not np.all(sd > 0):
            raise ValueError("constant fingerprint: D_shape undefined")
        return (v - v.mean(-1, keepdims=True)) / sd

    return np.mean(np.abs(z(x) - z(y)), axis=-1)


def auc(pos: np.ndarray, neg: np.ndarray) -> float:
    r = rankdata(np.concatenate([pos, neg]))
    return float(
        (r[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))
    )


def w50(grid, aucs) -> tuple[float, bool]:
    """Half-point and a censoring flag. Same interpolation as the study."""
    if aucs[0] < 0.8:
        return float("nan"), True
    target = 0.5 + 0.5 * (aucs[0] - 0.5)
    for i in range(1, len(grid)):
        if aucs[i] <= target:
            if i == 1:  # crossed before the first noisy grid point
                return float(grid[1]), True
            f = (aucs[i - 1] - target) / max(aucs[i - 1] - aucs[i], 1e-12)
            lo, hi = np.log(grid[i - 1]), np.log(grid[i])
            return float(np.exp(lo + f * (hi - lo))), False
    return float(grid[-1]), True


__all__ = ["lib", "lib2"]  # re-exported for the runner and the checks

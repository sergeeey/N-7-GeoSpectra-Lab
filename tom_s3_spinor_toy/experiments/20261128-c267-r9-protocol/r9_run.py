"""C267 v2 data generation. One process, one thread, checkpoint after every pair.

Usage: python r9_run.py 576 calibration | python r9_run.py 1156 validation | ... 2304 validation
Refuses to run unless the frozen files match manifest.sha256 and the locks of r9_common allow it.
"""

import ctypes
import sys
import time

# r9_common limits the linear algebra to one thread, so it must be imported before numpy
import r9_common as c  # isort: skip
import numpy as np


def lower_priority() -> None:
    try:
        k32 = ctypes.windll.kernel32
        k32.GetCurrentProcess.restype = ctypes.c_void_p
        k32.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
        k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000)
    except Exception:  # noqa: BLE001, S110
        pass


def main() -> int:
    N, role = int(sys.argv[1]), sys.argv[2]
    digest = c.verify_manifest()
    reason = c.lock_reason(N, role, digest)
    if reason:
        raise SystemExit(reason)
    lower_priority()
    block, n = c.SEEDS[role], c.pairs_for(N, role, digest)
    grid, sref = c.GRIDS[N], c.lib2.s_ref(N, c.K)
    folder = c.HERE / "data" / f"{role}_{N}"
    folder.mkdir(parents=True, exist_ok=True)
    start = time.time()
    for kind in c.KINDS:
        for idx in range(n):
            path = folder / f"{kind}_{idx:03d}.npz"
            if path.exists():
                continue
            rec: dict = {}
            for side in (0, 1):
                _, pts, L, U, G = c.sample_graph(block, N, kind, idx, side)
                g = c.graph_fingerprints(L, U, G, grid, sref)
                rec.update(
                    {
                        f"fp{side}": g["fp"],
                        f"sizes{side}": g["sizes"],
                        f"n0{side}": g["n0"],
                        f"pts_hash{side}": c.sha(pts),
                        f"u_hash{side}": c.sha(U),
                    }
                )
            tmp = path.with_suffix(".tmp.npz")
            np.savez(tmp, manifest=digest, pairs=n, **rec)
            tmp.replace(path)
            print(f"{kind} {idx} done, {time.time() - start:.0f} s", flush=True)
    print("DONE", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

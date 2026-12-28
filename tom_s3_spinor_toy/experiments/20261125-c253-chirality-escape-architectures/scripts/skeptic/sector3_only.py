# ruff: noqa
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import subelliptic_index_s3 as S
for name, beta, alpha, Q2 in [("Q1", 2.0, 1.5, 3), ("Q1", 2.0, 1.5, -1), ("Q7", 0.0, 3.5, 3)]:
    for J in (16, 24, 32, 40):
        t = time.time()
        st = S.sector_basis(Q2, 2 * J + 1)
        sP, sD = S.sector_singular_values(st, S.mult_g(st), J, beta, alpha, False, False)
        print(name, "Q2", Q2, "J", J, "P", " ".join(f"{x:.2e}" for x in np.sort(sP)[:2]),
              "P+", " ".join(f"{x:.2e}" for x in np.sort(sD)[:2]), f"{time.time()-t:.0f}s", flush=True)

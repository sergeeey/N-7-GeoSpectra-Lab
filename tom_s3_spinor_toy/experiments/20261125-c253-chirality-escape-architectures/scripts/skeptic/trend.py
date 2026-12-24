# ruff: noqa
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, sector_run as S
for name, beta, alpha, kind in [("Q1", 2.0, 1.5, "g"), ("Q7", 0.0, 3.5, "g"), ("P6", 3.0, 0.5, "g")]:
    for N in (10, 14, 18, 22, 26):
        allP, allD = [], []
        for I0 in range(-2*N-8, 2*N+9):
            o = S.sector_ops(N, 1, I0, kind)
            if o is None: continue
            P = o["D"] + beta*o["Id"]@o["K"] + alpha*o["M"]@o["K"]
            Pd = o["D"] + beta*o["Kc"]@o["Id"] + alpha*o["Kc"]@o["Md"]
            allP += [(x, I0) for x in np.linalg.svd(P, compute_uv=False)]
            allD += [(x, I0) for x in np.linalg.svd(Pd, compute_uv=False)]
        allP.sort(); allD.sort()
        f = lambda L: " ".join(f"{x:.2e}@{q}" for x, q in L[:5])
        print(f"{name} N={N}: P {f(allP)} || P+ {f(allD)}", flush=True)

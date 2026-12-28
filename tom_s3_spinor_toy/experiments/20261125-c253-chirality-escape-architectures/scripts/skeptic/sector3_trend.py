# ruff: noqa
"""Sector-only trend for Q7 (beta=0, alpha=3.5) and Q1 using the script's Peter-Weyl functions
(imported from the scratch copy). Prints 3 smallest singular values of P and P+ in sectors Q=+-1,+-3,+-5."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import subelliptic_index_s3 as S
for name, beta, alpha in [("Q7", 0.0, 3.5), ("Q1", 2.0, 1.5)]:
    for J in (12, 20, 28, 36, 44):
        jm2 = 2 * J + 1
        row = []
        for Q2 in (-9, -7, -5, -3, -1, 1, 3, 5, 7, 9):
            st = S.sector_basis(Q2, jm2)
            G = S.mult_g(st)
            sP, sD = S.sector_singular_values(st, G, J, beta, alpha, False, False)
            row.append(f"Q2={Q2}: P {' '.join(f'{x:.2e}' for x in np.sort(sP)[:1])} P+ {' '.join(f'{x:.2e}' for x in np.sort(sD)[:1])}")
        print(name, f"J={J}", " | ".join(row), flush=True)

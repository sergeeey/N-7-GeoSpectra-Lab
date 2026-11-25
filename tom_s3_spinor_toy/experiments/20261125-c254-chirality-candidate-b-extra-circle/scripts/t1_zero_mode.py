"""C254 follow-up (not pre-registered): representation content of the T1 zero mode."""

import numpy as np
from flow_b1 import block, spin

a_mat, b_mat = block(0, [1])
w, v = np.linalg.eigh(a_mat + 0.5 * b_mat)
null = v[:, np.abs(w) < 1e-9]
s, t = spin(1), spin(1)
tot = [np.kron(s[a], np.eye(2)) + np.kron(np.eye(2), t[a]) for a in range(3)]
casimir = sum(m @ m for m in tot)
print("null dim", null.shape[1], "<(s+t)^2> =", (null.conj().T @ casimir @ null).real.round(12))

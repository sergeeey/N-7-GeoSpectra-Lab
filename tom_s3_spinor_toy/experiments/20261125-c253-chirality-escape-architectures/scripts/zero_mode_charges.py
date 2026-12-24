"""C253: net U(1) charge content of the zero modes (ker P minus ker P+) at the largest cutoff."""

import json
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent.parent
data = json.loads((here / "results_convergence_P3_Q7_Q8_Q1_Q6b_Q9.json").read_text())
data["Q7"] = json.loads((here / "results_convergence_Q7.json").read_text())["Q7"]
for name, by_J in data.items():
    J = max(by_J, key=int)
    kp = Counter(q for x, q in by_J[J].get("P", []) if x < 1e-3)
    kd = Counter(q for x, q in by_J[J].get("Pdag", []) if x < 1e-3)
    net = {q: kp[q] - kd[q] for q in sorted(set(kp) | set(kd)) if kp[q] != kd[q]}
    index = sum(net.values())
    s1 = sum(q * n for q, n in net.items())
    s3 = sum(q**3 * n for q, n in net.items())
    print(f"{name} J={J}: index {index:+d}; net charges {net}; sum Q = {s1:+g}; sum Q^3 = {s3:+g}")

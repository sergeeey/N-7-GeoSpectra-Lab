"""Compare a fixed-point character rule with the stored C253 zero-mode charges (read only).

Rule (heuristic, one orientation convention fixed from case P3):
    gamma = beta + alpha * g**m ;  every odd n with |n - beta| < |alpha| gives charge n/2
    with multiplicity m (negated for g-dagger).  Level n = +-1 is the Toeplitz fixed-circle value
    (a - 1/a) / (1 - a**-2) = a ;  higher levels shift by the normal weight (assumed, not derived).

Predictions for P4-P7 below were typed before their stored charges were displayed.
"""

import json
import sys
from collections import Counter
from pathlib import Path

folder = Path(sys.argv[1])


def rule(beta, alpha, m):
    return {n / 2: m for n in range(-9, 10, 2) if abs(n - beta) < abs(alpha)}


PREDICTED_UNSEEN = {  # table cases, J <= 16 run
    "P4": {-0.5: 1},
    "P5": {-0.5: 1, 0.5: 1},
    "P6": {1.5: 1},
    "P7": {0.5: -1},
}
SEEN = {  # high-cutoff cases: the rule was written after seeing these (consistency only)
    "P3": (1.0, 0.5, 1),
    "Q1": (2.0, 1.5, 1),
    "Q6b": (1.6, 0.5, 1),
    "Q7": (0.0, 3.5, 1),
    "Q8": (0.0, 2.0, 2),
    "Q9": (2.0, 0.5, 1),
}


def net(kernel, cokernel):
    plus, minus = Counter(kernel), Counter(cokernel)
    return {q: plus[q] - minus[q] for q in sorted(set(plus) | set(minus)) if plus[q] != minus[q]}


conv = json.loads((folder / "results_convergence_P3_Q7_Q8_Q1_Q6b_Q9.json").read_text())
conv["Q7"] = json.loads((folder / "results_convergence_Q7.json").read_text())["Q7"]
print("consistency (post hoc), largest cutoff")
for name, params in SEEN.items():
    J = max(conv[name], key=int)
    got = net(
        [q for x, q in conv[name][J].get("P", []) if x < 1e-3],
        [q for x, q in conv[name][J].get("Pdag", []) if x < 1e-3],
    )
    print(f"  {name} J={J}: rule {rule(*params)} stored {got} match={rule(*params) == got}")

table = json.loads((folder / "results_c253.json").read_text())["cases"]
print("unseen charges, table run")
for name, predicted in PREDICTED_UNSEEN.items():
    case = table[name]
    got = net(case["zero_charges_P"], case["zero_charges_Pdag"])
    print(
        f"  {name} beta={case['beta']} alpha={case['alpha']} dagger={case['dagger']} "
        f"conclusive={case['conclusive']} index={case['index']}: "
        f"predicted {predicted} stored {got} match={predicted == got}"
    )

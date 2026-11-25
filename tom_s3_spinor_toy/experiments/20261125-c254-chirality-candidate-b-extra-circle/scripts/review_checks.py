"""C254 checks added after review (not pre-registered)."""

from flow_b1 import harness

# a sharper harness control: right representation, wrong normalisation of the coupling
for factor in (1.0, 0.9, 0.5, -1.0):
    print("coupling factor", factor, "H2 =", [harness([t2], factor)[1] for t2 in (1, 2, 3)])

# reviewer's example: U(1) charges R+ = P and R- = -Q from the Thue-Morse split of 1..512
p = [n for n in range(1, 513) if (n - 1).bit_count() % 2 == 0]
q = [n for n in range(1, 513) if (n - 1).bit_count() % 2 == 1]
diff = [sum(n**k for n in p) - sum((-n) ** k for n in q) for k in range(10)]
print("sizes", len(p), len(q), "shared absolute charges", len(set(p) & set(q)))
print("power-sum difference (R+ minus R-), degrees 0..9 is zero:", [d == 0 for d in diff])

"""C252 scope check: which premises of the 13D L/R balance are load-bearing.

Finite-dimensional linear algebra on C^4 (x) C^16. Premise controls only: nothing here
proposes or tests a physical model. Exit code is non-zero if any check fails.
"""

import itertools
import sys

import numpy as np

TOL = 1e-8
failures = []


def check(label, truth):
    print(("PASS " if truth else "FAIL ") + label)
    if not truth:
        failures.append(label)


s0 = np.eye(2)
sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.diag([1.0, -1.0]).astype(complex)


def kron(*a):
    r = np.eye(1)
    for m in a:
        r = np.kron(r, m)
    return r


def euclid_gammas(n):
    m = n // 2
    gs = []
    for k in range(m):
        gs.append(kron(*([sz] * k + [sx] + [s0] * (m - k - 1))))
        gs.append(kron(*([sz] * k + [sy] + [s0] * (m - k - 1))))
    if n % 2:
        gs.append(kron(*([sz] * m)))
    return gs


g4 = euclid_gammas(4)
g5 = g4[0] @ g4[1] @ g4[2] @ g4[3]
g9 = euclid_gammas(9)
I4, I16 = np.eye(4), np.eye(16)
G = [np.kron(g, I16) for g in g4] + [np.kron(g5, g) for g in g9]
pL, pR = (I4 - g5) / 2, (I4 + g5) / 2
PL, PR = np.kron(pL, I16), np.kron(pR, I16)
rng = np.random.default_rng(7)


def rand_c(n, m):
    return rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m))


def unitary(n):
    return np.linalg.qr(rand_c(n, n))[0]


def null_space(M):
    _, s, vh = np.linalg.svd(M)
    return vh[int(np.sum(s > TOL)) :].conj().T


def counts(M):
    """(N_L, N_R) as numbers of 4-component-space directions in ker M, per chirality."""
    ker = null_space(M)
    return tuple(
        int(np.linalg.matrix_rank(P @ ker, tol=TOL)) if ker.size else 0
        for P in (PL, PR)
    )


# internal operator: hermitian, 3-dim kernel, eigenbasis U
U = unitary(16)
ev = np.concatenate([np.zeros(3), rng.uniform(1, 3, 13) * rng.choice([-1, 1], 13)])
A = U @ np.diag(ev) @ U.conj().T
N = rand_c(16, 13) @ unitary(16)[:13]  # non-normal, rank 13

print("--- algebraic kernel of one product term B (x) A, B in {1, g5} (any A)")
for bname, B in (("1", I4), ("g5", g5)):
    for aname, X in (("hermitian A", A), ("non-normal A", N)):
        nl, nr = counts(np.kron(B, X))
        check(
            f"B={bname}, {aname}: N_L={nl} N_R={nr}, both 2*dim ker = 6", nl == nr == 6
        )

print(
    "--- limit: a sum 1 (x) A1 + g5 (x) A2 is not covered (hermiticity dropped in this control)"
)
V = unitary(16)
M_plus = V @ np.diag([0] * 3 + [1.5] * 13) @ unitary(16)
M_minus = V @ np.diag([0] * 1 + [2.5] * 15) @ unitary(16)
A1, A2 = (M_plus + M_minus) / 2, (M_plus - M_minus) / 2
nl, nr = counts(np.kron(I4, A1) + np.kron(g5, A2))
check(f"unrestricted sum: algebraic kernel is unbalanced, N_L={nl} N_R={nr}", nl != nr)
print(
    "NOTE not a test: if the action is hermitian (M_R = M_L^dagger) a finite-dimensional sum is "
    "balanced by rank(M) = rank(M^dagger); the control above drops that; infinite dimension not examined"
)

print("--- premise: D_int self-adjoint (massless states on shell, Minkowski 4D gammas)")
gm = [g4[0], 1j * g4[1], 1j * g4[2], 1j * g4[3]]
eta = np.diag([1, -1, -1, -1])
check(
    "Minkowski gammas satisfy the Clifford relation and anticommute with g5",
    all(
        np.allclose(gm[i] @ gm[j] + gm[j] @ gm[i], 2 * eta[i, j] * I4)
        for i in range(4)
        for j in range(4)
    )
    and all(np.allclose(g @ g5 + g5 @ g, 0) for g in gm),
)
slash_null = gm[0] - gm[3]  # p = (1, 0, 0, 1), lower index


def massless_states(c, B, X):
    return null_space(np.kron(slash_null, I16) + c * np.kron(B, X)).shape[1]


for bname, c, B in (("1", 1, I4), ("i g5", 1j, g5)):
    n = massless_states(c, B, A)
    check(
        f"mass term {bname} (x) A, A self-adjoint, dim ker 3: massless states {n} = 2 * 3",
        n == 6,
    )
J = np.zeros((16, 16), complex)
J[0, 1] = 1  # Jordan block: ker J^2 differs from ker J
J[2:, 2:] = np.diag(rng.uniform(1, 3, 14))
for bname, c, B in (("1", 1, I4), ("i g5", 1j, g5)):
    n, k = massless_states(c, B, J), null_space(J).shape[1]
    check(
        f"control mass term {bname} (x) J, dim ker {k}: massless states {n} != 2 * {k}",
        n != 2 * k,
    )

print("--- premise: residual gauge generator acts identically on L and R (1 (x) T)")


def commuting_generator(charges_on_kernel):
    q = list(charges_on_kernel) + list(rng.integers(-3, 4, 13))
    return U @ np.diag(q).astype(complex) @ U.conj().T


def kernel_charges(M, gen, P):
    ker = null_space(M)
    u, s, _ = np.linalg.svd(P @ ker, full_matrices=False)
    basis = u[:, s > TOL]
    return sorted(
        np.round(np.linalg.eigvalsh(basis.conj().T @ gen @ basis), 6).tolist()
    )


M = np.kron(g5, A)
kinetic = [np.kron(gm[0] @ g, I16) for g in gm]  # psi^dagger g0 g^mu psi
mass_form = np.kron(gm[0], I16) @ (1j * M)  # psi^dagger g0 (i g5 x A) psi


def symmetry_of_action(gen):
    return all(np.allclose(gen @ K, K @ gen) for K in [*kinetic, mass_form])


T1 = commuting_generator([1, 2, 3])
# T2 equals T1 on the range of A and differs only on ker A, so A T1 = T2 A
T2 = T1 + U @ np.diag([-2, -2, 2] + [0] * 13).astype(complex) @ U.conj().T
same = np.kron(I4, T1)
check("1 (x) T is a symmetry of the quadratic action", symmetry_of_action(same))
check(
    "1 (x) T: same charges on L and R zero modes",
    kernel_charges(M, same, PL) == kernel_charges(M, same, PR),
)
split = np.kron(pL, T1) + np.kron(pR, T2)
check("A T1 = T2 A", np.allclose(A @ T1, T2 @ A))
check(
    "control P_L (x) T1 + P_R (x) T2 is also a symmetry of the quadratic action",
    symmetry_of_action(split),
)
cl, cr = kernel_charges(M, split, PL), kernel_charges(M, split, PR)
check(
    f"control: counts equal ({len(cl)}, {len(cr)}) but zero-mode charges differ",
    len(cl) == len(cr) and cl != cr,
)

print("--- premise: no projection correlating g5 with internal degrees of freedom")


def internal_projector(kept_kernel):
    keep = [1] * kept_kernel + [0] * (3 - kept_kernel) + [1] * 13
    return U @ np.diag(keep).astype(complex) @ U.conj().T


def projected_counts(M, Pi):
    w, v = np.linalg.eigh(Pi)
    Q = v[:, w > 0.5]
    ker = Q @ null_space(M @ Q)
    return tuple(int(np.linalg.matrix_rank(P @ ker, tol=TOL)) for P in (PL, PR))


nl, nr = projected_counts(M, np.kron(I4, internal_projector(2)))
check(f"projection 1 (x) pi: N_L={nl} N_R={nr}", nl == nr == 4)
chiral_projection = np.kron(pL, internal_projector(3)) + np.kron(
    pR, internal_projector(1)
)
check(
    "control projection commutes with kinetic and mass forms",
    symmetry_of_action(chiral_projection),
)
nl, nr = projected_counts(M, chiral_projection)
check(f"control P_L (x) pi_L + P_R (x) pi_R: N_L={nl} N_R={nr}", nl != nr)

print("--- vertex classification (premise of the H1 verdict)")
top = np.linalg.multi_dot(G)
check(
    "product of all 13 gammas is proportional to 1 (13D rank r and 13-r are one matrix)",
    np.allclose(top, top[0, 0] * np.eye(64)) and abs(top[0, 0]) > 0.5,
)
internal_only = []
for k in range(5):
    for c in list(itertools.combinations(range(9), k))[:5]:
        T = np.eye(64)
        for a in c:
            T = T @ G[4 + a]
        W = G[0] @ T  # psi^dagger G0 T psi: term with no 4D vector index
        internal_only.append(
            np.allclose(PL @ W @ PL, 0) and np.allclose(PR @ W @ PR, 0)
        )
check(
    "terms with no 4D gamma connect L with R only (mass type, not gauge currents)",
    all(internal_only),
)

X = rand_c(16, 16)
X = X + X.conj().T


def mass_basis_couplings(mass_left):
    """Vertex g^mu (x) X between mass eigenstates of M_L = u diag(s) v^dagger.

    g_L = v^dagger X v, g_R = u^dagger X u, hence g_R = W g_L W^dagger with W = u^dagger v.
    The unitary equivalence alone is empty; the content is whether W commutes with the mass.
    """
    u, s, vh = np.linalg.svd(mass_left)
    v = vh.conj().T
    gl, gr, W = v.conj().T @ X @ v, u.conj().T @ X @ u, u.conj().T @ v
    assert np.allclose(gr, W @ gl @ W.conj().T)
    return gl, gr, float(np.linalg.norm(W @ np.diag(s) - np.diag(s) @ W))


def hermitian(spectrum):
    return U @ np.diag(spectrum).astype(complex) @ U.conj().T


# distinct |eigenvalues| of both signs: the statement holds element by element
distinct = np.linspace(1, 4, 16) * np.array([1, -1] * 8)
gl, gr, comm = mass_basis_couplings(hermitian(distinct))
check(f"self-adjoint, distinct |ev|: ||[W, mass]|| = {comm:.1e}", comm < TOL)
check(
    "self-adjoint, distinct |ev|: |g_L| = |g_R| for every pair",
    np.allclose(np.abs(gl), np.abs(gr)),
)
# symmetric spectrum (+-ev, as for a sphere Dirac operator): only the invariant form survives
gl, gr, comm = mass_basis_couplings(hermitian(np.linspace(-4, 4, 16)))
check(f"self-adjoint, +-ev pairs: ||[W, mass]|| = {comm:.1e}", comm < TOL)
check(
    "self-adjoint, +-ev pairs: elementwise moduli depend on the basis inside a degenerate pair",
    not np.allclose(np.abs(gl), np.abs(gr)),
)
# mass basis built from the eigenbasis E of D_int: V = E for L, U = E S for R, S = sign(eigenvalue)
spectrum = np.linspace(-4, 4, 16)
V_mass, U_mass = U, U @ np.diag(np.sign(spectrum))
mass = U_mass.conj().T @ hermitian(spectrum) @ V_mass
gl = V_mass.conj().T @ X @ V_mass
gr = U_mass.conj().T @ X @ U_mass
check(
    "same case, eigenbasis of D_int: (U = E sign, V = E) is a mass basis with mass |ev| "
    "and there |g_L| = |g_R| for every pair",
    np.allclose(mass, np.diag(np.abs(spectrum)))
    and np.allclose(np.abs(gl), np.abs(gr)),
)
# control: non-normal M_L has no such W, and its singular values are distinct (basis fixed up to phases)
gl, gr, comm = mass_basis_couplings(rand_c(16, 16))
check(
    f"control non-normal M_L: ||[W, mass]|| = {comm:.2f}, max ||g_L|-|g_R|| = "
    f"{np.max(np.abs(np.abs(gl) - np.abs(gr))):.3f}",
    comm > 0.1 and not np.allclose(np.abs(gl), np.abs(gr)),
)

print("ALL_PASS" if not failures else f"FAILED: {failures}")
sys.exit(1 if failures else 0)

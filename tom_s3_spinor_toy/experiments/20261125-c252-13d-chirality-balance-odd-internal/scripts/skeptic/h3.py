# ruff: noqa
import numpy as np, runpy, sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ns=runpy.run_path('h1.py')
G,kron,g4,g5,I4,I16,P,decomp=[ns[k] for k in ['G','kron','g4','g5','I4','I16','P','decomp']]
rng=np.random.default_rng(5)
# Pauli term F_{01} K_a Gamma^{01a}, random K_a(y) internal multiplication op (hermitian)
M=0*G[0]
for a in range(4,13):
    Ka=rng.normal(size=(16,16)); Ka=Ka+Ka.T
    M=M+G[0]@G[1]@G[a]@kron(I4,Ka)
d=decomp(M); print("Pauli term 4D structures:",list(d.keys()))
PL=kron((I4-g5)/2,P); PR=kron((I4+g5)/2,P)
Lb=PL@M@PL; Rb=PR@M@PR; LR=PL@M@PR
print("||L-L block||,||R-R block||,||L-R block||:",np.linalg.norm(Lb),np.linalg.norm(Rb),np.linalg.norm(LR))
# same-chirality blocks of sigma^{01} g5: compare L block vs R block up to sign
t=decomp(M)['t23']
print("on ker: ||P t P||=",np.linalg.norm(P@t@P))

# ruff: noqa
exec(open('h2b.py').read().split('def run')[0])
d3=6
Dn=kron(g5,kron(D6,np.eye(d3))); I=np.eye(Dn.shape[0])
w,V=np.linalg.eigh(Dn); Z=V[:,abs(w)<1e-8]
c=np.linalg.eigvalsh(Z.conj().T@kron(g5,I[:Dn.shape[0]//4,:Dn.shape[0]//4])@Z)
print("10D DIRAC (no Weyl), S3 as pure multiplicity 6: components N_L,N_R=",(c<0).sum(),(c>0).sum())

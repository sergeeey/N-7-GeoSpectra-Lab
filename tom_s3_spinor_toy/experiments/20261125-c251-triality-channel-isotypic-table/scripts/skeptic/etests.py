# ruff: noqa
import numpy as np, sys, itertools
sys.path.insert(0, __file__.replace("\\", "/").rsplit("/", 2)[0])  # the scripts/ folder
import triality_isotypic_table as T
pairs,Rv,Rs,Rc=T.build_modules()
reps={'v':Rv,'s':Rs,'c':Rc}
def table(B,tol=1e-9):
    T.NUMERIC_TOL=tol
    g={r:T.gens(B,R) for r,R in reps.items()}
    out={p:T.hom_dim(g[p[0]],g[p[1]])[0] for p in ['vv','ss','cc','vs','vc','sc']}
    return out
# E1: su(3) embedded via its adjoint 8 -> so(8)
lam=np.zeros((8,3,3),complex)
lam[0][0,1]=lam[0][1,0]=1; lam[1][0,1]=-1j;lam[1][1,0]=1j; lam[2][0,0]=1;lam[2][1,1]=-1
lam[3][0,2]=lam[3][2,0]=1; lam[4][0,2]=-1j;lam[4][2,0]=1j; lam[5][1,2]=lam[5][2,1]=1
lam[6][1,2]=-1j;lam[6][2,1]=1j; lam[7]=np.diag([1,1,-2])/np.sqrt(3)
f=np.zeros((8,8,8))
for a in range(8):
  for b in range(8):
    com=lam[a]@lam[b]-lam[b]@lam[a]
    for c in range(8): f[a,b,c]=np.real(np.trace(com@lam[c])/(4j))
ad=[f[a] .T*0 + np.array([[f[a,b,c] for b in range(8)] for c in range(8)]) for a in range(8)]
print("adjoint antisym:",all(np.allclose(X,-X.T) for X in ad))
# coefficients in E_ab basis (script: E[a,b]=1,E[b,a]=-1)
B=np.array([[X[a,b] for (a,b) in pairs] for X in ad]).T
recon=[sum(B[k,i]*Rv[k] for k in range(28)) for i in range(8)]
print("recon ok:",all(np.allclose(r,X) for r,X in zip(recon,ad)))
print("E1 adjoint su(3):",table(B))
# E2: tolerance sweep for script's su(3) and g2
e=np.eye(8)
g2=T.sub_basis([T.stab_map(Rv,e[0]),T.stab_map(Rs,e[0]),T.stab_map(Rc,e[0])])
su3=T.sub_basis([T.stab_map(Rv,e[0]),T.stab_map(Rs,e[0]),T.stab_map(Rc,e[0]),T.stab_map(Rv,e[1])])
for tol in [1e-4,1e-7,1e-12]:
    print("E2 tol",tol,"g2",table(g2,tol),"su3",table(su3,tol))
# E3: generic frame: stabilizers of random unit vectors u (v), w (s), and y (v, orthogonal to u)
rng=np.random.default_rng(3); u=rng.normal(size=8);u/=np.linalg.norm(u); w=rng.normal(size=8);w/=np.linalg.norm(w)
B7s=T.sub_basis([T.stab_map(Rs,w)]); Bg=T.sub_basis([T.stab_map(Rv,u),T.stab_map(Rs,w)])
y=rng.normal(size=8); y-= (y@u)*u; y/=np.linalg.norm(y)
Bsu=T.sub_basis([T.stab_map(Rv,u),T.stab_map(Rs,w),T.stab_map(Rv,y)])
print("E3 dims so7s/g2/su3:",B7s.shape[1],Bg.shape[1],Bsu.shape[1])
print("E3 so7_s(w):",table(B7s)); print("E3 g2(u,w):",table(Bg)); print("E3 su3(u,w,y):",table(Bsu))

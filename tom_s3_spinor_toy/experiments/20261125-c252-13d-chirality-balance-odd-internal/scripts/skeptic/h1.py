# ruff: noqa
import numpy as np, itertools
rng=np.random.default_rng(1)
s0=np.eye(2);s1=np.array([[0,1],[1,0]],complex);s2=np.array([[0,-1j],[1j,0]]);s3=np.diag([1.,-1]).astype(complex)
def kron(*a):
    r=np.eye(1)
    for x in a: r=np.kron(r,x)
    return r
def cliff(k):  # 2k+1 hermitian anticommuting gammas of size 2^k
    g=[]
    for j in range(k):
        pre=[s3]*j; post=[s0]*(k-j-1)
        g.append(kron(*pre,s1,*post)); g.append(kron(*pre,s2,*post))
    g.append(kron(*[s3]*k)); return g
g4=cliff(2)[:4]; g5=g4[0]@g4[1]@g4[2]@g4[3]
assert np.allclose(g5@g5,np.eye(4))
g9=cliff(4)  # 9 gammas 16x16
I4=np.eye(4);I16=np.eye(16)
G=[kron(g,I16) for g in g4]+[kron(g5,a) for a in g9]
for i in range(13):
    for j in range(13):
        ac=G[i]@G[j]+G[j]@G[i]
        assert np.allclose(ac,2*(i==j)*np.eye(64))
print("13 anticommuting gammas OK; product of 9 internal ~ g5 x 1 :",
      np.allclose(np.linalg.multi_dot(G[4:])/np.linalg.multi_dot(G[4:])[0,0], kron(g5,I16)/kron(g5,I16)[0,0]))
# F1: random hermitian D9 with 3-dim kernel
U,_=np.linalg.qr(rng.normal(size=(16,16))+1j*rng.normal(size=(16,16)))
ev=np.r_[np.zeros(3),rng.uniform(0.5,3,13)*rng.choice([-1,1],13)]
D9=U@np.diag(ev)@U.conj().T
D13=kron(g5,D9)
w,V=np.linalg.eigh(D13); Z=V[:,np.abs(w)<1e-9]
chi=Z.conj().T@kron(g5,I16)@Z
cw=np.linalg.eigvalsh(chi)
print("dim ker",Z.shape[1]," N_L,N_R",(cw<0).sum(),(cw>0).sum())
# 4D Clifford basis
B={'1':I4,'g5':g5}
for m in range(4): B[f'v{m}']=g4[m]; B[f'a{m}']=g4[m]@g5
for m,n in itertools.combinations(range(4),2): B[f't{m}{n}']=g4[m]@g4[n]
def decomp(M):  # M (64x64) = sum_B B (x) M_B
    out={}
    for k,b in B.items():
        Mb=np.einsum('ij,iajb->ab',np.linalg.inv(b).T, M.reshape(4,16,4,16))/4
        if np.linalg.norm(Mb)>1e-10: out[k]=Mb
    return out
P=U[:,:3]@U[:,:3].conj().T  # projector onto ker D9
def ALR(M,mu=0):
    d=decomp(M); gV=d.get(f'v{mu}',0*I16); gA=d.get(f'a{mu}',0*I16)
    # gamma^mu (gV + gA g5): P_R part (g5=+1) coeff gV+gA, P_L gV-gA, restricted to ker
    gL=P@(gV-gA)@P; gR=P@(gV+gA)@P
    nL,nR=np.linalg.norm(gL),np.linalg.norm(gR)
    return (nL-nR)/(nL+nR+1e-300), np.linalg.norm(gL-gR)
# enumerate structures carrying exactly one external index mu=0, ranks 1..5
ext=[0]; inter=list(range(4,13))
def prod(idx): return np.linalg.multi_dot([G[i] for i in idx]) if len(idx)>1 else G[idx[0]]
for r in range(1,6):
    res=set()
    for c in itertools.combinations(inter,r-1):
        idx=(0,)+c; M=prod(idx)
        res.add(tuple(sorted(k[0] for k in decomp(M))))
    print(f"rank {r} Gamma^(mu a..): 4D structure types {res}")
# structures with 3 external, 2 external + 1 internal (rank 3)
print("Gamma^{012}:",list(decomp(prod((0,1,2))).keys()))
print("Gamma^{01 a}:",list(decomp(prod((0,1,4))).keys()))
print("Gamma^{abc}:",list(decomp(prod((4,5,6))).keys()))
# vertex test: gamma^mu (x) X for random X (any internal operator incl odd in g^a)
worst=0
for t in range(200):
    X=rng.normal(size=(16,16))+1j*rng.normal(size=(16,16)); X=X+X.conj().T
    a,dn=ALR(kron(g4[0],X)); worst=max(worst,abs(a),dn)
print("max |A_LR|, ||gL-gR|| over 200 random X, vertex Gamma^mu x X:",worst)
# all rank-1 and rank-3 Dirac-operator terms with one mu index, random real coefficients (any omega/torsion)
worst=0
for t in range(50):
    M=rng.normal()*G[0]
    for c in itertools.combinations(inter,2): M=M+rng.normal()*prod((0,)+c)
    # internal coefficient functions -> multiply by random internal hermitian operator commuting structure: use (1 x Y) M (1 x Y')
    Y=rng.normal(size=(16,16)); Y=Y+Y.T
    M=M@kron(I4,Y)
    a,dn=ALR(M); worst=max(worst,abs(a),dn)
print("rank1+rank3 one-mu terms, max |A_LR|, ||gL-gR||:",worst)
# control: an axial term Gamma^{mu a} (rank 2, not in Dirac operator) must give A_LR!=0
a,dn=ALR(prod((0,4))@kron(I4,np.eye(16))+0.7*G[0])
print("CONTROL Gamma^mu + 0.7*Gamma^{mu a}: A_LR, ||gL-gR||:",a,dn)

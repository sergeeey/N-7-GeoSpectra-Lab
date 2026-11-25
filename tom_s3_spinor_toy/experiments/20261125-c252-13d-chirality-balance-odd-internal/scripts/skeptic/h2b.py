# ruff: noqa
import numpy as np
rng=np.random.default_rng(2)
def kron(*a):
    r=np.eye(1)
    for x in a: r=np.kron(r,x)
    return r
s0=np.eye(2);s1=np.array([[0,1],[1,0]],complex);s2=np.array([[0,-1j],[1j,0]]);s3=np.diag([1.,-1]).astype(complex)
g5=np.diag([1,1,-1,-1]).astype(complex)  # chirality basis
# finite model: S6 spinor space = V+ (+) V-, D6 odd wrt g7, index 1: dim V+ = n+1, dim V- = n
n=20; Dp=rng.normal(size=(n,n+1))+1j*rng.normal(size=(n,n+1))  # V+ -> V-, generic rank n => ker on V+ dim 1
D6=np.zeros((2*n+1,2*n+1),complex); D6[n+1:,:n+1]=Dp; D6[:n+1,n+1:]=Dp.conj().T
g7=np.diag(np.r_[np.ones(n+1),-np.ones(n)]).astype(complex)
k6=np.linalg.eigvalsh(D6); print("ker D6",(abs(k6)<1e-9).sum(),"index",np.trace(g7@np.eye(len(g7))).real)
def run(D3,label):
    d3=D3.shape[0]
    D9=kron(D6,np.eye(d3))+kron(g7,D3)   # anticommuting split
    I9=np.eye(D9.shape[0])
    # (i) 13D Dirac, factorised: kernel of g5 x D9
    w,V=np.linalg.eigh(kron(g5,D9)); Z=V[:,abs(w)<1e-8]
    c=np.linalg.eigvalsh(Z.conj().T@kron(g5,I9)@Z)
    # (ii) 10D Weyl on M4xS6 with S3 as pure multiplicity (no D3 in operator): G11=g5 x g7, restrict +1
    Dn=kron(g5,kron(D6,np.eye(d3))); G11=kron(g5,kron(g7,np.eye(d3)))
    Pw=(np.eye(len(G11))+G11)/2
    wq,Vq=np.linalg.eigh(Pw); Q=Vq[:,wq>0.5]
    u,sv,vh=np.linalg.svd(Dn@Q); null=vh.conj().T[:,np.r_[sv,np.zeros(Q.shape[1]-len(sv))]<1e-8]; Z2=Q@null
    c2=np.linalg.eigvalsh(Z2.conj().T@kron(g5,I9)@Z2)
    print(f"{label}: 13D-Dirac N_L,N_R=({(c<0).sum()},{(c>0).sum()}) | 10D-Weyl+S3 multiplicity N_L,N_R=({(c2<0).sum()},{(c2>0).sum()})")
# round S3 Dirac: spectrum +-(k+3/2), no kernel; toy: 2-dim spin factor x 3 modes
run(np.diag([1.5,-1.5,2.5,-2.5,2.5,-2.5]).astype(complex),"D3 gapped (round-like), mult 6")
run(np.diag([0,0,0,1.5,-1.5,2.5]).astype(complex),"D3 with 3-dim kernel")
print("spinor mult (n+1)(n+2):",[(k+1)*(k+2) for k in range(6)]," scalar (n+1)^2:",[(k+1)**2 for k in range(6)])

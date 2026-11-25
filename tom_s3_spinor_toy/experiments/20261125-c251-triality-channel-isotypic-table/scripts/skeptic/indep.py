# ruff: noqa
import numpy as np, itertools, sys
sys.path.insert(0, __file__.replace("\\", "/").rsplit("/", 2)[0])  # the scripts/ folder
import triality_isotypic_table as T
rng=np.random.default_rng(7)
# ---- (A1) script's Cayley-Dickson octonions
def m(a,b): return T.cd_mul(a,b)
ok_alt=ok_norm=0; assoc=0
for _ in range(200):
    x,y=rng.normal(size=8),rng.normal(size=8)
    ok_alt=max(ok_alt,np.abs(m(m(x,x),y)-m(x,m(x,y))).max(),np.abs(m(m(y,x),x)-m(y,m(x,x))).max())
    ok_norm=max(ok_norm,abs(np.linalg.norm(m(x,y))-np.linalg.norm(x)*np.linalg.norm(y)))
    z=rng.normal(size=8); assoc=max(assoc,np.abs(m(m(x,y),z)-m(x,m(y,z))).max())
e=np.eye(8)
print("CD: alternativity resid %.1e, norm-mult resid %.1e, max associator %.2f (nonzero => not quaternionic), e0 unit:"%(ok_alt,ok_norm,assoc),
      all(np.allclose(m(e[0],e[a]),e[a]) and np.allclose(m(e[a],e[0]),e[a]) for a in range(8)))
# ---- independent model: Fano-plane octonions, gammas 16x16, chirality projection
lines=[(1,2,4),(2,3,5),(3,4,6),(4,5,7),(5,6,1),(6,7,2),(7,1,3)]
M=np.zeros((8,8,8))
for a in range(8): M[0,a,a]=M[a,0,a]=1
for a in range(1,8): M[a,a,0]=-1
for (i,j,k) in lines:
    for (p,q,r) in [(i,j,k),(j,k,i),(k,i,j)]:
        M[p,q,r]=1; M[q,p,r]=-1
def fm(x,y): return np.einsum('a,b,abc->c',x,y,M)
fa=fn=0
for _ in range(200):
    x,y=rng.normal(size=8),rng.normal(size=8)
    fa=max(fa,np.abs(fm(fm(x,x),y)-fm(x,fm(x,y))).max()); fn=max(fn,abs(np.linalg.norm(fm(x,y))-np.linalg.norm(x)*np.linalg.norm(y)))
print("Fano: alt %.1e norm %.1e"%(fa,fn))
L=[np.array([fm(e[a],e[j]) for j in range(8)]).T for a in range(8)]
G=[np.block([[np.zeros((8,8)),L[a]],[-L[a].T,np.zeros((8,8))]]) for a in range(8)]  # real gammas, G^2=-1 : Cl(0,8)
print("Clifford:",all(np.allclose(G[a]@G[b]+G[b]@G[a],-2*(a==b)*np.eye(16)) for a in range(8) for b in range(8)))
pairs=list(itertools.combinations(range(8),2))
Rv=[];Sp=[];Sm=[]
for a,b in pairs:
    E=np.zeros((8,8));E[a,b]=-1;E[b,a]=1   # sign chosen so that [.,.] matches spin rep 1/2 G_a G_b
    Rv.append(E); S=0.5*G[a]@G[b]; Sp.append(S[:8,:8]); Sm.append(S[8:,8:])
# homomorphism check (same structure constants)
def sc(R):
    A=np.array([r.ravel() for r in R]).T
    return np.array([[np.linalg.lstsq(A,(R[k]@R[l]-R[l]@R[k]).ravel(),rcond=None)[0] for l in range(28)] for k in range(28)])
fv=sc(Rv); print("hom S+:",np.allclose(sc(Sp),fv),"hom S-:",np.allclose(sc(Sm),fv))
if not np.allclose(sc(Sp),fv):
    Rv=[-r for r in Rv]; fv=sc(Rv); print("flipped vector sign; hom S+:",np.allclose(sc(Sp),fv),np.allclose(sc(Sm),fv))
reps={'v':Rv,'s':Sp,'c':Sm}
def null(Mx,tol=1e-9):
    u,s,vt=np.linalg.svd(Mx); r=(s>tol*max(1,s.max())).sum(); return vt[r:].T
def stab(R,w): return np.array([r@w for r in R]).T
subs={'so8':np.eye(28),'so7v':null(stab(Rv,e[0])),'so7s':null(stab(Sp,e[0])),'so7c':null(stab(Sm,e[0])),
      'g2':null(np.vstack([stab(Rv,e[0]),stab(Sp,e[0])])),
      'su3':null(np.vstack([stab(Rv,e[0]),stab(Sp,e[0]),stab(Rv,e[1])]))}
so6=np.zeros((28,15));c=0
for k,(a,b) in enumerate(pairs):
    if a>=2 and b>=2: so6[k,c]=1;c+=1
subs['so6']=so6
def gens(B,R): return [sum(cc[k]*R[k] for k in range(28)) for cc in B.T]
for name,B in subs.items():
    X=gens(B,Rv); n=len(X)
    A=np.array([x.ravel() for x in X]).T
    ad=np.zeros((n,n,n))
    for i in range(n):
        for j in range(n):
            ad[i][:,j]=np.linalg.lstsq(A,(X[i]@X[j]-X[j]@X[i]).ravel(),rcond=None)[0]
    K=np.einsum('iab,jba->ij',ad,ad); ev=np.linalg.eigvalsh((K+K.T)/2)
    h=rng.normal(size=n); H=np.einsum('i,iab->ab',h,ad); rank=null(H).shape[1]
    # Cartan = centralizer of generic element
    Cb=null(H)  # coords in sub basis
    Hs=[B@cb for cb in Cb.T]  # coords in so8 basis
    # weights per rep: simultaneous eigen of i*H_k
    def weights(R):
        mats=[sum(hh[k]*R[k] for k in range(28)) for hh in Hs]
        gen=sum(rng.normal()*mm for mm in mats)
        w,V=np.linalg.eig(1j*gen)
        return np.array([[np.real(V[:,q].conj()@(1j*mm)@V[:,q])/np.real(V[:,q].conj()@V[:,q]) for mm in mats] for q in range(8)])
    W={r:weights(R) for r,R in reps.items()}
    # roots = weights of adjoint restricted
    def adw():
        mats=[np.einsum('i,iab->ab',cb,ad) for cb in Cb.T]
        gen=sum(rng.normal()*mm for mm in mats); w,V=np.linalg.eig(1j*gen)
        ws=np.array([[np.real(V[:,q].conj()@(1j*mm)@V[:,q])/np.real(V[:,q].conj()@V[:,q]) for mm in mats] for q in range(n)])
        return ws[np.linalg.norm(ws,axis=1)>1e-6]
    roots=adw(); g0=rng.normal(size=rank); pos=[r for r in roots if r@g0>0]
    sums=[]
    for S in itertools.product([0,1],repeat=len(pos)):
        v=sum((s*p for s,p in zip(S,pos)),np.zeros(rank)); sums.append((v,(-1)**sum(S)))
    def homC(i,j):
        nus=np.array([b-a for a in W[i] for b in W[j]]); tot=0
        for v,sg in sums: tot+=sg*np.sum(np.linalg.norm(nus-v,axis=1)<1e-6)
        return tot
    print(f"{name}: dim {n} Killing eig range [{ev.min():.2f},{ev.max():.2f}] rank {rank} #roots {len(roots)} | Hom vs={homC('v','s')} vc={homC('v','c')} sc={homC('s','c')} self={homC('v','v')}/{homC('s','s')}/{homC('c','c')}")

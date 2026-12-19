"""N16. Exakte Herleitung aus der Wirkung. Alle Grössen sind dimensionslos."""
from functools import lru_cache
import sympy as s

Q=s.Rational
K,t=s.symbols("k t", real=True)
p=s.Matrix(s.symbols("p4 p6"))
z=s.Matrix(s.symbols("z12:16"))
zero={v:0 for v in (*z,*p)}
chain=(0,1,2,3,4,5,6,11,12,13,14,15,7,8,9,10)
J=chain[8:12]
Y=dict(zip(chain,[-5,-4,-3,Q(-7,4)]+[Q(-97+30*i,64) for i in range(8)]+[2,3,4,5]))
v=(8,9,9,-26)
h=Q(1,8)
D=Q(15,4)*Q(3,722)**Q(1,4)
pulse={4:p[0],6:p[1]}
def gradient(f,vec):
    return s.Matrix([s.diff(f,i).subs(zero) for i in vec])
@lru_cache(None)
def action(sig):
    """Liefert jeden Zielterm von S/D mit seinem eigenen Zielgewicht."""
    X={j:Q(1,8) for j in chain}
    y=Y.copy()
    for j,a,d in zip(J,z,v):
        X[j]+=sig*Q(d,32768)
        y[j]+=a
    assert min(X.values())>0 and sum(X[j] for j in chain[4:12])==1
    L={}
    for n,j in enumerate(chain):
        L[j]=-X[j]/2
        for a,b in enumerate((1,-9,16,-8),1):
            if a>n: break
            i=chain[n-a]
            gap=y[j]-y[i]-(pulse.get(i,0) if n>=8 else 0)
            L[j]-=X[j]*b*gap**2/38
        L[j]=s.expand(L[j])
    return L
g=gradient(sum(action(0).values()),z)
local=s.Matrix([s.diff(action(0)[j],a).subs(zero) for j,a in zip(J,z)])
assert local==s.ones(4,1)*Q(15,4864)
assert g==s.Matrix([Q(15,1216),-Q(49,1216),Q(15,9728),-Q(17,4864)])

@lru_cache(None)
def blocks(sig):
    L=sum(action(sig).values())
    H=s.hessian(L,z)
    B=s.hessian(L,(*z,*p))[:4,4:]
    P=s.hessian(L,p)
    assert P[0,1]==0
    return H,B,P,gradient(L,z),gradient(L,p)

@lru_cache(None)
def forward(sig):
    """Bei der Geburt von j wird nur der lokale Eingangsterm variiert."""
    pos={}
    for j,a,b in zip(J,z,local):
        eq=s.diff(action(sig)[j],a)-b+K*a
        assert s.diff(eq,a)==K   # 1 - 9 + 16 - 8 = 0
        pos[a]=s.expand(-eq.subs(pos).subs(a,0)/K)
        assert not set(z).intersection(pos[a].free_symbols)
        assert s.expand(eq.subs(pos))==0
    u=s.Matrix([pos[a] for a in z])
    return u.subs(zero),u.jacobian(p)
def preload(mode):
    return local if mode=="F" else g
@lru_cache(None)
def law(mode,sig):
    """z=m+T p. Die Wirkung hat linearen Koeffizienten l und Mischterm G."""
    H,B,P,gz,r=blocks(sig)
    A=K*s.eye(4)+H
    f=gz-preload(mode)
    if mode=="S":
        inv=A.inv(method="DM")
        m=-inv*f
        T=-inv*B
        l=r+B.T*m
        q=P+B.T*T
    elif mode in ("F","C"):
        # C ändert nur den linearen Ausleseterm der Vorwärtsrechnung.
        m,T=forward(sig)
        l=r+B.T*m+T.T*(f+A*m)
        q=P+B.T*T+T.T*B+T.T*A*T
    else:
        raise ValueError(mode)
    return m,T,l.applyfunc(s.cancel),s.cancel(q[0,1])
@lru_cache(None)
def functions(mode):
    _,_,plus,a=law(mode,1)
    _,_,minus,b=law(mode,-1)
    u=(plus-minus).applyfunc(s.cancel)
    return dict(u4=u[0],u6=u[1],R=s.cancel(u[1]/u[0]),Gplus=a,Gminus=b)

@lru_cache(None)
def sensitivity(mode,sig):
    """Gemeinsame Sollwertänderung δ von Uhr 13. Linearer Zusatz -k δ z13."""
    e=s.Matrix([0,1,0,0])
    m,T,l,G=law(mode,sig)
    H,B,P,gz,r=blocks(sig)
    A=K*s.eye(4)+H
    if mode=="S":
        dm=A.inv(method="DM")*K*e
        dl=-K*T.T*e
    else:
        M=s.zeros(4)
        for j,u in enumerate(z):
            for i in range(j):
                M[j,i]=s.diff(action(sig)[J[j]],u,z[i])
        dm=(s.eye(4)+M/K).inv()*e
        dl=B.T*dm+T.T*(A*dm-K*e)
    return dm.applyfunc(s.cancel),dl.applyfunc(s.cancel)

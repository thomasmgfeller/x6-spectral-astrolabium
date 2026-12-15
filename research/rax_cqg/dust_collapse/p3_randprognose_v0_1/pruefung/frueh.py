# SPDX-License-Identifier: Apache-2.0
"""Leser für eine abgeschlossene frühe Teilordnung. Er sieht weder N noch die Randwerte."""
from fractions import Fraction as Q

P=(0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22)
Z=(15,17,20,22)
K=2**21
H=Q(1,2**20)
S=Q(786361718748578919257229775609,2*10**32)
I=(3,4,15,16,17,19,22)
L=(11,16,17,20)
A=(12,13)
B=(14,18,19,22)
# Die sieben Zeilen an den Zielen 21,23 sowie T der beiden zulässigen Fortsetzungen.
C21=(0,0,16,-9,-9,1,Q(20225,256))
C23=(-8,1,-8,16,16,-9,-9)
D25=(0,-9,0,-8,-8,16,16)
D26=(0,16,0,0,0,-8,-8)

def interval(box,x):
    # Nach jeder Division nach aussen runden, damit die Nenner klein bleiben.
    M=10**60
    return box.Box(Q(x.l*M//1,M),Q(-(-x.h*M//1),M))

def solve(box,M,rhs):
    a=[[box.asbox(x) for x in row]+[v] for row,v in zip(M,rhs,strict=True)]
    low=[]
    for i in range(len(a)):
        j=max(range(i,len(a)),key=lambda j:abs(a[j][i].h+a[j][i].l))
        a[i],a[j]=a[j],a[i]
        b=a[i][i];low.append(min(abs(b.l),abs(b.h)))
        # Die Intervalldivision verwirft jeden Pivot, der null enthalten kann.
        a[i]=[interval(box,x/b)for x in a[i]]
        for j in range(len(a)):
            if i!=j:
                u=a[j][i]
                a[j]=[interval(box,x-u*y)for x,y in zip(a[j],a[i],strict=True)]
    return [r[-1]for r in a],min(low)

def moments(env,pkt,box,eps=None):
    # Die einzigen variablen Eingaben sind Messwerte aus P und die Stellervorgabe W.
    assert set(pkt)=={'t','w','W','digits'}
    assert set(map(int,pkt['t']))==set(P)-{0,1,2}
    assert set(map(int,pkt['w']))==set(P)-set(Z)-{0,1,2,3,7}
    if eps is None:eps=Q(1,2*10**pkt['digits'])+Q('1e-40')
    t={int(i):box.around(Q(v),eps) for i,v in pkt['t'].items()}
    w={int(i):box.around(Q(v),eps) for i,v in pkt['w'].items()}
    t.update({0:box.Box(0),1:box.Box(1),2:box.Box(2+Q(32,K))})
    w.update({i:box.Box(0)for i in Z});w.update({i:box.Box(Q(1,8))for i in range(4)})
    w[7]=box.Box(S)
    assert sorted(w)==sorted(t)==list(P)
    d={i:t[7]-t[i] for i in P}
    z={i:t[i]-v for i,v in zip(Z,env['tau'],strict=True)}
    ext={i:K*(z[i]-sum(z.values())/5)for i in Z}
    ext.update({3:K*(t[3]-Q(19,6))-(pkt['W']-2048),7:K*(t[7]-7)})
    J={i:box.Box(0)for i in P}
    for (i,j),a in env['past'].items():
        b=a*w[j]*(t[j]-t[i]);J[i]+=b;J[j]-=b
    r={i:ext.get(i,0)-J[i]for i in P}
    def fit(i,j):
        slope=interval(box,(r[i]-r[j])/(d[i]-d[j]))
        return r[i]-d[i]*slope,slope
    u,v=fit(12,13);h,g=fit(14,18)
    sumL=-r[7]-r[12]-r[13]-r[14]-r[18]-(h+d[19]*g)-(h+d[22]*g)
    gap=d[16]+d[17]+d[20]-3*d[11]
    w[8]=interval(box,(4*r[11]-sumL)/(8*gap))
    X={8:-r[11]/8-d[11]*w[8]}
    X[9]=2*X[8]-u/8;w[9]=2*w[8]-v/8
    X[10]=(23*X[8]-2*u-h)/8;w[10]=(23*w[8]-2*v-g)/8
    return t,w,d,r,X,h,g,gap

def fields(env,pkt,box,eps=None):
    t,w,d,r,X,h,g,gap=moments(env,pkt,box,eps)
    for i in (8,9,10):
        assert w[i].l>0
        t[i]=t[7]+interval(box,X[i]/w[i])
    return t,w,d,r,X,h,g,gap

def read(env,pkt,box,eps=None):
    t,w,d,r,X,h,g,gap=fields(env,pkt,box,eps)
    mat=[];rhs=[]
    for i,a,b,l,j in zip(I,C21,C23,D25,D26,strict=True):
        main=-8*(X[8]+d[i]*w[8]) if i in L else h+g*d[i] if i in B else 0
        rhs.append(r[i]-main-j*H*d[i])
        mat.append([a,a*d[i],b,b*d[i],l,j,(l-j)*d[i]])
    (x,y,u,v,p,q,tag),pivot=solve(box,mat,rhs)
    if tag.covers(H) and tag.l>H/2:n=25
    elif tag.covers(0) and tag.h<H/2:n=26
    else:raise ValueError('Seitenast nicht identifiziert')
    T=n-1
    assert y.l>0 and v.l>0
    w[21]=y;t[21]=t[7]+interval(box,x/y)
    for j in range(23,T):
        w[j]=v/(T-23);t[j]=t[7]+interval(box,u/v)
    w[T]=box.Box(H);t[T]=t[7]+(p+q)/H
    # Feste Bibliothek möglicher Kopplungen. Auswahl erst nach der Auswertung der sieben Zeilen.
    C=env['couplings'][n]
    f={};A0={};e={};rho={}
    for i in (8,9,10):
        f[i]=sum(c*w[j]*(t[j]-t[l]) for (l,j),c in C.items()
                 if i<=j<=10 and not i<=l<=10)
        A0[i]=-(19+sum(c*(t[j]-t[l])*(t[j]-t[l])for (l,j),c in C.items()if j==i))/2
        e[i]=t[i]-t[i-1]-1;rho[i]=w[i]/S-1
    ks={i:interval(box,(f[i]+S*A0[i])/(rho[i]-e[i]))for i in (8,9,10)}
    k=ks[9]
    if k.l<=0 or max(z.l for z in ks.values())>min(z.h for z in ks.values()):
        raise ValueError('Steifigkeiten unverträglich')
    Qs={i:e[i]+interval(box,f[i]/k)for i in (8,9,10)}
    D=2*Qs[9]-Qs[8]-Qs[10]
    m=interval(box,(2*Qs[9]-e[9]-rho[9])/D)
    if m.l<=0:raise ValueError('Trägheit unzulässig')
    a=2*Qs[8]-Qs[9]-interval(box,(f[8]-S*A0[8])/(k*m))
    b=Qs[10]-Qs[9]-interval(box,(f[10]-S*A0[10])/(k*m))
    JT=-H*sum(c*(t[j]-t[i])for (i,j),c in C.items() if j==T)
    eT=(t[T]-t[0])/8-1
    Qs[T]=eT-interval(box,8*JT/k)
    c=Qs[T]-interval(box,(2*Qs[T]-eT)/m)
    state=[t[i]for i in range(n)]+[w[i]for i in range(n)]+[Qs[i]for i in [8,9,10,T]]
    return dict(n=n,state=state,theta=[k,m,a,b,c],tag=tag/H,pivot=pivot,ks=ks,
                contrast=(w[8]-w[9])/(w[8]+w[9]),delta=w[9]-w[8],gap=gap,
                regular=[d[12]-d[13],d[14]-d[18],gap,rho[9]-e[9],D])

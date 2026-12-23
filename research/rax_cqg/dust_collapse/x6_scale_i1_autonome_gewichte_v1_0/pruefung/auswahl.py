# SPDX-License-Identifier: Apache-2.0
"""I1.15 · Zuerst Wahl des Uhrenzweigs, dann lineare Elimination bei festem z."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from functools import lru_cache

S=2**21
K=2*S
EPS=Q('1e-11')
H=Q(1,2**20)
W7=Q(786361718748578919257229775609,2*10**32)
TAU={15:Q(196609,65536),17:Q(39,8),20:Q(39,8),22:Q(3103509814784168160466873,604462909807314587353088)}
AUS=(8,9,10)
ELTERN={0:(),1:(0,),2:(1,),3:(2,),4:(3,),5:(3,),6:(3,),7:(14,18,19,22),
        8:(7,),9:(8,),10:(9,),11:(4,5),12:(6,11),13:(4,5,6),14:(12,13),
        15:(2,),16:(15,),17:(0,),18:(16,17,20),19:(16,),20:(0,),21:(19,22),22:(1,17,20)}
EXTRA={(15,16):-EPS,(16,18):-EPS,(17,18):-EPS,(18,7):-EPS,(22,7):Q(-89,8),(22,21):Q(19969,256)}

@lru_cache(None)
def regel(s):
    if s not in (-1,1): raise ValueError('Signal muss ±1 sein.')
    e=24+(s+1)//2
    eltern={**ELTERN,**{i:(4,5,6,21) for i in range(23,e)},e:((23,) if s==-1 else (11,13,23,24))}
    @lru_cache(None)
    def vor(j):
        return frozenset(eltern[j]).union(*(vor(i) for i in eltern[j]))
    c={(i,j):(1,-9,16,-8,0)[min(4,sum(i in vor(k) for k in vor(j)))]+EXTRA.get((i,j),Q())
       for j in range(e+1) for i in sorted(vor(j))}
    f=(4,5,6,11,12,13,14,16,18,19,21,*range(23,e))
    w={**dict.fromkeys(range(4),Q(1,8)),**dict.fromkeys(TAU,Q()),7:W7,e:H}
    return e,c,f,w

def dez(q):
    return D(q.numerator)/D(q.denominator)

def quellen(a,d):
    return {15:Q(),17:(a-d*EPS)/2,20:(a+d*EPS)/2,22:-a}

def gauss(a):
    n=len(a)
    for k in range(n):
        i=max(range(k,n),key=lambda i:abs(a[i][k]))
        a[k],a[i]=a[i],a[k]
        if not a[k][k]:raise ValueError('Singuläres System')
        for i in range(k+1,n):
            if not a[i][k]:continue
            r=a[i][k]/a[k][k]
            for j in range(k+1,n+1):
                a[i][j]-=r*a[k][j]
    v=[None]*n
    for i in range(n-1,-1,-1):
        v[i]=(a[i][n]-sum(a[i][j]*v[j] for j in range(i+1,n)))/a[i][i]
    return v

def versuch(start,s,d,a,W,z):
    e,graph,f,fix=regel(s)
    c={ij:dez(v) for ij,v in graph.items() if v}
    p=quellen(a,d)
    t={0:D(0),1:D(1),2:dez(2+Q(32,S)),3:z,**{j:dez(TAU[j]+p[j]/K) for j in TAU}}
    for j in f:
        sp={i:v for (i,k),v in c.items() if k==j}
        A=sum(sp.values())
        B=sum(v*t[i] for i,v in sp.items())
        C=19+sum(v*t[i]*t[i] for i,v in sp.items())
        sig=s if j==21 else 1 if j==11 or j>=23 else -1
        t[j]=(B+sig*(B*B-A*C).sqrt())/A if A else C/(2*B)
    w={j:dez(q) for j,q in fix.items()}
    frei=[j for j in range(e) if j not in w]
    zeilen=[i for i in range(e) if i not in (7,*AUS)]
    rhs={**{i:dez(v) for i,v in enumerate(start)},**{j:dez(v) for j,v in p.items()},
         3:S*(z-dez(Q(19,6)))-(dez(W)-2048)}
    # Spalten der w_j, dann X_8, X_9, X_10, t_7, T. Schlüssel > e für X_j.
    spalten=frei+[e+j for j in AUS]+[7,e]
    assert len(spalten)==len(zeilen)
    A={i:dict.fromkeys(spalten+[-1],D(0)) for i in zeilen}
    for i in zeilen:A[i][-1]=rhs.get(i,D(0))
    for (i,j),v in c.items():
        if i not in A:continue
        for h in ((i,j) if j in A else (i,)):
            b=v if h==i else -v
            if j in (7,e):
                A[h][j]+=b*w[j]
                A[h][-1]+=b*w[j]*t[i]
            elif j in w:
                A[h][-1]-=b*w[j]*(t[j]-t[i])
            elif j in AUS:
                A[h][e+j]+=b
                A[h][j]-=b*t[i]
            else:
                A[h][j]+=b*(t[j]-t[i])
    # Normierte Differenz statt fast gleicher Zeilen an 20 und 17.
    A[20]=dict.fromkeys(spalten+[-1],D(0))
    A[20][18]=t[18]-t[17]
    A[20][-1]=dez(d)
    for (i,j),v in c.items():
        if i!=20:continue
        if j in w:A[20][-1]+=dez(d/K)*v*w[j]
        else:A[20][j]-=dez(d/K)*v
    sol=dict(zip(spalten,gauss([list(A[i].values()) for i in zeilen]),strict=True))
    w.update({i:sol[i] for i in frei})
    t[7],t[e]=sol[7],sol[e]
    r=sum(v*(sol[e+j]-w[j]*t[7]) for (i,j),v in c.items() if i==7)
    r-=w[7]*sum(v*(t[7]-t[i]) for (i,j),v in c.items() if j==7)
    r-=S*(t[7]-7)
    return r,t,w,sol

def berechne(start,s,Dquelle,a,W):
    """Nur die drei Anfangsreaktionen, Zweig, D, a und W. Rückgabe mit mittlerem Ende."""
    if len(start)!=3 or not all(type(x) in (int,Q) for x in (*start,Dquelle,a,W)):
        raise ValueError('Rationale Anfangsdaten erforderlich')
    d=Q(Dquelle)/10**6
    a,W=Q(a),Q(W)
    with localcontext() as ctx:
        ctx.prec=110
        def pruefe(z):
            return versuch(start,s,d,a,W,z)
        links=dez(Q(19,6)-Q(32,S))
        rechts=dez(Q(19,6)+Q(34,S))
        z0,z=links,rechts
        r0=pruefe(z0)[0]
        r,t,w,y=pruefe(z)
        if not r0 < 0 < r:
            raise ArithmeticError('Kein Vorzeichenwechsel im Startintervall')
        for schritt in range(1,17):
            z0,z=z,z-r*(z-z0)/(r-r0)
            if not links<z<rechts:
                raise ArithmeticError('Sekante verlässt das Startintervall')
            r0=r
            r,t,w,y=pruefe(z)
            if abs(r)<D('1e-85'):
                e,_,_,_=regel(s)
                for j in AUS:t[j]=y[e+j]/w[j]
                return {j:Q(v) for j,v in t.items()}, {j:Q(v) for j,v in w.items()}, schritt
        raise ArithmeticError('Keine ausreichende Konvergenz')

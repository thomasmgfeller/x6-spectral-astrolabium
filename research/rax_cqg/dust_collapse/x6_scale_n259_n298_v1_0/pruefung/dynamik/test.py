# SPDX-License-Identifier: Apache-2.0
"""N279–288. Intervallrechnung mit grad/kern.py und rationale Stabilitätskontrollen."""
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
from itertools import combinations
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'grad'))
from kern import A,L,D,C,Order,I,iv,band,side,mass,q,r,v,ell,eps

if not __debug__:
    raise SystemExit("Ohne -O starten")

# N279. Zweite Differenz der vollständigen veränderlichen Spalten.
d0=Q(1,10)
def pot(u):
    z=[(0,)*6,u[:6],u[6:],(0,)*6]
    return -sum((A+sum((d0+t-s)**2 for j,s in enumerate(x) if j!=i))**2
                for x,y in zip(z,z[1:]) for i,t in enumerate(y))/4

for u,lam in [([1]*6,5),([1,-1,0,0,0,0],-1)]:
    for sign in [1,-1]:
        U=u+[sign*i for i in u]
        values=[pot([a*i for i in U]) for a in (-2,-1,0,1,2)]
        rho=sum(x*y for x,y in zip(values,(-1,16,-30,16,-1)))/(12*sum(i*i for i in U))
        M=A+5*d0**2
        assert rho==-10*M-2*(25+lam**2)*d0**2+sign*lam*(M+10*d0**2)
        print('N279 Eigenwert B',lam,'Vorzeichen',sign,'H',iv(rho).dec(2))

def F(z): return 5*z*(A+5*z*z)
for eta in (Q(1,500),Q(1,1000)):
    u=eps
    for step in range(5):
        assert d0-2*abs(u)>0 and A+5*(d0+2*abs(u))**2<L
        ru=F(d0-2*u)-F(d0+u)
        print("N280 Schrittweite",eta,"Schritt",step,"x",iv(u).dec(12),"R",iv(ru).dec(10))
        if step!=4: u+=eta*ru
    assert (abs(u)>eps if eta==Q(1,500) else 0<abs(u)<Q(1,10**8))
hmax=20*(A+15*Q('0.12')**2)
assert hmax==Q('1374.32') and 0<hmax/1000<2
print("N281 spektrale Obergrenze",iv(hmax).dec(2),"für Radius 0.01")

# N282–283. Jede Rechnung hält dieselben vier Gewichte je Stamm fest.
def network(n,edges,shift=0):
    g=Order()
    for i in range(n): g.stem(6,shift=shift if i==0 else 0)
    for pair in edges: g.finish(pair,'4.8')
    g.check(zeroes=(shift==0))
    return g

def curvature(g,u):
    H=iv(0)
    for j,P in enumerate(g.past):
        a=iv(0); b=0
        for i in P:
            s=u.get(j,0)-u.get(i,0)
            if not s: continue
            n=sum(i in g.past[k] for k in P)
            if n>=4: continue
            a+=C[n]*(g.t[j]-g.t[i])*s
            b+=C[n]*s*s
        if a.mag() or b:
            assert g.names[j] not in ('C0','C1','C2','C3')
            H-=g.w[j]*L*b+2*a**2
    return H

edges3=[(0,1),(1,2)]
g=network(3,edges3)
for off in [0,18]:
    i,j,k=g.targets[off:off+3]
    plus=curvature(g,{i:6,k:-1})
    minus=curvature(g,{j:1})
    assert plus.a>17000*D and minus.b<-2200*D
    print("N282 Stamm",off//18,"H(6e−g)",plus.dec(8),"H(f)",minus.dec(8))
shifted=network(3,edges3,eps)
A4=g.anchors[0][0]
dr=shifted.R[A4]-g.R[A4]
assert (dr-(12*eps+32*eps**2)).zero() and dr.a>Q('0.012')*D
assert any(not shifted.R[i].zero() for i in g.targets)
print('N283 Änderung A4',dr.dec(9),'geänderte Altreaktionen',
      sum(not (shifted.R[i]-g.R[i]).zero() for i in g.held))

# N284–285. Eine Brücke besitzt sechs q/r-Paare, zwei p und zwölf k,ℓ.
d=Q('4.8')
def P(t,a,z):
    return 2*(t-side(6))+6*((t-z)-9*(t-a)+32*(t-ell)-16*(t-v))
def corner(e):
    t=iv(d+e)
    return mass(t,6,2,q+e,r-e), P(t,q+e,r-e)
def bound(e):
    m,p=corner(e)
    return m*p

wide=Q('0.041')
assert iv(d-wide).a>side(6).b and iv(q-wide).a>ell.b and q+wide<r-wide
assert P(iv(d-wide),q-wide,r+wide).a>0
low=corner(-wide)[0]
high=corner(wide)[0]
m_range=I(low.a,high.b)
assert m_range.inside(0,L)
local=Order()
local.stem(6,jitter=wide)
local.check()
effects={'p':1,'r':1,'q':-9,'l':16,'k':-8}
worst=0
for j,name in enumerate(local.names):
    amount=local.R[j]
    if name in effects:
        inc=effects[name]*(band(d,wide)-local.t[j])*m_range
        amount+=I(min(0,2*inc.a),max(0,2*inc.b))
    worst=max(worst,amount.mag())
assert worst<23000*D
print("N284 Nichtbrücken bei ±0.041 unter",(worst+D-1)//D,
      "Brückenspitze bei ±0.001",bound(eps).dec(9))
assert bound(eps).b<21611*D

a,b=40000000000,41000000000
den=10**12
while b-a>1:
    mid=(a+b)//2
    u=bound(Q(mid,den))
    if u.b<25000*D: a=mid
    else:
        assert u.a>25000*D
        b=mid
assert bound(Q(a,den)).b<25000*D<bound(Q(b,den)).a
print("N285 Grenze zwischen",iv(Q(a,den)).dec(12),iv(Q(b,den)).dec(12),
      "Beträge",bound(Q(a,den)).dec(10),bound(Q(b,den)).dec(10))

# N286–287. Fehlende Brücken vor dem Aufbau. Komponenten aus der ganzen Ordnung.
def components(g):
    parent=list(range(len(g.t)))
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    for j,anc in enumerate(g.past):
        for i in anc: parent[find(i)]=find(j)
    return len({find(j) for j in range(len(g.t))})

for kind in ['Pfad','Ring']:
    E=[(i,(i+1)%6) for i in range(5 if kind=='Pfad' else 6)]
    ref=network(6,E)
    for loss in (0,1,2):
        counts=Counter()
        for missing in combinations(E,loss):
            g=network(6,[e for e in E if e not in missing])
            assert len(g.targets)==108 and len(g.held)==354
            assert len(g.t)==594+len(E)-loss
            assert g.peak()[1].inside('22324','22325')
            cc=components(g)
            counts[cc]+=1
            assert cc==(1+loss if kind=='Pfad' else max(1,loss))
            for i in range(6):
                k=g.names.index('l',99*i)
                n=sum(i in e for e in missing)
                inc=16*(iv(d)-ell)*mass(iv(d),6,2)
                assert (ref.R[k]-g.R[k]-n*inc).zero()
        print("N286–287",kind,"Ausfälle",loss,"Komponenten und Fälle",sorted(counts.items()))
print("N287 Rückgang je betroffenem ℓ und fehlender Brücke",inc.dec(9))

# N288. Innere Zeugen im N250-Aufbau. s² als festgehaltene Eingangslage.
for omit in [(),(0,1)]:
    g=Order()
    levels=[]
    for t in [2,3,4,5]:
        levels.append({i:g.add('s'+str(t),Q(t,10),
                [] if t==2 else [j for k,j in levels[-1].items() if k!=i])
                for i in range(6) if not (t==4 and i in omit)})
    g.check()
    m=[g.w[k]*L for k in levels[-1].values()]
    expected=[Q('67.26')]*2+[Q('69.49')]*4 if omit else [Q('68.55')]*6
    assert all((u-v0).zero() for u,v0 in zip(m,expected))
    delta=g.R[levels[1][0]]
    assert (delta+(Q('451.591') if omit else 0)).zero()
    print("N288 ausgelassen",omit,"M5",[s.dec(2) for s in m],"R(s³₀)",delta.dec(3))
print("PASS N279–288 einschliesslich erwarteter Gegenbeispiele")

# SPDX-License-Identifier: Apache-2.0
"""I1.35 – exakte Gegenproben für zwei Erweiterungen der Zielspalten."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import json
import sys
if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')
ref = Path(__file__).resolve().parents[1] / 'ref'
sys.path.insert(0, str(ref / 'ref/ref/ref/bestand22'))
import bestand as b
V, P = b.var, b.P
U = Q(1, 8)
half = Q(1, 2)
def sq(z):
    return z*z
def h(z):
    return z*z*(3-2*z)
def coupled(x, y, a, d):
    p = half*(1+x-y)
    return half*U*(19*sq(x+y-1)-d-(a-d)*h(p))
def density(t, j):
    return 19+16*sq(t[j]-t[0])-9*sq(t[j]-t[1])+sq(t[j]-t[2])

def symbolic():
    # Unabhängige Dichtevariablen. Erst differenzieren, dann Randwerte einsetzen.
    x,y,a,d = map(V,(103,115,300,301))
    zero, one = P(), P(1)
    assert h(one-x)==one-h(x) and h(x).d(103)==6*x*(1-x)
    # Ein quadratisches Polynom mit diesen vier Randdaten ist unmöglich.
    c0,c1,c2,c3=map(V,range(400,404))
    poly=c0+c1*x+c2*x*x+c3*x*x*x
    assert poly.setze({103:0})==c0 and poly.d(103).setze({103:0})==c1
    end=poly.setze({103:1,400:0,401:0})
    slope=poly.d(103).setze({103:1,400:0,401:0})
    assert slope-2*end==c3 and 3*end-slope==c2
    assert poly.setze({400:0,401:0,402:3,403:-2})==h(x)
    base=-half*U*(a*x+d*y)
    sep=-half*U*(a*h(x)+d*h(y))
    pair=coupled(x,y,a,d)
    p=half*(1+x-y)
    assert pair==coupled(y,x,d,a)
    assert pair+half*U*a==half*U*(19*sq(x+y-1)+(a-d)*sq(1-p)*(1+2*p))
    assert pair.setze({115:1-x})==sep.setze({115:1-x})
    for i,j in product(range(2),repeat=2):
        z={103:i,115:j}
        assert (sep-base).setze(z)==zero
        assert all(sep.d(k).setze(z)==zero for k in (103,115))
        if i+j==1:
            assert (pair-base).setze(z)==zero
            assert all(pair.d(k).setze(z)==zero for k in (103,115))
            for r in (103,115):
                for k in (103,115):
                    expected=19*U+(1 if r==k else -1)*(2*i-1)*Q(3,4)*U*(a-d)
                    assert pair.d(r).d(k).setze(z)==expected
    z={103:1,115:0}
    assert sep.d(115).d(115).setze(z)==-3*U*d
    assert sep.setze({103:1,115:1})-sep.setze(z)==-half*U*d
    assert pair.d(103).d(301).setze({103:half,115:half})==P(Q(3,8)*U)
    # d/dU bei festen physischen Gewichten. x=w3/U und y=w15/U.
    assert (pair-x*pair.d(103)-y*pair.d(115)).setze(z)==-half*U*a
    print('PASS | Grad 3 minimal auf der Austauschgeraden | 4 stationäre Ecken separat')
    print('PASS | Paarterm, Tausch, zwei Hesse-Matrizen, Mischableitung und dynamische Skala')
    for s in (-1,1):
        b.zweig(s)
        _,c,f,t,w,*_=b.system(s,[0,0,0],b.sym(-1),b.sym(-2),2049,b.sym(-3))
        cols={j:{i:v for (i,k),v in c.items() if k==j} for j in t}
        assert {j for j in t if cols[j]=={0:16,1:-9,2:1}}=={3,15}
        assert w[3]==b.Poly(U) and not w[15] and set(f).isdisjoint({3,15})
        T={j:V(j) for j in t}
        A,D=(density(T,j) for j in (3,15))
        for j,g in ((3,A),(15,D)):
            assert g==19+sum(k*sq(T[j]-T[i]) for i,k in cols[j].items())
        # Identität als Polynom in allen Uhren, daher auch für alle reinen Uhrableitungen.
        for new in (sep,pair):
            assert not (new-base).setze({300:A,301:D,**z})
            assert all(not new.d(k).setze({300:A,301:D,**z}) for k in z)
        assert base.setze({300:A,301:D,**z}).d(2).d(15)==zero
        assert c[2,16]==-9
    print('PASS | N25/N26 am Rand unveränderte Wirkung und Uhrantworten | 2 → 15 bleibt stumm im Uhrblock')

def inputs():
    data=ref/'a31/quellen'
    old=json.loads((data/'N22.json').read_bytes())
    mid=json.loads((data/'N23.json').read_bytes())
    for name in ('heavy','light'):
        yield 'N22 '+name,old[name]['clock_box']
        for typ in ('Nennpunkt','Parameterrechteck'):
            yield 'N23 '+name+' '+typ,mid['Randpraeparationen'][name]['Zwei_Links_'+typ]['rohe_Uhren']
    for n,lo,hi in [(25,'-2.835','-2.818'),(26,'-2.917','-2.900')]:
        yield 'N'+str(n),{0:(0,0),1:(1,1),2:(b.B,b.B),15:(b.B+1,b.B+1),
                           3:tuple(Q(19,6)+Q(v,b.S) for v in map(Q,(lo,hi)))}

def check():
    for name,raw in inputs():
        t={k:tuple(map(Q,raw[k])) for k in (0,1,2,3,15)}
        def bounds(j):
            lo=hi=Q(19)
            for k,c in enumerate((16,-9,1)):
                l,r=t[j][0]-t[k][1], t[j][1]-t[k][0]
                assert 0<l<=r
                lo+=min(c*l*l,c*r*r)
                hi+=max(c*l*l,c*r*r)
            return lo,hi
        a,A=bounds(3)
        d,D=bounds(15)
        assert 19<d<=D<a<=A and (a-D)/2>Q('4.99')
        assert 3*U*(a-D)/2>Q('1.87') and 38*U==Q(19,4)
        for g,f in product((a,A),(d,D)):
            target=coupled(1,0,g,f)
            assert target==-U*g/2
            for i,j in product(range(17), repeat=2):
                u,v=Q(i,16),Q(j,16)
                value=coupled(u,v,g,f)
                assert (value==target if (i,j)==(16,0) else value>target)
                assert value==coupled(v,u,f,g)
        print(name,'| Abstand > 4.99 | 1156 Gitterwerte und Tausch')
    print('PASS I1.35 | 9248 Gitterwerte | statische Gegenmodelle, P3 HOLD')
if __name__=='__main__':
    symbolic()
    check()

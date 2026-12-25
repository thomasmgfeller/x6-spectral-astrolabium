# SPDX-License-Identifier: Apache-2.0
"""I1.32 · Ungleichungen, Rückwirkung und Informationsbedarf."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import json, runpy

if not __debug__:
    raise SystemExit('Ohne Optimierung starten')
REF = Path(__file__).resolve().parents[1] / 'ref'
archive = runpy.run_path(str(REF/'a31/test.py'))
b = archive['b']
P, var = b.P, b.var
U = Q(1, 8)
C = {0: 16, 1: -9, 2: 1}


def constant(a):
    return (Q(a), Q(a))


def rows(edges, n, c=None):
    # Die strikte Relation enthält auch Paare mit verschwindender Kopplung.
    past = [{i for i, k in edges if k == j} for j in range(n)]
    assert all(past[i] < past[j] for i,j in edges)
    assert past[3] == past[15] == set(C)
    assert past[4] == {0,1,2,3}
    coeff = {}
    for j in (3, 15, 4):
        coeff[j] = {i: (1,-9,16,-8,0)[min(4,len({m for m in past[j] if i in past[m]}))]
                    for i in past[j]}
        if c is not None:
            assert all(cc == c[i,j] for i,cc in coeff[j].items())
    assert coeff[3] == coeff[15] == C
    assert coeff[4] == {0:-8,1:16,2:-9,3:1}
    common = {j for j in range(n) if {3,15} <= past[j]}
    first = {j for j in common if not past[j] & common}
    assert first == {22:{7},23:{7},27:{7,23},28:{7,23,24}}[n]
    assert 3 not in past[15] and 15 not in past[3]
    print(f'{n} Orte | minimale gemeinsame Nachfolger', sorted(first))
    return coeff


def density(times, target, cc):
    lo = hi = Q(19)
    for i,k in cc.items():
        a, z = target[0]-times[i][1], target[1]-times[i][0]
        assert 0 < a <= z
        lo += min(k*a*a, k*z*z)
        hi += max(k*a*a, k*z*z)
    return lo, hi


def box(name, t, w, coeff, extension=None):
    assert t[0][1] < t[1][0] and t[1][1] < t[2][0] and t[15][1]<t[3][0]
    assert w[2] == w[3] == constant(U) and w[15]==constant(0)
    price = tuple(a/2 for a in density(t,t[3],coeff[3]))
    second = tuple(a/2 for a in density(t,t[15],coeff[15]))
    margin = price[0]-second[1],price[1]-second[0]
    assert Q('69.27') < price[0] <= price[1] < Q('69.28')
    assert 2*second[0]>19 and margin[0]>Q('4.99')
    # Alle 15 Gitterpunkte des Simplex mit Nenner 4 relativ zu U,
    # einschliesslich der eindeutig optimalen Ecke.
    count = 0
    for i in range(5):
        for j in range(5-i):
            x, y = i*U/4, j*U/4
            excess = (U-x)*price[0] - y*second[1]
            assert excess == (U-x-y)*price[0] + y*margin[0]
            assert (excess==0)==(x==U and y==0) and excess>=0
            count+=1
    assert count==15
    if 4 in t:
        f4 = density(t,t[4],coeff[4])
        assert w[4][0]>0 and -Q('1e-6')<f4[0]<=0<=f4[1]<Q('1e-6')
        # Der Transfer eines positiven Betrags von 4 zu 3 senkt I strikt.
        assert price[0]-f4[1]/2>69
    if extension is not None:
        when = tuple((7*s+9*z)/16 for s,z in zip(t[3],t[7],strict=True))
        d = density(t,when,extension)
        assert 11<d[0]<=d[1]<13
        for r in range(1,6):
            # Gleiche Eingangsspalte, Empfänger untereinander unvergleichbar.
            eta = U/r
            assert -r*eta*d[0]/2 < 0
            assert r*eta*(price[0]-d[1]/2) > 62*U
    print(name, '| lambda', archive['show'](price), '| mu15', archive['show'](margin))
    return price


def variation():
    # Identitäten im Polynomring vor dem Einsetzen von Lösungen.
    t = {i:var(i) for i in (0,1,2,3,15)}
    u, x, y, lam, mu = map(var,(102,103,115,201,202))
    def score(v):
        return Q(1,2)*(19+sum(k*b.quadrat(v-t[i]) for i,k in C.items()))
    g,h = score(t[3]),score(t[15])
    assert g-h == (t[3]-t[15])*(4*(t[3]+t[15])-16*t[0]+9*t[1]-t[2])
    assert g.d(3)==16*(t[3]-t[0])-9*(t[3]-t[1])+(t[3]-t[2])
    obj = -x*g-y*h
    optimum = -u*g
    assert obj-optimum == (u-x-y)*g+y*(g-h)
    lag = obj+lam*(x+y-u)-mu*y
    point = {103:u,115:0,201:g,202:g-h}
    assert lag.setze(point)==optimum
    assert all(not lag.d(i).setze(point) for i in (103,115,201,202))
    assert all(lag.d(i).setze(point)==obj.d(i).setze(point)==optimum.d(i) for i in t)
    assert lag.d(102).setze(point)-obj.d(102)==-g
    # Widerspruch ohne Zugriff auf die andere Uhr im allgemeinen Kettenproblem.
    a={0:0,1:1,2:2,3:4}
    assert (g-h).setze({**a,15:3})==P(35)
    assert (g-h).setze({**a,15:4})==P()
    assert (g-h).setze({**a,15:5})==P(-43)
    print('PASS | KKT, fünf Uhrantworten, Zusatzantwort am Budget, drei Ordnungsproben')


def load(file, digest):
    data=(REF/'a31'/'quellen'/file).read_bytes()
    assert sha256(data).hexdigest()==digest
    return json.loads(data)


def main():
    variation()
    old = load('N22.json','c75c0c97c1b536d0140d77b4f01d8bfa0a2aab487a1b05a2b58f2ebf23159c2f')
    new = load('N23.json','9a93196f40b528369cdbdb6498c3058d2570a7330949d0f137a48e97b39820ea')
    r=set(map(tuple,old['relation']))
    r2=r|{(i,22) for i in new['Vergangenheit_22']}|{(22,i) for i in new['Zukunft_22']}
    c22,c23=rows(r,22),rows(r2,23)
    past = {21}|{i for i,j in r2 if j==21}
    assert len(past)==10
    ext={i:archive['layer'](r2,i,past) for i in past}
    def boxes(v):
        return {i:z for i,z in enumerate(archive['boxes'](v))}
    for k in ('heavy','light'):
        z=old[k]
        box('N22 '+k,boxes(z['clock_box']),boxes(z['weight_box']),c22)
        for typ in ('Nennpunkt','Parameterrechteck'):
            z=new['Randpraeparationen'][k]['Zwei_Links_'+typ]
            box('N23 '+k+' '+typ,boxes(z['rohe_Uhren']),boxes(z['Gewichte']),c23,ext)

    prices={}
    for s, band in ((-1,('-2.835','-2.818')),(1,('-2.917','-2.900'))):
        b.zweig(s)
        z=b.sym(-3)
        e,c,f,t,w,*_=b.system(s,[0,0,0],b.sym(-1),b.sym(-2),2049,z)
        assert t[3]==b.Poly(Q(19,6))+z/b.S and 4 in f
        times={i:constant(a) for i,a in {0:0,1:1,2:b.B,15:b.B+1}.items()}
        weights={i:constant(a) for i,a in {2:U,3:U,15:0}.items()}
        assert all(t[i]==b.Poly(a[0]) for i,a in times.items())
        assert all(w[i]==b.Poly(a[0]) for i,a in weights.items())
        times[3]=tuple(Q(19,6)+Q(v)/b.S for v in band)
        prices[s]=box(f'N{e+1}',times,weights,rows(set(c),len(t),c))
    assert prices[-1][0]>Q('69.27771610') and prices[1][1]<Q('69.27771543')
    assert (prices[-1][0]-prices[1][1])/2>Q('3.35e-7')
    print('PASS | 8 Bereiche, 120 Gitterpunkte, 20 Empfängerkontrollen | Fehler vor Wahl > 3.35e-7')
    print('PASS I1.32 | bedingtes Randminimum | P3 HOLD')


if __name__=='__main__':
    main()

# SPDX-License-Identifier: Apache-2.0
"""I1.6. Nachweis der Invertierbarkeit zweier einzelner Gewichte.

Der Empfänger kennt Modus, D und a. Die Referenzfelder und die realisierten
Polynome vierten Grades werden hier unabhängig voneinander geprüft.
"""
from pathlib import Path
from fractions import Fraction as Q
import json
import sys

if not __debug__:
    raise RuntimeError('Bitte ohne Optimierung starten.')
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'ref'))
from boxen import aufbau15
from ordnung import A, DW, GRENZEN, K
from nachweis import diff, tangente
from intervalle import I

assert A == Q('1.5e-9') and DW == Q('.01')
SCHWELLE = {
    'L': (('.04275','-.00415'), ('.006550','-.000102')),
    'B': (('.04733','.01165'), ('.006666','.000297')),
    'U': (('.04494','0'), ('.006603','0')),
}
LUECKE = (Q('.00795'), Q('.0001346'))
ABSTAND = (Q('.00397'), Q('.0000668'))
# Gemeinsame Zielwerte innerhalb der D-Bilder. In U sind sie zweigspezifisch.
ZEUGE = {
    'L': ('.0428','.00655'),
    'B': ('.045','.0066'),
    'U-1': ('.048930','.00667095'),
    'U1': ('.040953','.00653589'),
}
# Jeweils (Minimum, Maximum) der Ableitungen nach W und a.
W_GRENZEN = ((Q('2.90e-6'), Q('3.06e-6')), (Q('7.18e-8'), Q('7.60e-8')))
A_GRENZEN = ((Q('12.96'), Q('13.21')), (Q('.2196'), Q('.2237')))
D_MAX = (Q('.000902'), Q('.0000222'))


def vorgaenger(E):
    links = E - {(i,k) for i,j in E for h,k in E if h == j}
    for j, soll in [(18,{16,17,20}), (19,{16}), (21,{19,22}), (22,{1,17,20})]:
        assert {i for i,k in links if j == k} == soll
    assert (16,21) in E and (16,21) not in links
    assert (0,17) in links and (0,20) in links
    assert all((3,k) not in E for k in (16,18,19,21))


def gradvier(zeilen, einheiten):
    # Darstellung c + b*u + Rest, |Rest| <= e. Alle Koeffizienten exakt.
    p = {}
    for i,j,k,c in zeilen:
        assert all(type(d) is int and d >= 0 for d in (i,j,k))
        assert i+j+k <= 4 and (i,j,k) not in p and type(c) is str
        p[i,j,k] = Q(c)
    assert max(map(sum,p)) == 4
    ableitungen = []
    for m, skala in enumerate(einheiten):
        monom = tuple(int(m == i) for i in range(3))
        mitte = p[monom]
        radius = sum(h[m]*abs(v) for h,v in p.items() if h != monom)
        ableitungen.append(I(mitte-radius,mitte+radius)/skala)
    c, b = p.pop((0,0,0)), p.pop((1,0,0))
    return (c, b, sum(map(abs,p.values()))), ableitungen


def familie(modus,s,felder):
    T,r,_,_,_,frei,E,_,w,_,status = aufbau15(modus,s,(11,13) if s == 1 else ())
    assert status == 'OK'
    vorgaenger(E)
    l,h = GRENZEN[modus]
    einheiten = ((h-l)/2, A, DW)
    jac = [[diff(p,i) for i in range(len(T))] for p in T]
    spalten = [tangente(T,r,-m,skala,jac) for m,skala in enumerate(einheiten,1)]
    hulls = []
    for i,j in enumerate((16,19)):
        k = frei.index(len(w)+j)
        assert set(w[j]) == {(),(-1,),(k,)} and w[j][(k,)] == 1
        exakt = (w[j][()],w[j][(-1,)],r[k])
        ableitungen = [I(*col[k]) + w[j].get((-m,),Q())/scale
                       for m,(col,scale) in enumerate(zip(spalten,einheiten,strict=True),1)]
        polynom, ableitungen4 = gradvier(felder['w'+str(j)],einheiten)
        for coeff,(d,a,wort) in ((exakt,ableitungen),(polynom,ableitungen4)):
            c,b,e = coeff
            assert W_GRENZEN[i][0] < wort.l <= wort.h < W_GRENZEN[i][1]
            assert A_GRENZEN[i][0] < a.l <= a.h < A_GRENZEN[i][1]
            assert -D_MAX[i] < d.l <= d.h < D_MAX[i]
            assert d.l > 0 if modus == 'B' else d.h < 0
            # Schwelle mit bekanntem u und unbekanntem v,z.
            m,p = map(Q,SCHWELLE[modus][i])
            assert -s*(c-m)-abs(b-p)-e > ABSTAND[i]
            # Das Bild des D-Intervalls enthält den Zeugen für jedes a,W.
            ziel = Q(ZEUGE[modus if modus != 'U' else modus+str(s)][i])
            assert c-abs(b)+e < ziel < c+abs(b)-e
        hulls.append((exakt,polynom))
    return hulls


def kanal():
    for i,(l,h) in enumerate(W_GRENZEN):
        lo,hi = A_GRENZEN[i]
        # Bei verborgenem a führen zwei verschiedene W zum selben Gewicht.
        g0,g1 = ((Q('.01270'),Q('.01367')),(Q('.00866'),Q('.00935')))[i]
        assert g0 < 2*A*lo/h < 2*A*hi/l < g1 < 2*DW
        assert 2*DW*l > (Q('5.79e-8'), Q('1.435e-9'))[i]
        # Inverser Fehler bei der bisherigen Gewichtstoleranz sowie beim
        # Wechsel zwischen exaktem und polynomialem Kennfeld (zertifikat.py).
        assert (Q('2.2e-9'), Q('5.3e-11'))[i]/l < (Q('.000759'),Q('.000739'))[i]
        assert (Q('2.1e-23'),Q('4.6e-25'))[i]/l < (Q('7.25e-18'),Q('6.41e-18'))[i]
        assert 1/l < (344828,13927577)[i]
        # Fehlerfortpflanzung zweier Quellimpulse, falls sie zur Bestimmung
        # von D und a verwendet werden. Die Messungen müssen im Modell bleiben.
        assert (D_MAX[i]*2*10**17+hi*2)*Q('1e-23')/l < Q('.00063')
    assert Q('1e-11')/10**6 == Q(1,10**17)
    assert K == 2**22
    for l,h in GRENZEN.values():
        assert Q('4.53e-21') < l/(10**17*K) < h/(10**17*K) < Q('4.89e-21')
    assert Q('4.89e-21') < Q(1,2**51)
    assert Q('2.38e-30')*K < Q('1e-23')


def pruefe():
    rows = json.loads((ROOT/'Felder.json').read_bytes())
    daten = {(row['modus'],row['s']):row['felder'] for row in rows}
    assert len(rows) == len(daten) == 6
    for modus in 'LBU':
        minus,plus = (familie(modus,s,daten[modus,s]) for s in (-1,1))
        for i in range(2):
            # Gleiche D, voneinander unabhängige a und W. Auch gemischter
            # Vergleich (ein exaktes und ein polynomiales Gewicht).
            for c,b,e in minus[i]:
                for C,B,F in plus[i]:
                    assert c-C-abs(b-B)-e-F > LUECKE[i]
        print('PASS',modus,'N25 und N26. Zweiglücken x > 0.00795, y > 0.0001346. Beide Auslesen.')
    kanal()
    print('PASS dx/dW in (2.90,3.06) * 1e-6 und dy/dW in (7.18,7.60) * 1e-8.')
    print('PASS Ohne D: L und B Zweigkollision, U Zweig eindeutig. Ohne a: W mehrdeutig je Einzelgewicht.')


if __name__ == '__main__':
    pruefe()

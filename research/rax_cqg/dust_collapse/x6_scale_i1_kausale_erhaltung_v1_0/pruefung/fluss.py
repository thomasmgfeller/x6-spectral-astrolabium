# SPDX-License-Identifier: Apache-2.0
"""I1.10. Fluss an der Kette bis 19 und verbleibender Informationsbedarf."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Ohne -O starten.")
sys.path.insert(0, str(Path(__file__).resolve().parent / 'ref'))
from einzel import (N, INFO, RHO, HALB, Z, OFFEN, Poly, sym, sub, lo, hi,
                    referenz, daten, ideal, direkt, fixpunkt, gleiche_zeiten)
from starre import feld, spalten, alt
from wachstum import BASIS, T16, T19, BETA, ELL, ALPHA, vorbereiten, FENSTER
from entscheidung import FEST

# Gleichmässige Referenzfehler aus I1.6/zertifikat.py und I1.9/vorlauf.py.
EX, EY = Q('2.1e-23'), Q('4.6e-25')
EPS, R = Q('1e-11'), Q('7e-21')
K = BETA + ELL
I0 = (0, 1, 2, 15)
T2, T15 = BASIS[2], BASIS[15]
C16 = (-8, 16, -9, 1-EPS)
C19 = (0, -8, 16, -9)


def kette():
    for n in (25, 26):
        _, P, _, _ = daten(n)
        assert P[16] == set(I0) and P[19] == set(I0) | {16}
        e = spalten(n,alt(n))
        for ij,c in FEST.items():
            e[ij] += c
        assert tuple(e[i,16] for i in I0) == C16
        assert tuple(e[i,19] for i in I0) == C19 and e[16,19] == 1
        rows = (19,16,15,2,1,0)
        cols = (9,8,23,11,18,4)
        assert tuple(e[i,j] for i,j in zip(rows,cols,strict=True)) == (16,-8,-8,-8,-8,-8)
        assert all(e.get((i,j),0)==0 for k,i in enumerate(rows) for j in cols[:k])
        assert not set(cols) & set(rows) and not set(cols) & set(Z)
    u = {i:-c*(T16-BASIS[i]) for i,c in zip(I0,C16,strict=True)}
    v = {i:-c*(T19-BASIS[i]) for i,c in zip(I0,C19,strict=True)}
    assert sum(u.values()) == ALPHA and sum(v.values()) == K
    assert K == T19-8+16*T2-9*T15
    assert Q('1.9993899') < K < Q('1.9993900')
    # Lineare und quadratische Zeilenreste der gespeicherten Uhren.
    f = 19-sum(u[i]*(T16-BASIS[i]) for i in I0)
    g = 19-sum(v[i]*(T19-BASIS[i]) for i in I0)+ELL**2
    assert abs(f) < Q('5e-61') and abs(g) < Q('8e-61')
    assert sum(C16) == -EPS and sum(C19) == -1
    assert ALPHA-EPS*(T16-T15) > Q('.999')
    assert Q('1.0003') < BETA and 0 < ELL < Q('.9991')
    for r in (Q(), R):
        # F16 fällt ab 15 mit Betrag der Ableitung >1,998.
        dx = (r+abs(f))/Q('1.998')
        assert 2*ELL+dx < 2 and BETA-dx > 1
        dy = (r+abs(g)+2*dx)/2
        assert dy < (Q('1e-60') if not r else Q('7.1e-21'))
    assert K*EY+Q('1e-60') < Q('9.2e-25')
    # Alle nichtnegativen Ablesungen mit genau zwei belegten Vorgängerzeilen.
    assert all(abs(u[i]) > Q('.99') for i in I0)
    positive = []
    for i,j in combinations(I0,2):
        if u[i]*u[j] > 0:
            continue
        a,b = abs(u[j]),abs(u[i])
        assert a*u[i]+b*u[j] == 0
        z = a*v[i]+b*v[j]
        # Änderung des Faktors bei zulässigen Zeitfehlern.
        assert max(a,b,abs(v[i]),abs(v[j])) < 50
        assert abs(z) > 1 and 4*51*16*Q('7.1e-21') < 1
        if z>0:
            positive.append((i,j))
        if (i,j)==(2,15):
            assert 275 < z < 277
    assert positive == [(0,1),(0,15),(2,15)]
    print('Kette | positive Zweierwahlen',positive,'| 1,9993899 < B+ℓ < 1,9993900')


def genauigkeit():
    eta = Q('1.99938e-17')
    for m in 'LBU':
        for s in (-1,1):
            y = feld(m,s)['w19']
            assert K*sum(map(abs,y.values())) < Q('.015')
            # Die Nachrichten laufen schon bei W=2049 und a=0 über viele Zellen.
            l,h = FENSTER[m]
            diff = abs(vorbereiten((m,l,Q(),s,2049))[1]-vorbereiten((m,h,Q(),s,2049))[1])
            assert diff > Q('1e-7')
    assert (Q('.015')+eta)/Q('1.99938') < Q('.008')
    assert (eta+Q('7.1e-21')*Q('.008')+Q('9.2e-25'))/K < Q('1e-17')
    for b,n in ((10,17),(2,55)):
        assert Q(1,2*b**n)/K + EY < Q('1e-17')
        assert Q(1,2*b**(n-1))/K - EY > Q('1e-17')
    print('Flussprüfung | Abweichung ≤ 1,99938e-17 genügt für w19.')
    print('Direkte Rundung | 17 dezimale oder 55 binäre Nachkommastellen.')


def code(m,s,frei):
    p = feld(m,s)
    x,y = p['w16'],p['w19']
    g = y[1]/x[1]
    # z = sigma v. Die beiden linearen Restbeiträge zeigen in dieselbe Richtung.
    sigma = (-1 if y[1024]-g*x[1024]>0 else 1) if frei else 0
    a = -(x[32]+sigma*x[1024])/x[1]
    def rechteck(B):
        b = B/x[1]
        U = abs(a)+abs(b)
        assert U < Q('.018')
        def rest(p):
            return sum(abs(c)*U**(k%32) for k,c in p.items()
                       if (frei or k<1024) and k%32+k//32%32+k//1024>=2)
        # Auf dem Quadrat u = av + bq, q und v zwischen -1 und 1.
        assert rest(x)+EX < Q('3.1e-15')
        assert b*x[1] == B and a*x[1]+x[32]+sigma*x[1024] == 0
        return B-rest(x)-EX, -(a*y[1]+y[32]+sigma*y[1024])-abs(b*y[1])-rest(y)-EY
    _,L = rechteck(Q('1e-11'))
    assert L > Q('1.506e-10')
    if not frei:
        X,Y = rechteck(Q('2.6e-10'))
        assert X > Q('2.59e-10') and Y > Q('1.44e-10')
        assert ALPHA > Q('.999') and Q('1.2e-10')*2/Q('.999') < X
    # Jeder Wert im vertikalen Intervall liegt bei demselben x vor.
    # Obere Schranke für den codierten Rest zum linearen Prädiktor.
    H = sum(abs(y.get(k,0)-g*x.get(k,0)) for k in set(y)|set(x)
            if k!=0 and (frei or k<1024))
    e = EY+abs(g)*EX
    bits = 25 if m=='B' and (frei or s==1) else 24
    anzahl = 4 if m=='B' else 3
    for tol,klein,gross in ((Q('1e-17'),2**(bits-1),2**bits),
                            (Q('5.3e-11'),anzahl-1,anzahl)):
        assert klein*tol < L and H/gross + e < tol
    print(m,25+(s+1)//2,'frei' if frei else 'fest',
          '| L >',L*10**13//1,'·10^-13, H <',-(-H*10**13//1),
          '·10^-13 | Bits',bits,'| alte Nachrichtenanzahl',anzahl)


def aenderung():
    # I1.9, exakter Gegenzeuge zu t3 allein. Hier zusätzlich Flüsse einschliessen.
    H,z,G,x,b,frei = referenz()
    assert INFO == ('L',1941,0,1,2049) and 3 in frei
    _,P,_,_ = daten(N)
    A,B = (ideal(eltern,P) for eltern in ((12,23,24),(14,23,24)))
    E = {(i,j) for i,j in G if j<25} | {(i,25) for i in A} | {(i,26) for i in B}
    assert 13 not in A and 13 in B and 13 in P[14]
    t = z[:N]+[sym(len(H))]
    w = z[N:-1]+[Poly(HALB)]*2
    h,c = direkt(E,t,w)
    h.append(t[3]-b[3]-RHO*sym(-1))
    shift,r = fixpunkt(h,x+[b[25]])
    t,w = ([sub(p,shift) for p in a] for a in (t,w))
    assert all(w[i]==Poly() for i in Z)
    assert min(min(lo(p,r),1-hi(p,r)) for i,p in enumerate(w) if i not in Z)>0
    d = [w[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert min(lo(t[j]*d[i]-t[i]*d[j],r) for i,j in E)>0
    assert {16,19} <= gleiche_zeiten(c,t,b,r)
    dx,dy = w[16]-b[N+16], w[19]-b[N+19]
    assert Q('-2.396e-10') < lo(dx,r)-RHO <= hi(dx,r)+RHO < Q('-2.395e-10')
    assert Q('-4.057e-12') < lo(dy,r)-RHO <= hi(dy,r)+RHO < Q('-4.055e-12')
    dk = K*dy
    err = K*RHO+Q('1e-60')
    assert Q('-8.110e-12') < lo(dk,r)-err <= hi(dk,r)+err < Q('-8.109e-12')
    print('N26 L | t3 exakt gleich, −8,110e-12 < ΔC19 < −8,109e-12.')


if __name__=='__main__':
    kette()
    genauigkeit()
    for m in 'LBU':
        for s in (-1,1):
            for frei in (False,True):
                code(m,s,frei)
    print('Gesamtfluss | Bei fester Summe ist ein y-Intervall der Breite 2,4e-10 möglich.')
    aenderung()
    print('PASS I1.10 | Flusszerlegung, Nachricht und Gegenzeuge.')

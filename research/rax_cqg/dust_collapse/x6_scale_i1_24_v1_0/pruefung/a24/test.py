# SPDX-License-Identifier: Apache-2.0
"""I1.24 – lokale Beiträge und vollständige erste Variation, Python 3.12."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O ausführen.')
root = Path(__file__).resolve().parent.parent / 'ref'
sys.path.insert(0, str(root))
import relais
sys.path.insert(0, str(root/'ref'/'bestand22'))
import bestand as b

P, var = b.P, b.var
L = Q(65537, 65536)
U = Q(1,8)
R = U*(L-1)
assert R == relais.R == Q(1,524288) and L == relais.L
assert relais.abweichung(Q(1),L) == (0,)*6
A, T = var(1)-var(0), var(2)-var(1)
u, w = var(101), var(102)
r = w*L-u
point = {0:0, 1:1, 2:1+L, 101:U, 102:U}
before = -Q(1,2)*(u*A*A+w*T*T)
opened = u*(Q(1,2)-A)+w*(L*L/2-L*T)
pre = opened-r*A
mock = r*Q(1,2)*(1+A*A)
assert opened-before == Q(1,2)*(u*(A-1)*(A-1)+w*(T-L)*(T-L))
assert pre+mock-before == Q(1,2)*w*(L*(A-1)*(A-1)+(T-L)*(T-L))

def check(s):
    b.zweig(s)  # Prüft Wirkungsableitungen gegen den Originalgenerator.
    m = list(b.schalte('L',Q(1941),s,0)[:3])
    d, a, z = b.sym(-1), b.sym(-2), -3+b.sym(35+s)
    m[2] += (Q('.00635995')+s*Q('.00004045'))*(d-1941)
    e,c,f,t,wt,eq,_,_ = b.system(s,m,d,a,Q(2049),z)
    lab = 'N'+str(e+1)
    assert len(c)==(198 if s<0 else 213)
    past = {i for i,j in c if j==1}
    out = {j:k for (i,j),k in c.items() if i==1}
    assert past=={0} and c[0,1]==1
    assert set(out) == set(t)-{0,1,17,20}
    direct = {j for j in out if not any((i,j) in c for i in out)}
    assert direct=={2,22}
    assert {j:k for j,k in out.items() if k and not wt[j]}=={15:-9,22:1}
    live = {j:k for j,k in out.items() if k and wt[j]}
    assert live == {2:1,3:-9,4:16,5:16,6:16,16:16,18:-8,19:-8,e+1:-9,e+2:-9}
    assert not set(live).intersection(b.AUS)
    assert sum(k*wt[j]*(t[j]-t[1]) for j,k in live.items())-U-m[1] == eq[len(f)+1]
    assert m[1] == Q('3.465') and U+m[1] == Q('3.590')
    # Frei variierte t_i, w_i vor dem Einsetzen von Grenz- und Ausgangswerten.
    x = {i: var(i) for i in t}
    g = {i: var(100+i) for i in t}
    for i,j in c:
        atom = -Q(1,2)*g[j]*(x[j]-x[i])*(x[j]-x[i])
        assert sum(x[k]*atom.d(k) for k in t) == 2*atom
        assert sum(g[k]*atom.d(100+k) for k in t) == atom
        if (i,j)==(0,2):
            assert not atom.d(1)
    # 4 Quellimpulse und W einbezogen. Endbedingung bleibt unverändert.
    allvars = list(t)+[100+i for i in t]+[200+i for i in b.Z]+[300]
    def probe(delta, val, targets):
        assert delta.setze(point)==P(val)
        for i in allvars:
            assert delta.d(i).setze(point)==P(targets.get(i,0))
    probe(opened-before, 0, {})
    probe(pre-before, -R, {0:R,1:-R,101:1,102:-L})
    probe(mock,R,{0:-R,1:R,101:-1,102:L})
    probe(pre+mock-before,0,{})
    assert mock.d(1).d(1).setze(point)==P(R)
    # Nur Uhrgradient getroffen. Bestmöglicher Rest im Wert bei genau diesem Gradienten.
    probe(pre+Q(1,2)*r*A*A-before, -R/2, {101:Q(1,2),102:-L/2})
    need = r*A
    t_sum = sum(x[i]*need.d(i) for i in t).setze(point)
    w_sum = sum(g[i]*need.d(100+i) for i in t).setze(point)
    assert t_sum == w_sum == P(R) and t_sum != 2*w_sum
    assert (U-U, U-U*L)==(0,-R)
    print(f'PASS {lab} | {len(eq)} Gleichungen inkl. Endbedingung | '
          f'{len(out)} Ausgänge, {len(live)} wirksam | {len(c)} Euler-Basisprüfungen | '
          f'5 Varianten mit je {len(allvars)} Ableitungen')

def independent():
    # Direkte numerische Differenz der getrennt ausgewerteten Wirkungswerte
    # ohne Polynomklasse, ohne analytisch vereinfachte Differenzformel.
    def value(p,mode):
        t0,t1,t2,mu,mw = p
        first = mu*(0.5-(t1-t0))
        second = mw*float(L)*(0.5*float(L)-(t2-t1))
        stock = mw*float(L)-mu
        if mode>0:
            first -= stock*(t1-t0)
        if mode==2:
            first += stock*(1+(t1-t0)**2)/2
        return first+second+(mu*(t1-t0)**2+mw*(t2-t1)**2)/2
    p = [0.,1.,1.+float(L),.125,.125]
    h = 2.**-12
    for mode in range(3):
        for j in range(5):
            step = [float(j==k)*h for k in range(5)]
            hi,lo = ([x+sign*v for x,v in zip(p,step)] for sign in [1,-1])
            target = float([R,-R,0,1,-L][j]) if mode==1 else 0.
            assert abs((value(hi,mode)-value(lo,mode))/(2*h)-target)<1e-12
    print('PASS | 15 zentrale Differenzen, Schritt 2^-12, Fehler < 10^-12')

if __name__=='__main__':
    b.quellen()
    for sign in [-1,1]:
        check(sign)
    independent()
    print('PASS I1.24 | Bedarf',R,'| Wirkungsrest bei passendem Uhrgradienten',-R/2,
          '| kein autonomer Zufluss belegt | P3 HOLD')

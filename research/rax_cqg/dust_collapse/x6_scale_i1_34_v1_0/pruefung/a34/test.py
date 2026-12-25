# SPDX-License-Identifier: Apache-2.0
"""I1.34 · Zwei bewegte Geber, Energieübertragung und Rückwirkung."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from itertools import product

if not __debug__:
    raise SystemExit('Ohne Optimierung starten')
root = Path(__file__).resolve().parents[1]/'ref'/'ref'
sys.path[:0] = [str(root/'a26'), str(root/'ref/ref/bestand22')]
import test as codec
import bestand as b
K, P = codec.K, codec.P
u, L, F = Q(1,8), 1+Q(1,65536), Q('.020831257942')
B, m, k = 1+L, P.MU*u, 48
D1 = u*(L-1)
low = Q('.020831252179')
assert B == b.B and D1 == Q(1,524288)
assert P.I == Q(1393376,969969) and 2*m*P.I == u

def demand(y):
    t3 = Q(19,6)+(y+1-Q(19,6)-(9-B)/8)/(K.S+1)
    return u*(t3-B)-u

def budget():
    # Globale obere und untere Schranken einschliesslich Codierung.
    error = u*Q('1e-11')/(K.S+1)
    assert error < Q('5.961e-19')
    assert codec.n*codec.m <= 2**44 and codec.step+codec.eps < Q('1e-11')
    assert codec.radius <= codec.n*codec.step
    assert codec.strip+abs(codec.ratio)*codec.step <= codec.m*codec.step
    for s in (-1,1):
        b.zweig(s)
        for dim,lead,sign in ((0,(1,0),-1),(1,(0,1),1)):
            c = codec.C[s]
            assert sign*c[lead] > sum(ij[dim]*abs(v) for ij,v in c.items() if ij != lead)
        assert low < demand(codec.H(s,1,-1))-error
        assert demand(codec.H(s,-1,1))+error < F
    assert Q('.020829') < low-D1 < F-D1 < Q('.020830')
    count = 0
    for i,j in product(range(-5,6),repeat=2):
        x,v = Q(i,5),Q(j,5)
        message = codec.send44(x,v)
        assert 0<=message<2**44
        for s in (-1,1):
            h = codec.get44(message)[s]
            delta = demand(h)-D1
            assert 0 < delta < F-D1
            assert abs(h-codec.H(s,x,v))+codec.eps < Q('1e-11')
            assert u+F == u*L+F-D1 == u+D1+delta+(F-D1-delta)
            count += 1
    print('PASS |',count,'Dosierungen | Bedarf in (0.020831252179,0.020831257942) | Prognosefehler < 5.961e-19')

def charge(x):
    return x*x*x*(10-15*x+6*x*x)

def rate(x):
    return 60*x*x*x*x*x*(1-x*x)*(1-x*x)

def profile():
    # Symbolisches Differenzieren der lokal aktiven Terme um e=0.
    # Die Abschneider sind dort 1. An den Enden verschwindet h'.
    var = b.var
    X = var(99)
    assert charge(X*X).d(99) == rate(X)
    assert charge(Q(1,4))==Q(53,512)
    vmax = Q(32,21)
    amax = vmax*Q(32,7)*Q(5,2)
    assert Q(630,256)<Q(5,2)
    assert u/2 - m*vmax**2/2 - 2*(m*amax/2 + F*Q(15,4))**2/(m*k*k) > Q('.0078')
    # Erste Jets als Polynome. e_r und e_q sind Abweichungen um die Sollbahn.
    f,v,a,jump,gain,gate = [var(i) for i in range(6)]
    r,q1,q2,y1,y2 = [var(i) for i in range(6,11)]
    x1,x2 = Q(3,5),Q(4,5)
    # Differential von g am Einheitsvektor x ist I - xx^t.
    dg1 = y1*(1-x1*x1)-y2*x1*x2
    dg2 = y2*(1-x2*x2)-y1*x1*x2
    assert not x1*dg1+x2*dg2
    dz = var(11)
    # Lineare Teile von r-F(z) und q-F(z)g(y) bei festem Zustand.
    er = r-v*dz
    eq = x1*(q1-x1*v*dz-f*dg1)+x2*(q2-x2*v*dz-f*dg2)
    assert eq == x1*q1+x2*q2-v*dz
    for i in (0,1,2):
        mr = m/2 if i else Q()
        mq = m-mr
        dc = gain if i else b.P()
        # Der Ausdruck enthält die volle Abhängigkeit der physikalischen
        # Ladepotenziale von q,r und der Steuergrösse dc.
        stored = dc*(charge(b.quadrat(f*x1+q1)+b.quadrat(f*x2+q2))-charge(b.quadrat(f+r)))
        linear = -m*v*a*dz+(-mr*a+dc*jump)*er+(-mq*a-dc*jump)*eq
        V = stored+linear
        zero = {j:Q() for j in range(6,13)}
        assert not V.setze(zero) and not V.d(4).setze(zero)
        grad = [V.d(j).setze(zero) for j in range(6,12)]
        assert not grad[-1] and not grad[-2] and not grad[-3]
        assert grad[0]==-mr*a+dc*(jump-rate(f))
        assert grad[1]==x1*(-mq*a+dc*(rate(f)-jump))
        assert grad[2]==x2*(-mq*a+dc*(rate(f)-jump))
    n = 0
    for i,delta in enumerate((0,D1,demand(codec.get44(codec.send44(Q(),Q()))[1])-D1)):
        mr = m/2 if i else Q()
        mq = m-mr
        prev = D1 if i==2 else Q()
        for step in range(129):
            x=Q(step,128)
            z,v,a,_ = P.hub(x)
            gate = P.stufe(32*x-1)-P.stufe(32*x-30)
            assert 0<=z<=1 and 0<=v<=vmax and abs(a)<=amax
            assert gate==1 or (not v and not a and not rate(z))
            remaining = F-prev-delta*charge(z*z)
            onload = prev+delta*charge(z*z)
            assert remaining >= 0 and onload >= 0
            assert (u/2+mr*v*v/2+mq*v*v/2)+(u/2-m*v*v/2)+remaining+onload == u+F
            # Beide Teilenergien einschliesslich Bewegung. Der gemeinsame
            # Kopplungsterm liefert und empfängt die Differenz der Leistungen.
            power = delta*rate(z)*v
            assert (mr*v*a-power)+(mq*v*a+power)-m*v*a==0
            assert -m*v*a+(mr*a-delta*rate(z))*v+(mq*a+delta*rate(z))*v==0
            n += 1
    print('PASS |',n,'Profilpunkte | Geber, Last, Takt, Steuerung | Energie und Leistung')

def reactions():
    t = list(map(b.var,range(4)))
    u0,w,h,stock = map(b.var,(101,102,103,400))
    A,Y,T = [t[i+1]-t[i] for i in range(3)]
    old = -(u0*A*A+w*Y*Y+h*T*T)*Q(1,2)
    new = Q(3,2)*u0-(u0+stock)*(A+Y+T)
    diff = new-old
    assert not new.d(1) and not new.d(2)
    p = b.var(500)
    point = {0:0,1:1,2:B,3:B+p}
    ids = [0,1,2,3,101,102,103,400]
    g = [diff.d(i).setze(point) for i in ids]
    assert g == [stock, u0-w*L, w*L-h*p, h*p-u0-stock, 1-L-p,
                 b.P(L*L/2),p*p*Q(1,2),-B-p]
    assert not sum(g[:4])
    assert diff.d(1).d(1)==u0+w and diff.d(2).d(2)==w+h
    nom = {101:u,102:u,103:u,400:F}
    value=diff.setze(point).setze(nom)
    assert value==u*((p-1)*(p-1)+(L-1)**2)*Q(1,2)-F*(B+p)
    assert value.d(500)==u*(p-1)-F
    for R in (low,F):
        x = 1+R/u
        assert x>1 and g[2].setze(nom).setze({500:x})==b.P(D1-R)
        d=value.setze({500:x})[()]
        assert Q('-.064229856902') < d < Q('-.064229856900')
    print('PASS | Wirkung | 4 Uhren, 3 Gewichte, Vorrat | -0.064229856902 < Differenz < -0.064229856900')
    print('PASS I1.34 | geschlossene Umlagerung mit präparierter Energie | alte Reaktionen verfehlt | P3 HOLD')

if __name__=='__main__':
    budget()
    profile()
    reactions()

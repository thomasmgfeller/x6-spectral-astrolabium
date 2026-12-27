# SPDX-License-Identifier: Apache-2.0
"""N138. Interne, getrennte Nachrechnung von Teil A mit ganzen Zahlen und Brüchen."""
from fractions import Fraction as Q
from math import isqrt

N = 32
A, B = 0, 1
cases = [Q(1), Q(1,1024), Q(1,4096), Q(1,16384), Q(0)]


def response(d):
    # Messpunkt w[j-7] = x[j-3]. Die letzten sechs w werden neu geschätzt.
    d = d + d[-2::-1]
    w, c = [Q(0)]*14, [Q(0)]*6
    for j in range(N):
        est = w[-14:-6]
        def tail(x):
            return sum(k*y for k, y in zip(d[1:], x[-8:][::-1]))
        for h in c[-6:]:
            est.append((128*h-tail(est))/d[0])
        u = tail(est)/128
        w.append((128*((j == 0)+u)-tail(w))/d[0])
        c.append(u)
    assert [i for i,x in enumerate(w[14:]) if x] == list(range(7))
    assert [i for i,x in enumerate(c[6:]) if x] == list(range(7,15))
    return c[6:]


# Die ersten acht Spalten der Matrix eines Schrittes mit zwei Ausgangsports.
# Reihenfolge vor dem Schritt: zA,zB, dreimal nach A, dreimal nach B.
def matrix(tap):
    r, h = (3,4) if tap else (5,0)
    return [
        (3*r,0,4*r,0,0,0,0,0),
        (0,3*r,0,0,0,4*r,0,0),
        (0,0,0,25,0,0,0,0),
        (0,0,0,0,25,0,0,0),
        (0,-20,0,0,0,15,0,0),
        (0,0,0,0,0,0,25,0),
        (0,0,0,0,0,0,0,25),
        (-20,0,15,0,0,0,0,0),
        (3*h,0,4*h,0,0,0,0,0),
        (0,3*h,0,0,0,4*h,0,0),
    ]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def supply(tapped):
    x = [0,0,1,0,0,0,0,0]
    ports = [Q(0),Q(0)]
    path = []
    for j in range(N):
        y = [dot(row,x) for row in matrix(j in tapped)]
        x = y[:8]
        denom = 2*625**(j+1)
        for arm in (A,B):
            ports[arm] += Q(y[8+arm]**2,denom)
        assert sum(ports)+Q(dot(x,x),denom) == Q(1,2)
        path.append(tuple(ports))
    return path


def root(q):
    # Unterer Rand eines Intervalls der Breite 10^-12
    return isqrt((q*10**24)//1)


def check():
    for tap in (False,True):
        cols = list(zip(*matrix(tap)))
        for i, v in enumerate(cols):
            for k, w in enumerate(cols):
                assert dot(v,w) == 625*(i == k)
    empty = supply([])
    assert not any(a or b for a,b in empty)
    income = supply(range(7,15))
    for sign, row in (('+',[-73240,-154481,80682,-8261,310600]),
                      ('-',[219720,-136431,82980,-14105,318216])):
        c = response(row)
        cost = [sum(v*v for v in c[:j+1]) for j in range(N)]
        limits = [(income[j][i]/cost[j],j,'AB'[i])
                  for j in range(7,15) for i in (A,B)]
        force = [(1/c[j]**2,j) for j in range(7,15)]
        q,j,arm = min(limits)
        f,t = min(force)
        assert q < f
        print(sign, 'lokal²',q,'j',j,arm,'Grenze mal 10^12 abgerundet',root(q))
        print(sign, 'Kraft²',f,'j',t,'Grenze mal 10^12 abgerundet',root(f))
        print(sign, 'Kosten je Arm für Eins',cost[-1])
        for a in cases:
            aa = a*a
            fees = income if a else empty
            failed = [j for j in range(N) if aa*cost[j] > min(fees[j])
                      or aa*c[j]**2 > 1]
            print(sign,a,'Stopp', min(failed,default='keiner'))
            assert bool(failed) == (aa > q)
        # Ergänzung nach Auswertung: Gemeinsam verfügbare und zum Ende
        # lokal verbuchte Energie reichen jeweils aus. Dazwischen fehlt sie.
        witness = Q(1,5000) if sign == '+' else Q(49,500)
        shared = min((sum(income[k])/(2*cost[k]),k) for k in range(7,15))
        terminal = min(income[14])/cost[14]
        assert q < witness**2 < min(terminal, shared[0], f)
        bad = [(k,i) for L,k,i in limits if L < witness**2]
        print(sign,'gemeinsame Grenze mal 10^12 abgerundet',root(shared[0]),'j',shared[1])
        print(sign,'Zeuge',witness,'lokale Verletzungen auf Referenzpfad',bad)
        # Getrennte Variante mit Zusatzleitung, früheste Ankunft bei j=10.
        rho,jA,jB = min(((income[r][A]+income[s][B])/(cost[r]+cost[s]),r,s)
                        for r in range(6,15) for s in range(6,15)
                        if abs(r-s)<=3 and r+s > 12)
        assert rho < witness**2 and rho <= f
        assert (jA,jB) == ((10,9) if sign == '+' else (6,9))
        send = income[jB][B]-rho*cost[jB]
        assert send >= 0 and (send == 0) == (sign == '-')
        for k in range(N):
            a0 = income[k][A]-rho*cost[k]+send*(k>=10)
            b0 = income[k][B]-rho*cost[k]-send*(k>=7)
            assert min(a0,b0) >= 0
            transit = send*(7<=k<10)
            assert a0+b0+transit+2*rho*cost[k] == sum(income[k])
        print(sign,'Zusatzleitung²',rho,'Schnitt',jA,jB,
              'Grenze mal 10^12 abgerundet',root(rho),'Sendung mal 10^12 abgerundet',int(send*10**12))
        assert all(L >= q for L,j,i in limits)
        assert sum(L == q for L,j,i in limits) == 1
        assert all(L >= q for L,j in force)
        assert all(L > q for L,j,i in limits if j == 14)
    print('PASS N138 | Teil A | verzögerte Vorhersage und ganzzahlige Portmatrizen')


if __name__ == '__main__':
    check()

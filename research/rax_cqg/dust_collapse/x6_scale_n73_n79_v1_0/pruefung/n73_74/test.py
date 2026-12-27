# SPDX-License-Identifier: Apache-2.0
"""Exakte Zusatzspalten N73/74. R wird in Einheiten a ausgegeben."""
from fractions import Fraction as Q
from math import comb
from itertools import product

if not __debug__:
    raise SystemExit("Ohne -O ausführen")
z = Q(1062, 137)
k = z / 4096
C = (1, -9, 16, -8)

def book(b, gaps, report=False, physical=True):
    # Neueste alte Uhr zuerst. N71 liefert genau diese alte Kettenvergangenheit.
    old = [4-b-i for i in range(4)]
    time = list(reversed(old))
    R = [Q(0)]*4
    moment = 0
    U = []
    rows = []
    for j, step in enumerate([1] + list(gaps)):
        x = 5 if j == 0 else time[-1]+step
        d = [x-v for v in reversed(time[-4:])]
        D = sum(c*t*t for c,t in zip(C,d))
        w = (531 + z*D)/4096
        if physical:
            assert 0 < w < 1 and min(d)>0
        U.append(w/k)
        dr = [w*c*t for t,c in zip(d,C)]
        for i,v in enumerate(dr):
            R[-1-i] += v
        time.append(x)
        R.append(-sum(dr))
        moment -= w*D
        assert sum(R) == 0
        assert sum(t*r for t,r in zip(time,R)) == moment
        rows.append((D,w,*dr,R[-1]))
        if report:
            print("Y",j+1,"t D w dR[neueste zuerst] Geburt",x,*rows[-1])
    if report:
        print("Zeiten",*time)
        print("Delta R inkl. neuer Orte",*R,"Moment",moment)
    return U, R, rows

for b in (0,1):
    u, R, rows = book(b, [],True)
    assert rows[0][0] == (-19,-21)[b]
    assert R[3] / k == (Q(99,2),95)[b]
    assert R[3] == rows[0][1]*(1+b)
    assert R[3-(1-b)] == rows[0][1]*(-18,2)[b]
    u, R, rows = book(b,[1]*3, True, physical=False)
    if b:
        assert u[-1] < 0
        print("Verworfen ab Y4 wegen Gewicht")
    else:
        assert R[2:4] == [-99*k, -Q(99,2)*k]
    u, R, rows = book(b,[1],True)
    assert rows[-1][-1] == (1+b)*rows[-1][1]

def f(r,s,t):
    return [Q(91,2),18*r*r+81*r-364,
            258*r*r+480*r*s+721*r+256*s*s+640*s+732,
            322*r*r+608*r*s+128*r*t+1297*r+392*s*s+272*s*t+1216*s+128*t*t+576*t+632]

# Stützstellen für Polynome vom Grad <= 3 je Variable, ausserhalb des
# zulässigen Gewichtsbereichs ausdrücklich nur algebraische Identitäten.
for r,s,t in product(range(1,5),repeat=3):
    x=1+r
    y=x+s
    h=y+t
    for n in range(1,5):
        (U,A,_),(V,B,_)=[book(b,[r,s,t][:n-1],physical=False) for b in (0,1)]
        assert (B[3]-A[3])/k == f(r,s,t)[n-1]
        if n>=2:
            assert 2*U[1] == 107-4*x and 2*V[1]==105-8*x
        if n>=3:
            assert 2*U[2]==2*x*x-4*x*y+4*y+103
            assert 2*V[2]==2*x*x-4*x*y+36*y+87
            g = -891 + 16*(x+1)*U[1] - 8*(y+1)*U[2]
            assert A[2] == k*g
        if n==4:
            u=3-x
            assert V[3]==8*u*u+Q(9,2)-16*u*(s+t)-s*s-2*s*t
    q=4*x**4+144*x**3-3012*x*x+4228*x+9661
    assert (-8*x*x+16*x-428)**2-64*(x-1)*(-40*x*x+824*x-447)==16*q
a,b = Q(59,20),Q(105,8)
p=[9661,4228,-3012,144,4]
coeff = [sum(v*sum(a**(i-j)*b**j*comb(i,j)*comb(4-i,l-j)
                   for j in range(max(l+i-4,0),min(i,l)+1)) for i,v in enumerate(p))
         for l in range(5)]
assert max(coeff)<0
print("Diskriminante geteilt durch 16 nach Substitution",*coeff)
for u in (Q(1,20),Q(2)):
    assert (8*u*u+Q(9,2))**2/(64*u)<11
print("PASS N73/74 | 64 Tripel, vier Längen, beide Eingänge, Diskriminante, Endpunkte")

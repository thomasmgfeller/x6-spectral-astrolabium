# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Spalten- und Linkzählung, rationaler Einschluss der P-Orte."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")
A = F(137,2)
D = F(1,256)

def costs(k):
    # Zeiten in Einheiten D, Bilanz ab P (ohne die Eingangsspalten von P).
    stamp, past, flow, count = [], [], [], []
    def append(t, parents):
        n = len(stamp)
        anc = set(parents)
        for a in parents:
            anc.update(past[a])
        layer = {a:sum(a in past[b] for b in anc) for a in anc}
        assert {a for a in anc if layer[a]<4} == set(parents)
        assert all(layer[a] == 0 for a in parents)
        mass = A + sum((D*(t-stamp[a]))**2 for a in parents)
        stamp.append(t)
        past.append(anc)
        flow.append(F(0))
        count.append(len(parents))
        for a in parents:
            f = (t-stamp[a])*D*mass
            flow[a] += f
            flow[n] -= f
        return n
    P = [[append(t,[]) for t in (1,2,3,4)] for _ in range(k)]
    W = {(a,b):[append(5,P[a]+P[b]) for _ in range(4)]
         for a,b in combinations(range(k),2)}
    T = [[append(6,[v for pair in W if i in pair for v in W[pair]])
          for _ in range(4)] for i in range(k)]
    O = [append(7,T[i]+T[i+1]) for i in range(k-1)]
    assert sum(flow)==0
    assert len(stamp)+99*k==107*k+4*comb(k,2)+k-1
    assert sum(count)+16*k==16*k+64*comb(k,2)+8*(k-1)
    w,t,o = A+60*D**2,A+4*(k-1)*D**2,A+8*D**2
    for i,row in enumerate(P):
        assert [flow[a] for a in row]==[4*(k-1)*j*w*D for j in (4,3,2,1)]
        deg = 1 + (0<i<k-1)
        assert all(flow[a] == (deg*o-4*(k-1)*t)*D for a in T[i])
    assert all(flow[a]==(8*t-20*w)*D for row in W.values() for a in row)
    assert all(flow[a]==-8*o*D for a in O)
    print("DAG",k,len(stamp)+99*k,sum(count)+16*k,"P1",flow[0])

# Gerichtete rationale Intervallgrenzen. Gröbere Eingangseinschlüsse aus
# dem Referenzstamm, keine neue Wurzelprüfung. Alle Zeitabstände positiv.
p = F("4.695647901")
ell = F("1.654677938")
v = F("1.130253581")
eps = F("1e-9")
r = F(9,5)
h = F(1,2**26)
def reaction(slot,low,high,k):
    M,H = [],[]
    for s in (1,-1):
        m,u = A+(slot*D)**2,slot*D
        for c,a,b in [(1,low,high),(-9,F(17,10),F(17,10)),
                      (32,ell,ell+eps),(-16,v,v+eps)]:
            lag = (p+eps-a if c*s>0 else p-b)+slot*D
            assert lag>0
            m += 3*c*lag**2
            u += 3*c*lag
        assert 0<m<F(280576,531) and u>0
        M.append(m)
        H.append(u)
    incoming = 4*(k-1)*(5-slot)*D*(A+60*D**2)
    assert M[0]>=M[1] and H[0]>=H[1]
    return incoming-M[0]*H[0], incoming-M[1]*H[1]

def check(slot,start,end,k):
    a,b=reaction(slot,r+(start-F(1,4))*h,r+(end+F(1,4))*h,k)
    print('P',slot,'K',k,'marks',start,end,'floor/ceil x10000',
          a*10000//1,-(-b*10000//1))
    return a,b

for k in (2,3,4,6,8,12):
    costs(k)
for j in range(1,5):
    assert check(j,0,65535,2)[0]>-25000
    assert check(j,0,65535,7310 if j==1 else 7312)[1]<25000
assert check(1,0,7310,7311)[1]<25000
assert check(1,65535,65535,7311)[0]>25000
assert check(1,0,65535,7312)[0]>25000
# W,T,O auf dem ganzen Abschnitt bis 7312 mittels Dreiecksungleichung.
assert A+4*7311*D**2<69
assert max(28,4*7311+2,8)*69*D<25000

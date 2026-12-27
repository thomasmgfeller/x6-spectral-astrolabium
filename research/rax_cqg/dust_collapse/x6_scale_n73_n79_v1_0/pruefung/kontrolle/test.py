"""N72–N74. Gegenprobe über Differenzen der Wirkung bei festen Gewichten."""
from fractions import Fraction as F
from itertools import combinations

Z = F(1062, 137)
K = Z / 4096
C = (1, -9, 16, -8)

def evaluate(arm, times):
    # Abgeschlossener Stamm und zwei getrennte Arme bis Zeit 10.
    t = {'L': F(-5,4), '0':0, '1':1, '2':2, '3':3}
    past = {}
    for j in t:
        past[j] = set(past)
    for s in 'AB':
        p = '3'
        for h in range(4, 11):
            j = s + str(h)
            t[j] = h
            past[j] = past[p] | {p}
            p = j
    p = 'A4' if arm else '3'
    for i,h in enumerate(times,1):
        j = 'Y' + str(i)
        t[j] = h
        past[j] = past[p] | {p}
        p = j
    # Berechne alle Beiträge zur Wirkung anhand der strikten Ordnung.
    coef = {}
    w = {}
    for j,pre in past.items():
        d = 0
        for i in pre:
            n = sum(i in past[k] for k in pre)
            if n < 4:
                coef[i,j] = C[n]
                d += C[n]*(t[j]-t[i])**2
        w[j] = F(1,8) if len(pre) < 4 else (531+Z*d)/4096
    assert all(0 < v < 1 for v in w.values())
    # Bei konstantem w ist die Wirkung quadratisch in der Uhrzeit.
    def action(i,h):
        u = dict(t)
        u[i] += h
        return -sum(c*w[b]*(u[b]-u[a])**2 for (a,b),c in coef.items()
                    if a == i or b == i)/2
    # Beiträge ohne i kürzen sich. h wirkt nur bei fester Ordnung.
    h = F(1,10000)
    r = {j:(action(j,h)-action(j,-h))/(2*h) for j in t}
    assert sum(r.values()) == 0
    assert sum(t[i]*v for i,v in r.items()) == -sum(
        c*w[j]*(t[j]-t[i])**2 for (i,j),c in coef.items())
    return r,w

empty = evaluate(False,())[0]
assert empty['A4'] == empty['3'] == 0
for arm,keys,coeff in [(True,['A4','3','2','1'],[1,-18,48,-32]),
                       (False,['3','2','1','0'],[2,-27,64,-40])]:
    r,w = evaluate(arm,[5])
    changes = dict(zip(keys,coeff))
    changes['Y1'] = 1
    assert w['Y1'] == K * (F(99,2) if arm else F(95,2))
    for j in r:
        assert r[j]-empty.get(j,0) == w['Y1']*changes.get(j,0)
    print('A' if arm else 'B', 'w1', w['Y1'], 'delta/w1',changes)

def certificate(ts):
    a,_ = evaluate(True,ts)
    b,_ = evaluate(False,ts)
    d = (b['3'] - a['A4'])/K
    parts = [F(91,2)]
    x = ts[1]-3
    parts.append(9*(2*x*x+x-F(111,2)))
    if len(ts) >= 3:
        y = ts[2]-3
        parts.append(16*(15*y*y-20*y+F(97,2)+(y-x)**2))
    if len(ts) >= 4:
        u = ts[3]-3
        parts.append(8*(7*u*u+40*u-F(249,2)+u*u-(u-y)**2+9*(u-x)**2))
    assert d == sum(parts)
    if len(ts)==2:
        assert a['3'] > 757*K and a['A4'] < -414*K
    else:
        assert d > (732 if len(ts)==3 else 632)
    return d

# Eng benachbarte Zeiten, ungleiche Lücken und variable Länge.
for n in range(2,7):
    cases = [[5,*t] for t in combinations([5+F(i,10) for i in (1,2,3,4,5,6)],n-1)]
    cases.append([5+F(j,1000) for j in range(n)])
    out = [certificate(t) for t in cases]
    print('n',n,'pairs',len(out),'min diff/K',min(out))
print('PASS N72-N74 common schedules | exact rational checks')

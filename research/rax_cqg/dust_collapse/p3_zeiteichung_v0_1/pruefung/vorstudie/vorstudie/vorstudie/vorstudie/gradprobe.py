# SPDX-License-Identifier: Apache-2.0
"""Letzter Kontakt mit fester Quelle B, fester Vergangenheit und I = 1.

Mit x = t10 ist U quadratisch ebenso wie w. Die Zeitstösse haben die
kubischen Leitkoeffizienten -c_a w2, der Zeitgegenrotor hat C w2
mit C = Summe c_a. Die Materialstösse sind höchstens quadratisch.
Jede x-unabhängige Vorbelegung lässt deshalb in der Endenergie

    a6 = w2**2 * (Summe c_a**2 + C**2) / 2 > 0

unverändert. Auf einem ganzen Lastintervall kann eine Energiedifferenz
dieser 20 Impulskanäle allein durch Arbeit vom Grad <= 5 in x nicht
identisch ausgeglichen werden. Dazu gehören bei quasistatisch gewähltem
Weg -Integral L dx, Integral x dL und B Delta U. Es ist keine Aussage
über beliebige Antriebe, zusätzliche Vorratsräder oder über die drei
diskreten Lasten allein. Geprüft werden algebraische Identitäten an
rationalen Mittelpunkten der Eingangsboxen, keine neuen Intervallbeweise.
"""
import json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD = ROOT / "vorstudie" / "vorstudie"
S = Q(786361718748578919257229775609, 2*10**32)
G = Q(3, 4*2**38)
ZEIT = (7,8,9,10,11,12,13,14,16,17,18,19,20,22)

def read(path):
    return json.loads(path.read_bytes())

def mid(box):
    return Q(sum(box), 2*10**72)

def diff(values, order):
    for _ in range(order):
        values = [b-a for a,b in zip(values, values[1:])]
    return values

def check(src, state, table):
    k,H,B = map(mid, (src["start"]["k"],src["start"]["H"],src["endkraft"]))
    assert H > 2*k > 0
    t = {int(a):mid(y) for a,y in src["start"]["zeit"].items()}
    t[8],v8,u8,t[9],v9,u9 = map(mid, state["null"][:6])
    c = {a:Q(g)+(G if a==9 else 0) for a,i,g in table if i==10}
    C = sum(c.values())
    assert C == -24+G and set(c) == {7,8,9,14,18,19,22}
    w2 = S*S*C*(2*k-H)/(2*k*(H-k))
    lead = [-c.get(a,0)*w2 for a in ZEIT] + [0]*4 + [C*w2,0]
    a6 = w2*w2*(sum(v*v for v in c.values())+C*C)/2
    assert a6 == sum(v*v for v in lead)/2 > 0

    # Vorbelegung durch beide unbelasteten Kontakte. Die Gegenrotoren
    # erhalten stets das Negative der jeweiligen Gruppensumme.
    def balanced(P,M):
        return P+M+[-sum(P),-sum(M)]
    def hit(i,v,u,u0):
        r = {a:Q(g)+(G if a==i-1 else 0) for a,j,g in table if j==i}
        p = k*(u+1-t[i]+t[i-1])
        w = S*(1+v)
        f = {a:-g*w*(t[i]-t[a]) for a,g in r.items()}
        f[i-1] += p
        f[i] = -sum(f.values())
        mu = H*(u-u0)
        m = {i-1:mu, i:-mu+p+k*(u-v)}
        return balanced([f.get(a,0) for a in ZEIT], [m.get(a,0) for a in (7,8,9,10)])
    u7 = mid(src["start"]["A"])/H
    pre = [a+b for a,b in zip(hit(8,v8,u8,u7),hit(9,v9,u9,u8),strict=True)]

    def end(x):
        D = S*(19+sum(g*(x-t[a])**2 for a,g in c.items()))/(2*k)
        U = (H*u9+B+k*(1-x+t[9]+D))/(H-k)
        w = S*(1+U-D)
        p = k*(U+1-x+t[9])
        mu = H*(U-u9)
        V = -mu+p+k*D
        L = w*sum(g*(x-t[a]) for a,g in c.items())-p
        f = {a:-g*w*(x-t[a]) for a,g in c.items()}
        f[9] += p
        J = balanced([f.get(a,0) for a in ZEIT], [0,0,mu,V])
        assert V == -B and J[-2:] == [L,B-mu] and len(J)==20
        return L,w,J

    # Sieben gleichabständige Zeiten nahe der unbelasteten Wurzel.
    lo,hi = t[9],t[9]+2
    assert end(lo)[0] < 0 < end(hi)[0]
    for _ in range(40):
        x = (lo+hi)/2
        if end(x)[0] < 0:
            lo = x
        else:
            hi = x
    h = Q(1,10**9)
    xs = [(lo+hi)/2+j*h for j in range(-3,4)]
    data = [end(x) for x in xs]
    L,w,J = zip(*data)
    assert min(xs)>max(t.values()) and min(w)>0 and max(w)<1
    assert max(map(abs,L))<Q("1e-6") and min(diff(L,1))>0
    assert diff(w,2) == [2*w2*h*h]*5
    for col,b in zip(zip(*J),lead,strict=True):
        assert diff(col,3) == [6*b*h**3]*4
    for degree in range(6):
        assert diff([x**degree for x in xs],6)==[0]
    energy = [sum((p+y)**2-p*p for p,y in zip(pre,j,strict=True))/2 for j in J]
    assert diff(energy,6)==[factorial(6)*a6*h**6]

def main():
    if not __debug__:
        raise SystemExit("Assertions erforderlich")
    plan = read(ROOT/"Plan.json")
    assert Q(plan["I_t"]) == Q(plan["I_u"]) == 1
    src = read(OLD/"vorstudie/daten/Eingaben.json")
    states = read(OLD/"daten/Endantwort.json")
    table = read(OLD/"vorstudie/kern/vertrag.json")
    assert set(src)==set(states) and len(src)==8
    for tag in sorted(src):
        check(src[tag], states[tag], table)
    print("PASS feste Quelle · 8 rationale Präfixe · 20 Impulskanäle · Grad 6 und sechste Differenz")

if __name__=="__main__":
    main()

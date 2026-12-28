# SPDX-License-Identifier: Apache-2.0
"""N178. Inzidenzmatrix und exakte Differenzen der reduzierten Wirkung."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise SystemExit("Ohne -O starten.")

Z = Q(1062, 137)
T = 10**15
E, F, G, H, K = range(23, 28)


def layers(a, b):
    # Strikte Relation der 28 Orte vor und nach den fünf Ergänzungen.
    edges = [(i, i+1) for i in range(4)]
    for start in (5, 14):
        edges.append((4, start))
        edges.extend((i, i+1) for i in range(start, start+8))
    edges.extend([(14-a, E), (23-b, E), (E, F), (F, G), (G, H), (H, K)])
    indices = range(28)
    m = [[(i,j) in edges for j in indices] for i in indices]
    for k in indices:
        for i in indices:
            if m[i][k]:
                for j in indices:
                    m[i][j] |= m[k][j]
    assert not any(m[i][i] for i in indices)
    c = {}
    for j in (E,F,G,H,K):
        c[j] = {}
        for i in indices:
            if m[i][j]:
                n = sum(m[i][k] and m[k][j] for k in indices)
                if n < 4:
                    c[j][i] = (1,-9,16,-8)[n]
    assert [c[j][E] for j in (F,G,H)] == [1,-9,16]
    assert (c[K][E], c[K][F]) == (-8,16) and c[H][F] == -9
    return c


def inspect(a, b, den):
    c = layers(a,b)
    x = Q(1,den)

    def weight(j, d=0, r=0, u=0, v=0):
        # Einheit z/4096. Nur die Uhr e wird um u verschoben.
        t = [Q(-5,4),0,1,2,3] + list(range(4,13))*2
        t.extend([13+u,13+x,13+x+d,13+x+d+r,13+v])
        return Q(531)/Z + sum(v*(t[j]-t[i])**2 for i,v in c[j].items())

    if weight(F) <= 0:
        assert weight(F) < 0 and (a,b) in {(4,5),(5,4),(5,5)}
        return None
    assert 0 < weight(E) < 4096/Z and weight(F) < 4096/Z

    def slope(d, r=None):
        # S* in Einheiten z²/4096 bis auf einen konstanten Summanden.
        last = G if r is None else H
        def action(u):
            w = [weight(j, d, r or 0, u) for j in range(E,last+1)]
            return -sum(q*q for q in w)/4
        step = Q(1,1024)
        return (action(-2*step)-8*action(-step)+8*action(step)-action(2*step))/(12*step)

    # Kubik in d über vier Werte bestimmen, ohne die Formel aus N160.
    def coefficients(fn):
        p, q, s, t = (fn(Q(i)) for i in (0,1,-1,2))
        c2 = (q+s)/2-p
        c3 = (t-2*q+p-2*c2)/6
        return p,q-p-c2-c3,c2,c3

    def evaluate(coef, d):
        v, l, q, k = coef
        return v+d*(l+d*(q+d*k))

    B = coefficients(slope)
    W = coefficients(lambda d: weight(G,d))
    assert B[0]>0 and max(B[1:])<0
    assert W[0]>0 and min(W[1:])>=0 and W[-1]==0
    assert weight(G,Q(1,4)-x) < 4096/Z
    lo, hi = T//den, T//4
    assert lo*den == T and evaluate(B,Q(hi,T)-x) < 0
    while hi-lo > 1:
        mid = (lo+hi)//2
        if evaluate(B,Q(mid,T)-x)>0:
            lo = mid
        else:
            hi = mid
    dl, dh = Q(lo,T)-x, Q(hi,T)-x
    assert dl > Q(1,1024)
    assert slope(dl)==evaluate(B,dl)>0>evaluate(B,dh)==slope(dh)
    # Messfehler an g, ohne Umstimmen von f oder der Elternzeiten.
    eps = Q(1,1024)
    assert slope(dh-eps)>0>slope(dl+eps) and dh+eps < Q(1,4)-x

    # H(d,r) ist quadratisch. Alle nichtkonstanten Koeffizienten sind negativ.
    A = coefficients(lambda d: weight(H,d,0))
    C = coefficients(lambda r: weight(H,0,r))
    mixed = weight(H,1,1)-weight(H,1,0)-weight(H,0,1)+weight(H)
    assert A[3]==C[3]==0 and max(A[1],A[2],C[1],C[2],mixed)<0
    assert A[0] == Q(137,2)-8*(a*a+b*b)-16*(a+b)*x
    assert A[1]==C[1]==-16*(a+b) and (A[2],C[2],mixed)==(-9,-8,-18)
    if weight(H,dl,0)<0:
        ok = 0
    else:
        ok = 1
        assert 0 < weight(H,dh,eps) < weight(H,dl,0) < 4096/Z
        assert weight(H,dl,2)<0
    # Kontrolle der Differenz für beide Klammerenden, auch ausserhalb des
    # zulässigen Bereichs als algebraischer Vorzeichentest.
    for d in (dl,dh):
        for r in (eps,2):
            delta = slope(d,r)-slope(d)
            assert delta == 16*(x+d+r)*weight(H,d,r)
            assert (delta>0) == (ok and r==eps)
    # Gleichzeitiger Doppelanbau. Genaue Existenzprobe ohne Zwischenpflicht.
    if a==b==1:
        q = Q(1,4)
        for d in (dl,dh):
            r = q-x-d
            h = weight(H,d,r)
            k = lambda v: weight(K,d,r,v=v)
            const, lin, quad, cub = coefficients(k)
            assert const==Q(137,2)+q*q-9*(x+d)**2+16*x*x
            assert lin==18*(x+d)-2*q-32*x
            assert r>0 and 0<h<4096/Z and 0<const and lin>0 and quad==cub==0
            assert k(Q(1,2)) < 4096/Z
            assert 2*q*h > Q(3,10)*k(Q(3,10))
            assert 2*q*h < Q(1,3)*k(Q(1,3))
    print("N178",den,a,b,lo,hi,ok)
    return lo,hi,ok


results = {}
for n in (64,128):
    tab = {}
    for pair in product(range(1,6),repeat=2):
        answer = inspect(*pair,n)
        if answer is not None:
            tab[pair] = answer
    assert len(tab)==22 and all(tab[a,b]==tab[b,a] for a,b in tab)
    assert {p for p,v in tab.items() if v[2]}=={(1,1),(1,2),(2,1)}
    results[n] = tab
assert all(results[64][p][0] > results[128][p][1] for p in results[64])
print("PASS Doppelanbau | (1,1) | q=1/4 | 3/10 < v < 1/3 | e frei, f belastet")
print("PASS N178 | 44 Intervalle | 6 positive h-Proben | 38 Ausschlüsse | 6 negative f")

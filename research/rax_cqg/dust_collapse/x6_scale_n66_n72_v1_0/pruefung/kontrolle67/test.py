# SPDX-License-Identifier: Apache-2.0
"""N67: Einzelbeiträge der Arme und Kinder, exakt in Originalzeiten."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy

D = Q(144, 35)
H = Q(19, 3528)
K = H*D**2
T = 8/D
C = (1, -9, 16, -8)


def direct(r, s, X):
    # Jede Zeile ist ein physischer Index des endlichen Modells mit Zeit
    # und anfänglicher Anzahl der Orte im offenen Intervall zum ersten Ziel.
    rows = [(Q(64), 0)]*5
    for children in (1, 1, 2, 2, 2, 2):
        rows += [(Q(t), children+k) for k, t in enumerate((56, 48, 32))]
    times = [Q(64)+D*z for z in (1, 1+r, 1+r+s, X)]
    base = len(rows)
    p = [Q(0)]*base
    w = []
    for j, x in enumerate(times):
        weights = [(i, C[k+j], x-u) for i, (u, k) in enumerate(rows) if 0 <= k+j < 4]
        energy = sum(c*h*h for _, c, h in weights)
        w.append(531+H*energy)
        rows.append((x, -j-1))
        p.append(Q(0))
        for i, c, h in weights:
            reaction = w[-1]*c*h
            p[i] += reaction
            p[-1] -= reaction
        assert sum(p) == 0
        if j == 0:
            assert p[-1] == 0
    assert len(set(p[:5])) == 1
    return w, p[0]/D, [v/D for v in p[base:]], -sum(p[5:base])/4096


def compact(r, s, X):
    x, y = 1+r, 1+r+s
    a = 531+K*(5+46*(1+T)**2-16*(1+4*T)**2)
    b = 531+K*(r*r-45*x*x-16*(x+2*T)**2)
    c = 531+K*(s*s-9*(r+s)**2+80*y*y-16*(y+T)**2)
    t = 16-9*x+y
    d = 531+K*(16-9*x*x+y*y-2*t*X-32*X*X)
    child = a-9*x*b+16*y*c-8*X*d
    p = [r*b-9*(r+s)*c+16*(X-1)*d,
         -(r-45*x-16*(x+2*T))*b+s*c-9*(X-x)*d,
         -(s-9*(r+s)+80*y-16*(y+T))*c+(X-y)*d,
         (32*X+t)*d]
    return [a,b,c,d], child, p


def coefficients(i):
    # Koeffizienten der Lagrange-Basis zu i auf 0,1,2,3.
    poly = [Q(1)]
    for k in range(4):
        if k != i:
            poly = [(x-k*y)/(i-k) for x,y in zip([Q(0)]+poly,poly+[Q(0)])]
    return poly


def start():
    factors = list(map(coefficients,range(4)))
    coeff = [[Q(0)]*4 for _ in range(4)]
    for i,j in product(range(4),repeat=2):
        for X in (0, 5, 10, 20):
            w,h,p,P = direct(Q(i),Q(j),Q(X))
            assert (w,h,p) == compact(Q(i),Q(j),Q(X))
            assert sum(p)+5*h == P*4096/D
            if X == 0:
                for u,v in product(range(4),repeat=2):
                    coeff[u][v] += factors[i][u]*factors[j][v]*P
    assert coeff[0][0] > Q('65.82') and coeff[0][1] > Q('8.73')
    assert all(coeff[u][v] >= 0 for u,v in product(range(4),repeat=2) if (u,v) not in ((2,0),(3,0)))
    assert coeff[2][0] < 0 and coeff[3][0] < 0
    assert direct(Q(8),Q(1),Q(5))[0][1] < 0
    def slope(r):
        return coeff[1][0]+r*(coeff[2][0]+r*coeff[3][0])
    assert slope(8) > 10 and slope(Q('0.248')) > Q('14.7')
    assert Q('68.30')**2 > Q(2445447753,524288)
    assert Q('24.8')/147 < Q(9,50) and Q('24.8')/87 < Q(15,50)
    print('PASS | 64 exakte Spaltentests | 4 Gewichte, Kind, 4 Reaktionen und Armbeitrag')
    print('P-Koeffizienten nach r-Potenz, innerhalb jeder Zeile nach s-Potenz')
    for k,row in enumerate(coeff):
        print(k,*(str(x) for x in row))
    print('PASS | r-Koeffizient bei 8 und 0,248:',slope(8),slope(Q('0.248')))


def tail():
    for i,j,k,R in product(map(Q, (0,1,3,7)),repeat=4):
        z = i+j+k
        v = (0,i,i+j,z)
        w = 531+K*sum(c*(R-u)**2 for c,u in zip(C[::-1],v))
        b = 8*i-8*j+k
        U = 531+K*(16*i*i-9*(i+j)**2+z*z)
        W = 531+K*(-9*k*k+16*(j+k)**2-8*z*z)
        assert w == U-2*K*b*R == W-2*K*b*(R-z)
        dp = [w*c*(R-u) for c,u in zip(C[::-1],v)]
        assert dp[0] == -8*R*w and -sum(dp) == b*w
        assert sum(u*r for u,r in zip(v,dp))-R*sum(dp) == -w*(w-531)/K
    assert Q(18,100)*K*256**2 > 531
    print('PASS | 256 exakte Kettentests | Schutz für grosse Wurzel')


def implementation():
    # Beide ersten positiven Kubikwurzeln der tatsächlich benutzten
    # Intervallroutine gegen neue Brüche aus der vollständigen Rechnung.
    mod = runpy.run_path(str(Path(__file__).resolve().parents[1]/'n67'/'test.py'))
    check, I, scale = mod['check'],mod['I'],mod['S']
    assert scale % (50*2**12) == 0
    calls = []
    def capture(n,g,p,trace):
        assert n == 5
        calls.append((g,p))
    check.__globals__['follow'] = capture
    for i,j in ((1,1),(2,10),(5,10),(10,1),(10,10),(15,1),(1,25),(16,1)):
        calls.clear()
        r,s = Q(i,100), Q(j,100)
        assert 147*r+87*s <= Q('24.8')
        check(I(i*scale//100), I(j*scale//100))
        assert len(calls) == 2
        for index,(g,p) in enumerate(calls):
            lo = 1+r+s+Q(g[2].l,scale)
            hi = 1+r+s+Q(g[2].h,scale)
            left = direct(r,s,lo)[1]
            right = direct(r,s,hi)[1]
            assert left*(-1)**index >= 0 >= right*(-1)**index
            # Endwerte der direkten Reaktionen an einem inneren
            # rationalen Näherungswert. Die Vorzeichen oben belegen die Klammer.
            for _ in range(30):
                mid = (lo+hi)/2
                child = compact(r,s,mid)[1]
                if child*(-1)**index > 0:
                    lo = mid
                else:
                    hi = mid
            values = direct(r,s,(lo+hi)/2)[2]
            assert all(z.l <= value*scale <= z.h for z,value in zip(p,values))
    print('PASS | 8 Anläufe im Dreieck | 16 Kubikklammern, 64 Reaktionsstichproben')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Ohne -O ausführen')
    start()
    tail()
    implementation()

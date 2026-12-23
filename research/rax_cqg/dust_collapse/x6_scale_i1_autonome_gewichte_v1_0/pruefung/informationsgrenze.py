# SPDX-License-Identifier: Apache-2.0
"""I1.15. Informationsgrenze bei fester Paarregel. Keine Feldtabelle als Eingabe."""
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O oder -OO aufrufen.')
I16 = Path(__file__).resolve().parent.joinpath(*(['ref']*10))
sys.path.insert(0, str(I16))
from quellen import (Q, I, EPS, A, DW, GRENZEN, aufbau15, schalte, diff, spalte)
from ordnung import Z, lo, hi, iteration, Poly, sub, metriken

EX, EY = EPS
D0 = Q(1941)
ALPHA = Q('.0248')
H = Q('1.05e-10')
assert (A, DW, EX, EY) == (Q('1.5e-9'), Q('.01'), Q('2.2e-9'), Q('5.3e-11'))


def mitte(v):
    return (v.l+v.h)/2


def radius(v):
    return (v.h-v.l)/2


def betrag(v):
    return max(-v.l, v.h)


def kontrolle(box, modus, n):
    T, rad, q, f, b, frei, E, t, w, _, status = box
    assert status == 'OK' and len(T) == len(f) == len(frei) == 2*n-17
    m, q2 = metriken(T, rad)
    assert m < Q('.801') and q == q2 < Q('.057')
    s = 2*n-51
    vor = [{i for i, k in E if k == j} for j in range(n)]
    assert vor[16] == {0, 1, 2, 15} and vor[19] == vor[16] | {16}
    assert not (vor[19] & {3, 17, 20, 22})
    assert vor[-1]-set().union(*(vor[j] for j in vor[-1])) == (
        {23} if n == 25 else {11, 13, 23, 24})
    assert all(w[i] == Poly(Q(1, 8)) for i in (0, 1, 2))
    assert all(w[i] == Poly() for i in Z) and w[-1] == Poly(Q(1, 2**20))
    assert [t[i] for i in (0, 1, 2, 15)] == list(map(Poly, [0, 1, 2+Q(1,65536), 3+Q(1,65536)]))
    a, h = GRENZEN[modus]
    j = [schalte(modus, d, s, 0) for d in (a, D0, h)]
    assert all(p[-1] == 2049 for p in j)
    # J2 ist affin in D. In U sind alle Schalterdaten konstant.
    if modus == 'U':
        assert j[0] == j[1] == j[2] == schalte('U', None, s, 0)
    else:
        assert j[0][2] != j[2][2]
        assert (j[1][2]-j[0][2])*(h-a) == (D0-a)*(j[2][2]-j[0][2])
    # Dieselben Uhrwurzeln für 16 und 19 im gesamten Quader.
    for k in (16, 19):
        row = {i: (1,-9,16,-8,0)[min(4, sum(i in vor[j] for j in vor[k]))]
               for i in vor[k]}
        if k == 16:
            row[15] -= Q('1e-11')
        assert hi(sum(c*(t[k]-t[i]) for i,c in row.items()), rad) < Q('-.99')
    return (h-a)/2_000_000


def ableitungen(box, n, rd):
    T, rad, _, _, _, frei, _, _, w, _, _ = box
    idx = [frei.index(n+i) for i in (16,19)]
    jac = [[diff(p, i) for i in range(len(T))] for p in T]
    # Spalten für x, y und y - 0.0248 x. d = D / 10^6.
    return {k: tuple(I(*v) for v in spalte(T, rad, w, idx, j, scale, jac))
            for k, j, scale in [('d', -1, rd), ('a', -2, A), ('W', -3, DW)]}


def punkt(box, modus, D, a, W):
    T, rad, q, _, _, frei, _, _, w, _, _ = box
    l, h = GRENZEN[modus]
    para = {-1:(2*D-l-h)/(h-l), -2:a/A, -3:(W-2049)/DW}
    assert all(abs(z) <= 1 for z in para.values())
    v, err = iteration(T, rad, q, para, steps=24, digits=76)
    assert max(err) < Q('1e-24')
    result = []
    for i in (16, 19):
        j = frei.index(len(w)+i)
        assert w[i].get((j,), 0) == 1 and all(k in ((), (j,), (-1,)) for k in w[i])
        p = sub(w[i], para | dict(enumerate(v)))
        assert set(p) == {()}
        result.append(I(p[()]-err[j], p[()]+err[j]))
    return result


def nachrichten_x(sl, modus, n, rd, bekannt):
    # Ein Empfänger. Ein informierter Sender kennt das stationäre Ziel.
    x_a, x_W = sl['a'][0], sl['W'][0]
    assert x_a.l > Q("12.96") and x_W.l > 0
    assert (n-17)*EX < A*x_a.l <= A*x_a.h < (n-16)*EX
    spanne = A*x_a + (0 if bekannt else DW)*x_W
    if modus == 'U':
        assert sl['d'][0].h < 0
        spanne -= rd*sl['d'][0]
        k = (514,520)[n-25] if bekannt else (528,534)[n-25]
    else:
        k = (9,10)[n-25] if bekannt else 23
    assert (k-1)*EX < spanne.l <= spanne.h < k*EX
    assert spanne.l > Q('1.94e-8')
    if modus == 'U':
        assert spanne.l > Q('1.12e-6')
    return k


def meldung(a, W, steigung_a, steigung_W):
    r = steigung_a*a+steigung_W*(W-2049)
    return int(r > H/2) - int(r < -H/2)


def code(sl, modus, rd):
    # In U die Komponente d weitgehend eliminieren.
    lam = ALPHA
    if modus == 'U':
        lam += mitte(sl['d'][2])/mitte(sl['d'][0])
    assert Q('.02463') < lam < Q('.025')
    f = {k:z+(ALPHA-lam)*x for k,(x,_,z) in sl.items()}
    ca, cw = mitte(f['a']), mitte(f['W'])
    rest = A*radius(f['a']) + DW*radius(f['W'])
    if modus == 'U':
        rest += rd*betrag(f['d'])
    assert rest < Q('2e-14')
    assert A*abs(ca)+DW*abs(cw) < 3*H/2
    assert H/2 + rest + lam*Q('1e-11') + Q('1e-22') < EY
    assert {meldung(a, 2049, ca, cw) for a in (-A, 0, A)} == {-1,0,1}
    return lam, ca, cw


def leser(box, modus, sl, rd):
    lam, ca, cw = code(sl, modus, rd)
    # Probe bei D=1941. Für L,B den bekannten D-Wert verwenden.
    D = sum(GRENZEN[modus])/2 if modus == 'U' else D0
    xc, yc = punkt(box, modus, D, Q(0), Q(2049))
    for a, W in ((-A, 2049+DW), (Q(0), Q(2049)), (A, 2049-DW)):
        x, y = punkt(box, modus, D0, a, W)
        y_hat = mitte(yc)+lam*(mitte(x)-mitte(xc))+H*meldung(a, W, ca, cw)
        assert betrag(y-y_hat) < EY


def faser(box, modus, n, sl, k):
    """Gleiches x wie bei D=1941, a=0, W=2049. k kompensiert die Änderung von a."""
    xa, _, za = sl['a']
    xk, _, zk = sl[k]
    if k == 'd':
        assert modus == 'U' and xk.h < 0
        l, h = GRENZEN[modus]
        raum = min(D0-l,h-D0)/10**6
    else:
        assert k == 'W' and xk.l > 0
        raum = DW
    assert xa.l > 0 and A*xa.h < raum*min(abs(xk.l), abs(xk.h))
    # Der Ausdruck y - alpha*x hat auf der Kurve x=const dieselbe Ableitung wie y.
    steigung = za-zk*xa/xk
    assert Q('-.104') < steigung.l <= steigung.h < Q('-.101')
    if k == 'd':
        assert Q('-.101673') < steigung.l <= steigung.h < Q('-.101072')
    assert -2*A*steigung.h > 4*EY
    x0, y0 = punkt(box, modus, D0, Q(0), Q(2049))
    # Das Intervall für den exakten Kompensationswert wird mit dem
    # Mittelwertsatz nachgeschärft. Die Gleichheit von x folgt analytisch.
    def stelle(a, u):
        d, W = (D0+10**6*u, Q(2049)) if k == 'd' else (D0, 2049+u)
        return punkt(box, modus, d, a, W)
    werte = []
    for a in (-A, A):
        J = I(-raum,raum)
        for _ in range(4 if k == 'd' else 5):
            z = mitte(J)
            x, y = stelle(a, z)
            B = (z-(x-x0)/xk).raster(10**42)
            J = I(max(J.l,B.l),min(J.h,B.h))
        assert radius(J) < (Q('1e-23') if k == 'd' else Q('1e-12')) and -raum < J.l <= J.h < raum
        y_ende = y+sl[k][1]*(J-z)
        assert (y_ende-y0).l <= (steigung*a).h and (y_ende-y0).h >= (steigung*a).l
        u = D0+10**6*J if k == 'd' else 2049+J
        werte.append(y_ende)
        print(modus, n, k, 'a', '-' if a<0 else '+', '| D bzw. W × 10^10', u.ints(10**10),
              '| y × 10^17', y_ende.ints(10**17))
    abstand = werte[0]-werte[1]
    assert abstand.l > Q('3.03e-10')
    if k == 'd':
        p = 30323554 if n == 25 else 30499821
        assert p < 10**17*abstand.l <= 10**17*abstand.h < p+1
    print(modus, n, k, '| x gleich, × 10^17', x0.ints(10**17),
          '| y-Abstand × 10^17', abstand.ints(10**17))
    return abstand


def ungenau(sl, rd):
    # U, a und W bekannt, D verborgen. Zwei x-Ziele im gleichen Fehlerband.
    dx = Q('4.39e-9')
    dydx = sl['d'][1]/sl['d'][0]
    assert dx < 2*EX and -2*rd*sl['d'][0].h > dx
    assert dydx.l > Q('.02463') and dydx.l*dx > 2*EY


def main():
    for modus in 'LBU':
        for n, zusatz in ((25, ()), (26, (11,13))):
            box = aufbau15(modus, 2*n-51, zusatz)
            rd = kontrolle(box, modus, n)
            sl = ableitungen(box, n, rd)
            k1, k2 = (nachrichten_x(sl, modus, n, rd, bekannt) for bekannt in (True,False))
            faser(box, modus, n, sl, 'W')
            if modus == 'U':
                faser(box, modus, n, sl, 'd')
                ungenau(sl, rd)
            leser(box, modus, sl, rd)
            print('PASS', modus, n, '| Nachrichten x/y bei exaktem x fuer y, W bekannt',
                  (k1, 3 if modus == 'U' else 1), 'W verborgen', (k2,3),flush=True)
    print('PASS | 6 Quader, 8 Kurven gleichen x, 16 Endwerte, feste Paarregel.')


if __name__ == '__main__':
    main()

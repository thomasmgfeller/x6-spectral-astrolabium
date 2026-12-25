# SPDX-License-Identifier: Apache-2.0
"""N5 · Numerische Gegenprobe durch Gruppieren nach Elternzahl k.
Quadratische Formel, zentrierte Wirkungsdifferenzen und Sekante aus zwei
stationären Endfällen. Interne Kontrolle. Die strikten Schranken liefert test.py.
"""
from decimal import Decimal as D, localcontext

if not __debug__:
    raise SystemExit("Ohne Optimierung ausführen")


def action(k, x, w, m, g):
    # Beiträge nach Zielzeit zusammengefasst. Zwischen 0 und 3 liegen fünf Orte.
    b, c = (1,-9,16,-8,0)[k:k+2]
    geo = 8-7*k-b-c
    inner = 19+k*x*x+b*(1+x)**2
    second = 19+(1-x)**2-9*k+4*c
    end = 32-9*(2-x)**2+60*k
    return g*geo - ((19+3*20+second)/8 + w*inner + m*end)/2


def stationary(k, m, g):
    b = (1,-9,16,-8)[k]
    x = (-b-D(b*b-(k+b)*(19+b)).sqrt())/(k+b)
    assert 0 < x < 1
    h = D('0.001')
    def dx(z):
        return (action(k,x+h,z,m,g)-action(k,x-h,z,m,g))/(2*h)
    mixed = dx(1)-dx(0)
    w = -dx(0)/mixed
    assert 0 < w < 1 and abs(dx(w)) < D('1e-58')
    dw = (action(k,x,w+h,m,g)-action(k,x,w-h,m,g))/(2*h)
    assert abs(dw) < D('1e-58')
    # Die Wirkung ist affin in w. Die Determinante der inneren
    # Hesse-Matrix ist -mixed², also negativ. Kein lokales Minimum.
    assert abs(mixed*mixed-{1:161,3:119}[k]) < D('1e-58')
    return action(k,x,w,m,g)


with localcontext() as ctx:
    ctx.prec = 72
    for g, bracket in ((1,99539638754),(2,115771876868)):
        def gap(m):
            return stationary(3,m,g)-stationary(1,m,g)
        a, b = D('0.01'), D('0.25')
        p, q = gap(a), gap(b)
        assert p>0>q
        z = a+(b-a)*p/(p-q)
        assert bracket < z*10**12 < bracket+1
        assert abs(gap(z)) < D('1e-58')
        for i in range(1,26):
            m = D(i)/100
            assert (z-m)*gap(m)>0
        print(f'g={g} | m={z:.18f} | 25 Rangvergleiche bestätigt')
    print('PASS N5 | Sattelpunkte k=1,3 | Determinanten -161, -119')

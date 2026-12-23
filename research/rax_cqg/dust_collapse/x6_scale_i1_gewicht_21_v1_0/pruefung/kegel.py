# SPDX-License-Identifier: Apache-2.0
"""I1.14. Die Kegelgleichungen samt den Kindgleichungen lassen w21 lokal frei."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O ausführen.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'/'lauf'))
from probe import lauf, struktur, QUELLEN, H


def paar(a, b, c, d, y, z):
    det = a*d-b*c
    assert det
    return (d*y-b*z)/det, (a*z-c*y)/det


def pruefe(n, modus, netz):
    # Die I1.13-Felder dienen ausschliesslich als Vergleichspunkt.
    t, w, P, soll, R, F, _ = lauf(modus, n, Q(1941), Q(0), Q(2049), Q(1,3), netz)
    _, _, kinder, c = netz
    enden = (n-1, n)
    m = len(kinder)
    assert P[21] == {0,1,2,15,16,17,19,20,22}
    assert 18 not in P[21] and 21 not in P[18]
    assert 1 <= m == n-24 <= 2
    b, h = (-9,16) if m == 1 else (16,-8)
    assert all((c[21,j], c[19,j], c[22,j]) == (b,h,h) for j in enden)
    assert all((c[21,j], c[19,j], c[22,j]) == (1,-9,-9) for j in kinder)
    assert all(w[j] == H/2 for j in enden)
    assert max(map(abs, R.values())) < Q('6.91e-21')
    assert max(map(abs, F.values())) < Q('1.8e-27')

    def G(j):
        return sum(c[i,j]*(t[j]-t[i]) for i in P[j])

    (u,g), = {(t[j],G(j)) for j in kinder}
    M = m*(u-t[21])+b*g
    # Vorhersage aus der Interpolation an 18, unabhängig vom direkten Zeilentest.
    theta = (t[18]-t[19])/(t[22]-t[19])
    lam = Q('1e-11') - Q(89,8)*theta
    B = t[21]-t[18]+theta*Q(19969,256)*(t[21]-t[22])+2*lam*(t[21]-t[15])
    D = -9*m*(u-t[18])-m*lam*(u-t[15])+h*g
    steigung = -(B*M+D*G(21))/M
    assert 0 < theta < 1 and Q('6.40') < steigung < Q('6.42')

    for xi in (Q('-1e-7'), Q('1e-7')):
        T, W = t.copy(), w.copy()

        def sprung(i):
            # Änderung der Ausgänge einer Zeile mit unveränderter eigener Uhr.
            assert T[i] == t[i]
            return sum(a*(W[j]*(T[j]-t[i])-w[j]*(t[j]-t[i]))
                       for (k,j),a in c.items() if k == i)

        W[21] += xi
        dr = G(21)*xi/M
        for j in kinder:
            W[j] += dr
        for j in enden:
            T[j] += dr*g/H
        T[7] += sprung(15)/(8*w[7])
        dw, dX = paar(8*t[17], -8, 8*t[20], -8, -sprung(17), -sprung(20))
        W[8] += dw
        T[8] = (w[8]*t[8]+dX)/W[8]
        dw9, dw10 = paar(16*(t[9]-t[19]), -8*(t[10]-t[19]),
                         16*(t[9]-t[22]), -8*(t[10]-t[22]),
                         -sprung(19), -sprung(22))
        W[9] += dw9
        W[10] += dw10
        W[11] += sprung(2)/(8*(t[11]-t[2]))

        assert all((T[j],W[j]) == (t[j],w[j]) for j in P[21])
        assert T[21] == t[21] and W[21]-w[21] == xi
        assert all(W[i] == 0 if i in QUELLEN else 0 < W[i] < 1 for i in T)
        assert all(T[i] < T[j] for j in P for i in P[j])
        # Direkt alle F und die J-Reste des Teilsystems neu aufbauen.
        for j in F:
            assert 19 + sum(c[i,j]*(T[j]-T[i])**2 for i in P[j]) == F[j]
        for i in P[21] | {21,18} | kinder:
            assert T[i] == t[i]
            aus = sum(a*W[j]*(T[j]-T[i]) for (k,j),a in c.items() if k == i)
            ein = sum(c[k,i]*W[i]*(T[i]-T[k]) for k in P[i])
            sprung_rest = aus-ein-soll.get(i,0)-R[i]
            assert sprung_rest == (steigung*xi if i == 18 else 0)
    print(f'{modus} N{n} | zwei Eingriffe, Reste im Kegel und an den Kindern unverändert, '
          f'⌊10⁶ ΔR18/Δw21⌋ = {steigung*10**6//1}')


if __name__ == '__main__':
    for n in (25,26):
        netz = struktur(n)
        for modus in 'LBU':
            pruefe(n, modus, netz)
    print('PASS | 6 Vergleichspunkte, 12 Eingriffe. Mehrdeutigkeit nur im Teilsystem.')

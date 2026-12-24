# SPDX-License-Identifier: Apache-2.0
"""I1.22. Exakte Identitäten zur Randlast und zu linearen Federübertragern."""
from fractions import Fraction as Q


def faltung(a, b):
    """Koeffizienten nach aufsteigenden Potenzen."""
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return tuple(c)


def wirkung():
    w = Q(1, 8)
    E = B = w/2
    # Nach Multiplikation mit der Dauer. Lagrange-Bahn bei fester Form.
    # S_neu = E*(1/tau-tau)/2 - B*tau, S_alt = -w*tau**2/2.
    d = (E/2, 0, -E/2-B, w/2)
    assert d == faltung((1, -2, 1), (w/4, w/2))
    assert -B == -w/2 and (E+B, -E-B) == (w, -w)
    assert -B/w == -Q(1, 2)  # explizite Ableitung des Ruheterms nach w
    # Konstanter Abzug C auf der Energiespanne [L,H].
    for L, H in ((0, E), (E, E), (E, 3*E)):
        C = (H+L)/2
        assert H-C == C-L == (H-L)/2
    # E*(1+rho)^2 - E*(1-rho)^2, Koeffizienten in rho
    a, b = faltung((1, 1), (1, 1)), faltung((1, -1), (1, -1))
    assert tuple(E*(x-y)/2 for x, y in zip(a, b)) == (0, 2*E, 0)
    print('Ersatz 01 | E = B = 1/16 | Wert -1/16 | Randlasten +1/8, -1/8')
    print('Wirkungsdifferenz | 4 tau (S_neu - S_alt)/w = (tau-1)^2 (2 tau+1)')
    print('Abzug mit Leerlauf | Minimax bei E = 1/16 | Rest 1/32')


def mal(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                 for row in a)


def komb(s, a, t, b):
    return tuple(tuple(s*x+t*y for x, y in zip(u, v)) for u, v in zip(a, b))


def modentests():
    I = ((1, 0), (0, 1))
    P = ((0, 1), (1, 0))
    O = ((0, 0), (0, 0))
    A = komb(Q(1, 2), I, Q(1, 2), P)  # symmetrisch
    B = komb(Q(1, 2), I, -Q(1, 2), P)  # antisymmetrisch
    assert mal(A, A) == A and mal(B, B) == B
    assert mal(A, B) == mal(B, A) == O and komb(1, A, 1, B) == I
    for m, n, s in ((2, 3, 1), (1, 2, -1)):
        # Frequenzen in pi/tau. Bei ganzzahligen m,n ist der Sinus exakt null.
        V = komb(m*m, A, n*n, B)
        assert mal(V, A) == komb(m*m, A, 0, O)
        assert mal(V, B) == komb(n*n, B, 0, O)
        assert V[0][1] < 0 and m > 0 and n > 0
        C = komb((-1)**m, A, (-1)**n, B)
        assert C == komb(s, P, 0, O)
        assert mal(C, C) == I and mal(mal(C, V), C) == V
        # Kleinste gerade und ungerade Modenzahl laut Grundmodenbeweis.
        lo = 2 if s == 1 else 1
        even = lo + lo % 2
        odd = lo + 1 - lo % 2
        assert (m, n) == tuple(sorted((even, odd)))
        # Für alle k>=0 ist (j+2k)^2-j^2 ein Polynom mit Koeffizienten >=0.
        for j in (even, odd):
            assert faltung((j, 2), (j, 2)) == (j*j, 4*j, 4)
        c = Q(even*even+odd*odd, 4)
        assert V[0][0]/2 == c
        yield s, c


def arctan(d):
    # Einschluss für arctan(1/d) durch aufeinanderfolgende Partialsummen.
    t = sum(Q((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(12))
    return t, t+Q(1, 25*d**25)


def kreiszahl():
    # (5+i)^4*(239-i) liegt im ersten Quadranten auf der Winkelhalbierenden.
    x, y = 1, 0
    for a, b in [(5, 1)]*4 + [(239, -1)]:
        x, y = x*a-y*b, x*b+y*a
    assert x == y and x > 0
    l, u = arctan(5)
    v, w = arctan(239)
    p, q = 16*l-4*w, 16*u-4*v
    assert 3 < p < q < 4
    return p, q


def alphabet():
    # Vorausgesetzt wird die in I1.21 bewiesene Zahl, keine erneute Zertifizierung.
    K = 510554
    bits = (K-1).bit_length()
    assert bits == 19 and 2**(bits-1) < K <= 2**bits
    assert 2*K-2**bits == 496820  # Untergrenze für Wörter mit Partner je Achse
    p, q = kreiszahl()
    for s, c in modentests():
        # E/(r^2/tau^2) > bits*c*pi^2, E = 1/16 beim Ersatz.
        k0, k1 = bits*c*p*p, bits*c*q*q
        unit = Q(1, 16)
        if s == 1:
            lo, hi = Q('609.448071'), Q('609.448072')
            a, b = Q('.01012678'), Q('.01012679')
        else:
            lo, hi = Q('234.403104'), Q('234.403105')
            a, b = Q('.01632895'), Q('.01632896')
        assert lo < k0 < k1 < hi
        assert 0 < a < b and k1*a*a < unit < k0*b*b
        print(f'Lineare Übertragung {s:+d} | {bits} Zeichen | '
              f'Grenzfaktor {bits*c} pi^2 | Amplitude bei E=1/16, tau=1 in '
              f'({int(a*10**8)},{int(b*10**8)})/10^8')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Ohne Optimierung starten.')
    wirkung()
    alphabet()

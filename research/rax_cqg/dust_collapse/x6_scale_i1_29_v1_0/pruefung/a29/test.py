# SPDX-License-Identifier: Apache-2.0
"""I1.29 · Rationale Prüfung der Energiebilanz, Reichweite und Rückwirkung."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import importlib.util
import sys

if not __debug__:
    raise SystemExit("Ohne Optimierung starten")

ref = Path(__file__).resolve().parents[1] / 'ref'
sys.path[:0] = [str(ref/'ref'/'ref'/'bestand22'), str(ref/'ref'/'ref'/'ref')]
import kanal as K
import bestand as old

spec = importlib.util.spec_from_file_location('code26', ref/'a26'/'test.py')
codec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(codec)

U = Q(1, 8)
S = K.S
L = 1 + Q(32, S)
B = 1 + L
R1 = U*(L-1)
eps = Q('1e-18')
h = U/(S+1)
eta = h*eps
tol = h*Q('1e-11')
stock = Q('.020831257942')
assert B == old.B and S == old.S == 2**21
assert R1 == Q(1, 524288) == codec.R.R
assert codec.R.W == U and codec.R.L == L


def balance(a3):
    # Nur die erforderliche Abgabe. Die Quelle dieses Betrags bleibt offen.
    t3 = Q(19, 6) + (a3+1-Q(19, 6)-(9-B)/8)/(S+1)
    return U*(t3-B)-U


def value(c, x, v):
    return sum(a*x**i*v**j for (i, j), a in c.items())


def direction(c, dim):
    key = (1, 0) if dim == 0 else (0, 1)
    # Uniform auf [-1,1]^2 durch Koeffizientensumme.
    rest = sum(ij[dim]*abs(a) for ij, a in c.items() if ij != key)
    assert abs(c[key]) > rest
    return 1 if c[key] > 0 else -1


def budget():
    for s in (-1, 1):
        old.zweig(s)
    cm, cp = ({ij: Q(a, K.N) for ij, a in K.C[s].items()} for s in (-1, 1))
    gap = {ij: cm.get(ij, 0)-cp.get(ij, 0) for ij in set(cm) | set(cp)}
    for c, signs in [(cm, (-1, 1)), (cp, (-1, 1)), (gap, (1, -1))]:
        assert tuple(direction(c, i) for i in (0, 1)) == signs
    lo = balance(value(cp, 1, -1))
    hi = balance(value(cm, -1, 1))
    assert balance(value(cp, -1, 1)) + eta < balance(value(cm, 1, -1)) - eta
    assert Q('.020831252179') < lo-eta-tol < hi+eta+tol < stock
    assert Q('.020829') < lo-eta-R1 < hi+eta-R1 < Q('.020830')
    # Exakte Unter- und Obergrenzen für den jeweils besten Worst-Case-Fehler.
    constant = (hi-lo)/2
    informed = h*value(gap, 1, -1)/2
    smallest = h*value(gap, -1, 1)/2
    assert Q('2.88095790981345e-9') < constant-eta < constant+eta < Q('2.88095790981346e-9')
    assert Q('2.42927711732709e-9') < informed-eta < informed+eta < Q('2.42927711732710e-9')
    assert Q('2.42359e-9') < smallest-eta < informed-eta
    assert eta < Q('5.961e-26') and tol < Q('5.961e-19')
    # Kritischer Fall ohne Wahlwissen und 44-Bit-Abgabe nach der Wahl.
    # Die Intervallbeweise sind unabhängig vom nachstehenden Kontrollgitter.
    assert codec.step+eps < Q('1e-11') and codec.n*codec.m <= 2**44
    assert codec.strip > 0 and codec.radius > 0
    assert codec.radius <= codec.n*codec.step
    assert codec.strip+abs(codec.ratio)*codec.step <= codec.m*codec.step
    count = 0
    for i, j in product(range(-5, 6), repeat=2):
        x, v = Q(i, 5), Q(j, 5)
        msg = K.sende0(Q('1941.875')+Q('.875')*x, K.A*v)
        code = codec.send44(x, v)
        assert 0 <= code < 2**44
        estimates = codec.get44(code)
        rm, rp = (balance(value(c, x, v)) for c in (cm, cp))
        assert smallest <= (rm-rp)/2 <= informed
        for s, c in [(-1, cm), (1, cp)]:
            a3, t3, err = K.vorhersage3(K.schalter2(msg, s))
            required = balance(a3)
            assert err == eps and a3 == value(c, x, v)
            assert required == U*(t3-B)-U == R1+U*(t3-B-L)
            assert abs(required-(hi+lo)/2) <= constant
            assert abs(required-(rm+rp)/2) <= informed
            chosen = balance(estimates[s])
            assert abs(chosen-required)+eta < tol
            assert 0 < R1 < chosen < stock
            assert U+stock == U*L+stock-R1 == (U+chosen)+(stock-chosen)
            count += 1
    print('PASS | 6 Ableitungsschranken | 0.020831252179 < R < 0.020831257942')
    print('PASS | Fehler vor Wahl, konstant oder mit D,a (gerundet) | 2.88095791e-9 | 2.42927712e-9')
    print('PASS |', count, 'Abgaben nach Wahl, 44 Bit | Fehler < 5.961e-19 | Rest separat')


def variations():
    # Erst variieren, dann die nominalen Zeiten einsetzen. Keine spätere Uhr in p.
    t = list(map(old.var, range(4)))
    u, w, b, p, f = map(old.var, (101, 102, 103, 400, 401))
    A, Y, T = [y-x for x, y in zip(t, t[1:])]
    a = (A, Y, T)
    m = (u, w, b)
    d = (1, L, p)
    half = Q(1, 2)
    square = old.quadrat
    base = -half*sum(g*square(z) for g, z in zip(m, a))
    opened = sum(g*(half*square(q)-z*q) for g, z, q in zip(m, a, d))
    diff = opened-base
    assert diff == half*sum(g*square(z-q) for g, z, q in zip(m, a, d))
    r1, r2, total = w*L-u, b*p-w*L, b*p-u
    assert r1+r2 == total
    nom = {0: 0, 1: 1, 2: B, 3: B+p}
    ids = [0, 1, 2, 3, 101, 102, 103, 400]
    def grad(poly, keys=ids):
        return [poly.d(i).setze(nom) for i in keys]
    assert not diff.setze(nom) and not any(grad(diff))
    assert grad(base)[:4] == [u, r1, r2, -b*p]
    # Eine durchgehend passive Kette mit H=u und ohne weitere Uhrbeiträge.
    passive = -u*(A+Y+T)
    assert grad(passive-base)[:4] == [old.P(), -r1, -r2, total]
    # Kapazität f bleibt als unabhängige Eingangsgrösse erhalten.
    stored = f*A+(f-r1)*Y+(f-total)*T
    closed = diff-stored
    assert closed.setze(nom) == -(f+(f-r1)*L+(f-total)*p)
    assert grad(closed) == [f, -r1, -r2, total-f, -L-p, old.P(L*L), p*p, b*p]
    assert not sum(grad(closed)[:4])
    # Vollständige Entleerung ist ein anderer Variationsvertrag.
    full = closed.setze({401: total})
    loss = total+r2*L
    assert full == diff-total*A-r2*Y
    assert full.setze(nom) == -loss
    assert grad(full) == [total, -r1, -r2, old.P(), old.P(1), old.P(L*L), -p*B, -b*B]
    # Einsetzen der erst später realisierten Dauer VOR der Variation.
    wrong = full.setze({400: T})
    assert grad(wrong)[:4] == [total, -r1, -r2+b*B, -b*B]
    # Euler-Bedingungen für eine Reparatur durch reine Paaränderung.
    assert -sum(t[i]*full.d(i) for i in range(4)).setze(nom) == loss
    assert -sum(old.var(i)*full.d(i) for i in (101, 102, 103)).setze(nom) == loss
    # Randsumme plus quadratische Korrektur als algebraische Gegenkontrolle.
    k2 = half*(total*square(A)+r2*square(Y)*(1/L))
    assert (full+k2).setze(nom) == -half*loss
    assert not any(grad(full+k2)[:4])
    fixed = full+k2+half*loss
    assert not fixed.setze(nom) and not any(grad(fixed))
    assert fixed.d(0).d(0).setze(nom) == u+total
    print('PASS | symbolische Wirkungen | 4 Uhren, 3 Gewichte, 1 Profilparameter')
    print('PASS | 2 Reservegesetze, Zukunftsprobe, homogene Korrektur und Gegenkontrolle')


if __name__ == '__main__':
    budget()
    variations()
    print('I1.29 | Bilanz bedingt | Bezugsquelle und autonome Mechanik offen | P3 HOLD')

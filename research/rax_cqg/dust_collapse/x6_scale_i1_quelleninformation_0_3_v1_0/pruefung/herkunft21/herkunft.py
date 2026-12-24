# SPDX-License-Identifier: Apache-2.0
"""I1.21 · Präparation, Ordnungen und Übermittlung im Vorwärtslauf I1.6."""
from itertools import permutations
from pathlib import Path
from runpy import run_path
import json
import sys

if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")

R = Path(__file__).resolve().parent.parent / 'ref'
sys.path.insert(0, str(R / 'lokal20'))
from fest import Q, S, Poly, sym, schalte, system
from frueh import regel
import wachstum as lauf

I16 = R.joinpath(*(['ref'] * 15))
I14 = I16 / 'ref' / 'ref'
ALT = I14 / 'old' / 'i13'
assert Path(lauf.__file__) == I16 / 'wachstum.py'
assert Path(sys.modules[schalte.__module__].__file__) == I14 / 'schalter.py'
modell, _ = json.loads((ALT / 'Modell.json').read_bytes())
kern = run_path(str(ALT / 'lokal.py'))['kern']
DC, DS, A = map(Q, ('1941.875', '.875', '1.5e-9'))
T = (Q(0), Q(1), 2 + Q(32, S))


def soll(D, s):
    mu = Q('.3585245') + Q('.00635995') * (D - 1941)
    g = Q('.0298695') + Q('.00004045') * (D - 1941)
    return Q('-.187'), Q('3.465'), mu+s*g, mu-s*g, Q('.001')-g*g, Q(2049)


def stamm(s):
    # Poly-Identitäten auf der gesamten Box und bei noch freier Uhr von 3.
    D, a = DC + DS*sym(-1), A*sym(-2)
    e, c, _, t, w, *_ = system(s, soll(D,s)[:3], D, a, Q(2049), -3+sym(35+s))
    assert e == (24 if s < 0 else 25)
    assert all(t[i] == Poly(T[i]) and w[i] == Poly(Q(1,8)) for i in range(3))
    assert S == lauf.S == 2**21 and set(lauf.TAU) == {15,17,20,22}
    p = {i: 2*S*(t[i]-tau) for i,tau in lauf.TAU.items()}
    assert p[15] == Poly() and p[22] == -a and p[17]+p[20] == a
    assert 10**17*(p[20]-p[17]) == D
    # Die Schlüssel in c enthalten auch vergleichbare Paare mit Kopplung null.
    alt = {tuple(ij) for ij in modell[str(e+1)]['E'] if ij[1] < e}
    assert alt == {ij for ij in c if ij[1] < e}
    assert all(i < e for i,j in c)
    past = {j: {i for i,k in c if k == j} for j in range(e)}
    assert past[3] == past[15] == {0,1,2}
    assert past[2] == {0,1} and past[17] == past[20] == {0}
    assert past[22] == {0,1,17,20}
    for j, eltern in lauf.STAMM.items():
        assert set(eltern) == past[j] - set().union(*(past[i] for i in past[j]))
    # Vollständige Aufzählung im Ideal. Häufigkeiten sind keine Wahrscheinlichkeiten.
    ideal = (0,1,2,3,17,20,22)
    folgen = [f for f in permutations(ideal)
              if all(past[j] <= set(f[:k]) for k,j in enumerate(f))]
    assert len(folgen) == 38
    assert sum(f.index(3) < min(f.index(17), f.index(20)) for f in folgen) == 2
    assert sum(f.index(22) < f.index(3) for f in folgen) == 18
    return past


def laeufe(s, past):
    for D in (DC-DS, DC, DC+DS):
        schalter = schalte('L', D, s, 0)
        alt = kern('L', D/10**6)[(1+s)//2]
        assert schalter == soll(D,s)
        assert schalter[2:5] == (alt.nach3, alt.nach15, alt.rest)
        differenz = Q('.00635995') + s*Q('.00004045')
        assert differenz > 0 and 1941+(alt.nach3-soll(Q(1941),s)[2])/differenz == D
        for a in (-A, Q(), A):
            info = ('L', D, a, s, Q(2049))
            for seed in (69, 0):
                reihe, feld, kanal = lauf.wachse(*info, seed=seed)
                assert all(reihe[j] == v for j,v in past.items())
                f = list(reihe)
                if seed == 69:
                    assert f.index(3) < min(f.index(17),f.index(20))
                else:
                    assert f.index(22) < f.index(3)
                assert all(feld[i] == (T[i],Q(1,8)) for i in range(3))
                assert kanal[0] == kanal[1] == info[:3]
                assert kanal[2][3] == kanal[3] == info
                assert kanal[2][15] == kanal[15] == lauf.vorbereiten(info)
                assert lauf.uhren(feld[17][0],feld[20][0]) == (D,a)
                assert 2*S*(lauf.TAU[22]-feld[22][0]) == a
                # Ab hier nur die Meldung an 3 und die vorab vereinbarten Regeln.
                m,d,b,r,W = kanal[2][3]
                j = schalte(m,d,r,0)[2]
                assert W == 2049 and regel(r,j,b) == regel(s,alt.nach3,a)


if __name__ == '__main__':
    assert soll(DC+DS,-1)[2] < soll(DC-DS,1)[2]
    for s in (-1, 1):
        laeufe(s, stamm(s))
        print('PASS', 'N25' if s < 0 else 'N26',
              '| Stamm und Quellen | 38 Ordnungsfolgen im Ideal | 18 Vorwärtsläufe')

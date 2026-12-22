# SPDX-License-Identifier: Apache-2.0
"""I1.13. Welche Fehler bleiben bei zwei Endsummen oder sieben Ortskonten unbemerkt?"""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit('Ohne -O ausführen.')
REF = Path(__file__).resolve().parents[1]/'ref'
sys.path.insert(0, str(REF/'ref'/'ref'/'ref'/'ref'))
from einzel import spalten, Z
from starre import alt
from entscheidung import FEST
from wachstum import wachse

U = (0, 1, 2, 15, 3, 16, 19)
V = (4, 18, 11, 23, 13, 8, 9)
C = (
    (-8,  0,  0,  0,  0,  0, 0),
    (16, -8,  0,  0,  0,  0, 0),
    (-9, 16, -8,  0,  0,  0, 0),
    ( 0, -9,  0, -8,  0,  0, 0),
    ( 1,  0, 16, -8, -8,  0, 0),
    ( 0,  1-Q('1e-11'), 0, 16, 0, -8, 0),
    ( 0,  0,  0, -9,  0, -9, 16),
)

def pruefe(n):
    E = alt(n)
    c = spalten(n, E)
    for ij, a in FEST.items():
        c[ij] += a
    assert all(i in U for i,j in E if j in U)
    assert not set((*V, 12)).intersection((*U, *Z, 7, n-1))
    assert tuple(tuple(c.get((i,j), 0) for j in V) for i in U) == C
    assert all(C[k][k] == (-8 if k < 6 else 16) and not any(C[k][k+1:]) for k in range(7))
    assert {(i,j) for i,j in zip(U,V)} <= E
    assert {i:v for (i,j),v in c.items() if j == 12 and v} == {4:-9, 5:-9, 6:1, 11:1}
    for m in 'LBU':
        past, felder, _ = wachse(m, 1941, 0, 2*n-51, 2049)
        for a in (past, felder):
            a[n-1] = a.pop('T')
        assert {(i,j) for j in past for i in past[j]} == E
        # Unabhängiger Nachbau aus den Vorgängermengen einschliesslich der Schichtkorrekturen.
        assert all(v == (1,-9,16,-8,0)[min(4, sum(i in past[k] for k in past[j]))]
                   + FEST.get((i,j), 0) for (i,j),v in c.items())
        t, w = zip(*(felder[i] for i in range(n)))
        assert all(t[i] < t[j] for i,j in E)
        assert all(0 < w[j] < 1 for j in (*V, 12))
        assert len({t[i] for i in U[:3]}) == 3  # 1 und jedes normierte quadratische g unabhängig

        def fluesse(gewichte):
            return {(i,j): a*(t[j]-t[i])*gewichte[j] for (i,j),a in c.items()}

        # Vier linear unabhängige Fehler mit exakt null Momenten für jedes quadratische g.
        f = fluesse(w)
        for x in U[3:]:
            gruppe = (*U[:3], x)
            b = dict.fromkeys(U, Q(0))
            for i in gruppe:
                b[i] = Q(1)
                for j in gruppe:
                    if i != j:
                        b[i] /= t[i]-t[j]
            delta = {}
            for i,j in zip(U,V):
                s = sum(c.get((i,k),0)*(t[k]-t[i])*dw for k,dw in delta.items())
                delta[j] = (b[i]-s)/(c[i,j]*(t[j]-t[i]))
            eta = min(min(w[j],1-w[j])/(2*abs(v)) for j,v in delta.items() if v)
            neu = [v+eta*delta.get(j,0) for j,v in enumerate(w)]
            assert all(0 < neu[j] < 1 for j in V)
            f1 = fluesse(neu)
            a = {i:sum(f1[i,j]-f[i,j] for j in range(n) if (i,j) in E) for i in U}
            assert a[x] and all(a[i] == eta*b[i] for i in U)
            assert all(sum(a[i]*t[i]**k for i in U) == 0 for k in (0,1,2))

        neu = list(w)
        eps = (1-w[12])/2
        neu[12] += eps
        assert w[12] < neu[12] < 1
        f2 = fluesse(neu)
        assert all(f2[i,j] == f[i,j] for i,j in E if i in U or j in U)
        sprung = sum((int(i==6)-int(j==6))*(f2[i,j]-f[i,j]) for i,j in E)
        assert sprung == eps*(t[12]-t[6]) > 0
    print('N%d | Rang 7, Projektion 2, Kerndimension 5. L/B/U je 4 Momentproben und w12 bestanden.' % n)

if __name__ == '__main__':
    for n in (25,26):
        pruefe(n)
    print('PASS | 24 unsichtbare Momentfehler, 6 Tests mit unveränderten U-Konten.')

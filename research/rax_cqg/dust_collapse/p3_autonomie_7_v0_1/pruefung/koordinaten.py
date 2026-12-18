# SPDX-License-Identifier: Apache-2.0
"""Vorgänger von 16 und 19, zusätzliche lokale Koordinaten.

Erweiterung des Prüfers dirichlet.py aus X6 · Autonomie 6.

Verwendet die Quelldateien von „Die Anfangsreaktionen von N25 und N26
sind getrennt“, speziell Modell.json, Anker.json, modell.py, intervalle.py
und anker.py. Die Prüfung ist rein lokal. Die Matrixvorschläge werden mit
rationalen Schranken verifiziert. Die Ausgabe rundet obere Grenzen auf.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise RuntimeError('Ohne Optimierung ausführen')
if len(sys.argv) > 2:
    raise SystemExit("Aufruf: python3 -B koordinaten.py [Ordner_mit_anker.py]")
quelle = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else Path(__file__).resolve().parent
sys.path.insert(0, str(quelle))
from anker import matrix, dot, check
from modell import graph, model, target, S, Z

def oben(q, stellen=12):
    """Dezimaler oberer Einschluss für q >= 0."""
    assert q >= 0
    D = 10**stellen
    z = -(-q*D // 1)
    return str(z//D) + '.' + str(z%D).zfill(stellen)

def test(record):
    n = record['N']
    T = n-1
    src, c, o = graph(n)
    assert src[16] == {0,1,2,15}
    assert src[19] == src[16]|{16}
    for i,j in ((0,1),(1,2),(2,15),(15,16),(16,19)):
        assert i in src[j]
    for i in (3,17,18,20,22):
        for j in (16,19):
            if (i,j)==(18,16):
                assert j in src[i]
            else:
                assert i not in src[j] and j not in src[i]
    assert c[16] == {0:-8,1:16,2:-9,15:1-Q(1,10**11)}
    assert c[19] == {1:-8,2:16,15:-9,16:1}
    for g in ('H','G'):
        for k,v in target[g].items():
            assert Q(v[0]) == 3+Q(int(k),S)
    assert src[21] == {0,1,2,15,16,17,19,20,22}
    r = Q(1,10**28)
    p = dict(zip(Z,[Q(0),Q(-1,10**14),Q(1,10**14),Q(0)],strict=True))
    x = {0:Q(0),1:Q(1),2:2+Q(32,S),n+T:Q(1,2**20)}
    for i in (0,1,2,3,7,*Z):
        x[n+i]=Q(model[str(n)]['fixed'][str(n+i)])
    for j,t in zip(Z,target['H']['32'],strict=True):
        x[j]=Q(t)+(p[j]+sum(p.values()))/S
    free = [i for i in range(2*n) if i not in x]
    assert free == record['variables']
    x.update({i:Q(v,10**72) for i,v in zip(free,record['center72'],strict=True)})
    assert min(x[j]-x[i]-2*r for j in src for i in src[j]) > Q('.09')
    assert min(min(x[n+j],1-x[n+j])-r for j in range(n) if j not in Z) > Q('9e-8')
    assert all(x[n+j] == 0 for j in Z)
    assert {i for i in src[21] if i+n in free} == {16,19}

    F = [4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    J = [i for i in range(3,n) if i not in (8,9,10,T)]
    basic = ['f'+str(i) for i in F]+['j'+str(i) for i in J]
    assert len(basic)+3 == len(free)
    rows, H = {}, {}
    for i in range(n):
        f, j = 'f'+str(i), 'j'+str(i)
        rows[f]=[Q(0)]*len(free)
        rows[j]=[Q(0)]*len(free)
        H[f]=8*sum(map(abs,c[i].values()))
        H[j]=4*(sum(map(abs,c[i].values()))+sum(map(abs,o[i].values())))
    for i in free:
        name='t'+str(i) if i<n else 'w'+str(i-n)
        rows[name]=[Q(k==i) for k in free]
        H[name]=Q(0)
    for j in range(n):
        for i,h in c[j].items():
            d=x[j]-x[i]
            for a,u in enumerate(free):
                dt=(j==u)-(i==u)
                rows['f'+str(j)][a]+=2*h*d*dt
                z=h*(x[n+j]*dt + (u==n+j)*d)
                rows['j'+str(i)][a]+=z
                rows['j'+str(j)][a]-=z
    for j,t in [(3,Q(19,6)),(7,Q(7))]:
        rows['j'+str(j)][free.index(j)]-=S

    # Umkehrsatz auf der Lösungsmenge E=0. Am zertifizierten Anker
    # gilt: (w16,w19,Ji), (w16,Ji,Jj), (w19,Ji,Jj) und das J-Tripel
    # sind lokale Koordinaten. Hier wird nur der Rang geprüft.
    triple = [('j0','j1','j2')]
    triple += [('w16','w19',f'j{i}') for i in range(3)]
    triple += [(w,f'j{i}',f'j{j}') for w in ('w16','w19') for i in range(3) for j in range(i+1,3)]
    for extras in triple:
        labels = basic + list(extras)
        A = [rows[k] for k in labels]
        h = [H[k] for k in labels]
        B = matrix(A)
        columns = list(zip(*A,strict=True))
        q = max(sum(abs(int(i==j)-dot(v,col)) for j,col in enumerate(columns))
                + r*dot(list(map(abs,v)),h) for i,v in enumerate(B))
        assert q < Q('0.00616')
        print(n, ','.join(extras), 'q <=', oben(q))

if __name__=='__main__':
    check()
    for record in json.loads((quelle/'Anker.json').read_bytes()):
        test(record)
    print('PASS | Vorgängermengen, Sollzeit 15 und 20 Prüfungen auf reguläre Jacobi-Matrizen.')


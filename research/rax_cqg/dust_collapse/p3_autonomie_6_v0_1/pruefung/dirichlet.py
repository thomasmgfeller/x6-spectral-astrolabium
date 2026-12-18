# SPDX-License-Identifier: Apache-2.0
"""Lokale Koordinaten bei festen Anfangszeiten und offenem Ausgang.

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
    raise SystemExit("Aufruf: python3 -B dirichlet.py [Ordner_mit_anker.py]")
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
    assert src[21] == {0,1,2,15,16,17,19,20,22}
    r = Q(1,10**28)
    p = dict(zip(Z,[Q(0),Q(-1,10**14),Q(1,10**14),Q(0)],strict=True))
    j0 = list(map(Q,record['J']))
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
    rows, H, residual = {}, {}, {}
    for i in range(n):
        f, j = 'f'+str(i), 'j'+str(i)
        rows[f]=[Q(0)]*len(free)
        rows[j]=[Q(0)]*len(free)
        H[f]=8*sum(map(abs,c[i].values()))
        H[j]=4*(sum(map(abs,c[i].values()))+sum(map(abs,o[i].values())))
        residual[f]=Q(19)
        residual[j]=-(j0[i] if i<3 else p.get(i,Q(0)))
    for i in free:
        name='t'+str(i) if i<n else 'w'+str(i-n)
        rows[name]=[Q(k==i) for k in free]
        H[name]=Q(0)
        residual[name]=Q(0) # exakt der gespeicherte rationale Mittelpunkt als Sollwert
    for j in range(n):
        for i,h in c[j].items():
            d=x[j]-x[i]
            residual['f'+str(j)] += h*d*d
            residual['j'+str(i)] += h*d*x[n+j]
            residual['j'+str(j)] -= h*d*x[n+j]
            for a,u in enumerate(free):
                dt=(j==u)-(i==u)
                rows['f'+str(j)][a]+=2*h*d*dt
                z=h*(x[n+j]*dt + (u==n+j)*d)
                rows['j'+str(i)][a]+=z
                rows['j'+str(j)][a]-=z
    for j,t in [(3,Q(19,6)),(7,Q(7))]:
        rows['j'+str(j)][free.index(j)]-=S
        residual['j'+str(j)]-=S*(x[j]-t)  # W = 2048

    # R ist die Liste der Basisgleichungen. Wähle drei weitere Koordinaten.
    # Für jedes Tripel folgt die Invertierbarkeit von D(R,Tripel) im ganzen Würfel.
    # Für (w16,w19,Ji) folgt ausserdem die Fortsetzbarkeit aller angegebenen Ji.
    for extras in [('j0','j1','j2'),('w16','w19','j0'),('w16','w19','j1'),
                   ('w16','w19','j2'),('t8','t9','t10'),('w8','w9','w10'),('w16','w19','t3')]:
        labels = basic + list(extras)
        A = [rows[k] for k in labels]
        h = [H[k] for k in labels]
        f = [residual[k] for k in labels]
        B = matrix(A)
        columns = list(zip(*A,strict=True))
        q = max(sum(abs(int(i==j)-dot(v,col)) for j,col in enumerate(columns))
                + r*dot(list(map(abs,v)),h) for i,v in enumerate(B))
        assert q < Q('0.0002')
        # Nur die letzte rechte Seite darf um rho variieren.
        rho = Q('1e-30') if extras[:2]==('w16','w19') and extras[2].startswith('j') else Q(0)
        e = max(abs(dot(v,f))+rho*abs(v[-1]) for v in B)
        assert e + q*r < r
        if rho:
            assert q < Q('0.000024') and e/r < Q('0.12')
        print(n, ','.join(extras), 'q <=', oben(q), 'e/r <=', oben(e/r), 'rho =', str(rho))

if __name__=='__main__':
    check()
    for record in json.loads((quelle/'Anker.json').read_bytes()):
        test(record)
    print('PASS | Je Ordnung und i=0,1,2. w16 und w19 exakt am gespeicherten Mittelpunkt, Ji im geschlossenen Intervall um den Ankerwert mit Radius 10^-30.')


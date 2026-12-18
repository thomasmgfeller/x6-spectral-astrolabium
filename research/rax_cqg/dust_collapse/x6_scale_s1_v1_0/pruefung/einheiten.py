# SPDX-License-Identifier: Apache-2.0
"""Exakter Offline-Test der Normierung. Kein Löser für stationäre Zustände.

python3 -IBS einheiten.py /Pfad/zu/Modell.json
Statt der Datei ist auch ihr Ordner zulässig.
"""
import json
import sys
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path

if not __debug__:
    raise RuntimeError('Ohne Optimierung starten.')
SHA = '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
B = (1,-9,16,-8)
EPS = Q(1,10**11)
Z = (15,17,20,22)
DELTA = {(15,16):-EPS, (16,18):-EPS, (17,18):-EPS, (18,7):-EPS,
         (22,7):Q(-89,8), (22,21):Q(19969,256)}

def test(n, model):
    E = set(map(tuple,model['E']))
    assert len(E) == len(model['E']) == {25:190,26:205}[n]
    assert all(0<=i<n and 0<=j<n and i!=j for i,j in E)
    assert all((i,k) in E for i,j in E for h,k in E if j==h)
    r = {(i,j):sum((i,h) in E and (h,j) in E for h in range(n)) for i,j in E}
    counts = Counter(r.values())
    assert tuple(counts[h] for h in range(4)) == {25:(40,29,27,29),26:(45,27,32,30)}[n]
    assert all(r[p]==0 for p in DELTA)
    raw = {p:B[k] if k<4 else 0 for p,k in r.items()}
    marked = {p:b+DELTA.get(p,0) for p,b in raw.items()}
    assert {p for p in E if raw[p]!=marked[p]}==set(DELTA)
    assert all(marked[p]==1-EPS for p in DELTA if p[0]!=22)
    assert marked[22,7]==Q(-81,8) and marked[22,21]==Q(20225,256)
    assert n-sum(raw.values())=={25:46,26:-48}[n]

    # Synthetisches Feld, keine der archivierten Lösungen.
    t = [Q(sum(j==a for _,j in E),3)+Q(a,1000) for a in range(n)]
    w = [Q(2*j+1,3*n) for j in range(n)]
    for i in (0,1,2,3,7,*Z):
        w[i]=Q(model['fixed'][str(n+i)])
    w[n-1]=Q(1,2**20)
    assert all(t[i]<t[j] for i,j in E)
    assert all(w[j]==0 if j in Z else 0<w[j]<1 for j in range(n))

    # Eigene rational gewählte Testeinheiten. Der Faktor a0 ist durch
    # die Zeitwahl bestimmt. Die Rechnung benutzt keine Näherung für sqrt(6).
    T0, Tunit, Sunit = Q(11,5),Q(3,7),Q(13,5)
    a0 = Q(2,19)/Tunit**2
    T = [T0+Tunit*u for u in t]
    omega = [Sunit*v for v in w]
    for c in (raw,marked):
        def op(x):
            values = [-a0*y for y in x]
            for (i,j),h in c.items():
                values[j] += a0*h*x[i]
            return values
        def gamma(u):
            b0,b1,b2 = op([Q(1)]*n),op(u),op([z*z for z in u])
            return [(b2[i]-2*u[i]*b1[i]+u[i]**2*b0[i])/2 for i in range(n)]
        g = gamma(T)
        assert g==gamma([z+Q(17,3) for z in T])
        def action(u,v):
            return -sum(z*(1+y) for z,y in zip(v,gamma(u),strict=True))/2
        F,J = [Q(19)]*n,[Q(0)]*n
        for (i,j),h in c.items():
            dt = t[j]-t[i]
            F[j] += h*dt**2
            f = w[j]*h*dt
            J[i] += f
            J[j] -= f
        assert sum(J)==0
        assert all(F[j]==19*(1+g[j]) for j in range(n))
        assert 19*action(T,omega)/Sunit==-sum(z*f for z,f in zip(w,F,strict=True))/2

        # Zentrale Differenzen sind hier exakt, da die Wirkung für jede
        # einzelne Koordinate ein Polynom höchstens zweiten Grades ist.
        # Randzeilen werden nur als formale partielle Ableitungen getestet.
        for i in range(n):
            def shifted(v,h):
                return v[:i]+[v[i]+h]+v[i+1:]
            dT = (action(shifted(T,1),omega)-action(shifted(T,-1),omega))/2
            dw = (action(T,shifted(omega,1))-action(T,shifted(omega,-1)))/2
            assert dT == Sunit*J[i]/(19*Tunit)
            assert dw == -F[i]/38
    print('PASS | N',n,'Schichten',tuple(counts[h] for h in range(4)),
          'Geometriewert',n-sum(raw.values()),'sechs markierte Links,',4*n,'Ableitungen.')

if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('Aufruf: python3 -IBS einheiten.py /Pfad/zu/Modell.json')
    path = Path(sys.argv[1])
    data = (path/'Modell.json' if path.is_dir() else path).read_bytes()
    assert sha256(data).hexdigest()==SHA
    model,_ = json.loads(data)
    assert tuple(sum(b*k**p for k,b in enumerate(B,1)) for p in range(3))==(0,-1,-19)
    for n in (25,26):
        test(n,model[str(n)])
    print('PASS | Kettenmomente (0, -1, -19), 102 Produktidentitäten, 204 formale partielle Ableitungen.')

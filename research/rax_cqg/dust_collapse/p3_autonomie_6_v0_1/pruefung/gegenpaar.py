# SPDX-License-Identifier: Apache-2.0
"""Gegenpaare bei festen Anfangszeiten und offenem Ausgang.

Verwendet die Quelldateien von „Die Anfangsreaktionen von N25 und N26
sind getrennt“, speziell Modell.json, Anker.json, modell.py, intervalle.py
und anker.py. Die Prüfung ist rein lokal. Die Matrixvorschläge werden mit
rationalen Schranken verifiziert. Ausgaben der Reaktionen werden auf 12 Stellen nach aussen gerundet.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise RuntimeError('Ohne Optimierung ausführen')
if len(sys.argv) > 2:
    raise SystemExit("Aufruf: python3 -B gegenpaar.py [Ordner_mit_anker.py]")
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
    start = dict(x)
    labels = basic + ['w16','w19','j0']
    def system(x, shift):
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
            residual[name]=x[i]-start[i] # exakt der gespeicherte rationale Mittelpunkt als Sollwert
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
    
    
        residual['j0'] -= shift
        A = [rows[k] for k in labels]
        h = [H[k] for k in labels]
        f = [residual[k] for k in labels]
        return A,h,f,rows,residual,H
    def solve(shift):
        x = dict(start)
        for _ in range(8):
            A,h,f,rows,residual,H = system(x,shift)
            B = matrix(A)
            d = [dot(v,f) for v in B]
            e = max(map(abs,d))
            if e < Q('1e-55'):
                break
            x.update({i:x[i]-Q(round(a*10**72),10**72) for i,a in zip(free,d,strict=True)})
        columns = list(zip(*A,strict=True))
        q = max(sum(abs(int(i==j)-dot(v,col)) for j,col in enumerate(columns))
                + r*dot(list(map(abs,v)),h) for i,v in enumerate(B))
        gap = min(x[j]-x[i]-2*r for j in src for i in src[j])
        slack = min(min(x[n+j],1-x[n+j])-r for j in range(n) if j not in Z)
        print(n, str(shift), "q <=", oben(q), "e/r <=", oben(e/r))
        assert q < Q('0.000024') and e < Q('1e-55') and e+q*r < r
        assert gap > Q('.09') and slack > Q('9e-8')
        assert all(x[n+j]==start[n+j] for j in (16,19))
        Js = [j0[0]+shift,j0[1]+residual['j1'],j0[2]+residual['j2']]
        for key in ('j1','j2'):
            assert r*sum(map(abs,rows[key]))+r*r*H[key] < Q('1e-24')
        def interval(v):
            d=Q("1e-24")
            return "("+str((v-d)*10**12//1)+", "+str(-(-(v+d)*10**12//1))+")"
        print("J in Einheiten 10^-12", *map(interval,Js))
        return Js,x[3]
    left, t3l=solve(Q('-0.01'))
    right, t3r=solve(Q('0.01'))
    assert right[0]-left[0] == Q('0.02')
    assert left[1]-right[1]-2*Q('1e-24') > Q('0.02966')
    assert right[2]-left[2]-2*Q('1e-24') > Q('0.01092')
    assert t3r-t3l-2*r > Q('4.28e-10')
    print("PASS | N", n, "gleiche strikte Vergangenheit von 21, J0-Differenz 0.02, J1-Abfall > 0.02966, J2-Anstieg > 0.01092.")
if __name__=='__main__':
    check()
    for record in json.loads((quelle/'Anker.json').read_bytes()):
        test(record)


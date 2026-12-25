# SPDX-License-Identifier: Apache-2.0
"""I1.39 · Vorwärtsgenerator, direkte Variation und getrennte Referenzkontrolle."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import islice
from pathlib import Path
import json
import runpy

if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")
HERE = Path(__file__).resolve().parent
C = (1, -9, 16, -8, 0)
U = Q(1, 8)


def copy_weight(parents):
    return sum(parents, Q()) / len(parents)


def generate(first):
    """Unendliche Folge, kein Zugriff auf Referenz oder Horizont. Zeit in h."""
    b = len(first)
    r = 1 + 3//b
    h2 = Q(-19, sum(k*k*b*C[(k-1)*b] for k in range(1, r+1)))
    assert h2 > 0
    row, level = tuple(first), 0
    while True:
        yield (level, row, h2, r)
        row = (copy_weight(row),)*len(row)
        level += 1


def variation(vertices):
    # Index -> (Zeit / h, Gewicht). Ordnung aus Schichtvergleich, keine
    # Verwendung der geschlossenen Summenformel des Generators.
    pred = {j: {i for i in vertices if vertices[i][0] < tj}
            for j, (tj, _) in vertices.items()}
    edges = {(i, j) for j in pred for i in pred[j]}
    out = {i: {j for a,j in edges if a == i} for i in vertices}
    assert all(pred[i] < pred[j] for i,j in edges)
    return pred, edges, {(i,j): C[min(4,len(out[i] & pred[j]))] for i,j in edges}


def gradients(vertices, h2):
    pred, edges, c = variation(vertices)
    F = {j: Q(19) for j in vertices}
    J = {j: Q(0) for j in vertices}
    H = -Q(19,2) * sum(w for _,w in vertices.values())
    for i,j in edges:
        d = vertices[j][0]-vertices[i][0]
        assert d > 0
        F[j] += h2*c[i,j]*d*d
        A = c[i,j]*vertices[j][1]*d
        J[i] += A
        J[j] -= A
        H -= h2*A*d/2
    assert sum(J.values()) == 0
    assert H == -sum(F[j]*w for j,(_,w) in vertices.items())/2
    return F,J,H,edges,c


def check(first, layers):
    prefix = tuple(islice(generate(first), layers))
    assert tuple(islice(generate(first), layers+3))[:layers] == prefix
    b = len(first)
    _,_,h2,r = prefix[0]
    V = {j: (l,w) for l,row,hh,rr in prefix for j,w in enumerate(row,l*b)}
    assert all(rr == r and h2 == hh and len(row) == b for _,row,hh,rr in prefix)
    N = len(V)
    assert N == layers*b
    F,J,H,edges,c = gradients(V,h2)
    nD = nJ = 0
    for i,(level,w) in V.items():
        assert w == U > 0
        if level >= r:
            # D(t) für t=t_letzte + x*h. Eindeutige positive Wurzel 1.
            pre = [(v, level-1-V[k][0]) for (k,j),v in c.items() if j == i]
            quad = h2*sum(v for v,k in pre)
            lin = 2*h2*sum(v*k for v,k in pre)
            const = 19+h2*sum(v*k*k for v,k in pre)
            assert F[i] == quad+lin+const == 0
            assert quad <= 0 and lin < 0 and const > 0
            nD += 1
        else:
            assert F[i] != 0
        expected = U*b*sum(k*C[(k-1)*b]*((level+k < layers)-(level>=k))
                            for k in range(1,r+1))
        assert J[i] == expected
        if r <= level < layers-r:
            assert J[i] == 0
            nJ += 1
    for m in (1,-1,5):
        name = {i: (m*i+13)%N for i in V}
        assert len(set(name.values())) == N
        f,j,s,rel,cc = gradients({name[i]:V[i] for i in V},h2)
        assert s == H and rel == {(name[i],name[k]) for i,k in edges}
        assert all((f[name[k]],j[name[k]]) == (F[k],J[k]) for k in V)
        assert all(cc[name[i],name[k]] == v for (i,k),v in c.items())
    # Erster zusätzlicher gleichzeitiger Ort, alle alten Werte unverändert.
    mid = layers//2
    changed = {**V, N: (mid,U)}
    g,q,_,ee,_ = gradients(changed,h2)
    assert {(i,j) for i,j in ee if max(i,j)<N} == edges
    witness = (mid-1)*b
    assert J[witness] == 0 and q[witness] != 0 and g[N] == 0
    assert any(g[i] for i in V if V[i][0] > mid)
    def show(d):
        return ','.join(str(d[b*i]) for i in range(layers))
    print('N',N,'| Relationen',len(edges),'| h^2',h2,'| I',H,'| D=0',nD,'| innere J=0',nJ)
    print('D je Ort nach Schicht',show(F))
    print('J/h je Ort nach Schicht',show(J))
    print('Störung Schicht',mid,'| davor J/h von 0 auf',q[witness])
    return prefix


def refs(predicted_width, predicted_w):
    module = runpy.run_path(str(HERE.parent/'ref/ref/a31/test.py'))
    p = HERE.parent/'ref/ref/a31/quellen'
    A,B = [json.loads((p/file).read_bytes()) for file in ('N22.json','N23.json')]
    boxes,reading,b = (module[k] for k in ('boxes','reading','b'))
    r22 = set(map(tuple,A['relation']))
    r23 = r22 | {(i,22) for i in B['Vergangenheit_22']} | {(22,j) for j in B['Zukunft_22']}
    def compare(n,edges,name,t,w):
        nodes = set(range(n))
        pred = {j:{i for i,k in edges if k==j} for j in nodes}
        first = {j for j in nodes if not pred[j]}
        next_layer = {j for j in nodes-first if pred[j] <= first}
        assert first == {0} and len(next_layer) == 3 != predicted_width
        assert {j for j in nodes if pred[j]=={0,1,2}} == {3,15}
        assert w[2] == w[3] == (predicted_w,)*2 and w[15] == (0,0)
        failed = []
        for j in (3,15):
            cp = {(i,k):module['layer'](edges,i,pred[k]) for i,k in edges if k in (1,2,j)}
            observations=[]
            for a in (0,1):
                obs={1:t[1][a],2:t[2][1-a],j:t[j][a]}
                observations.append(reading(cp,j,obs,{2:w[2][a]}))
            assert observations[0]==observations[1]
            if tuple(observations) != w[j]:
                failed.append(j)
        assert failed == ([15] if n==22 else [])
        print(name,'| Breite 1/3 | Kopierfehler 15 | I1.28 Fehler',failed)
    for name in ('heavy','light'):
        v = A[name]
        compare(22,r22,'N22 '+name,boxes(v['clock_box']),boxes(v['weight_box']))
        for k in ('Nennpunkt','Parameterrechteck'):
            v = B['Randpraeparationen'][name]['Zwei_Links_'+k]
            compare(23,r23,'N23 '+name+' '+k,boxes(v['rohe_Uhren']),boxes(v['Gewichte']))
    for s in (-1,1):
        e,c,_,T,W,*_ = b.system(s,[0]*3,1941,0,2049,b.sym(-3))
        t={1:(Q(1),)*2,2:(b.B,)*2,3:tuple(Q(19,6)+Q(z,b.S) for z in (-32,34)),
           15:(b.B+1,)*2}
        w={2:(U,U),3:(U,U),15:(0,0)}
        for i in t:
            z = b.Poly(Q(19,6))+b.sym(-3)/b.S if i==3 else b.Poly(t[i][0])
            assert T[i] == z
        assert all(W[i]==b.Poly(w[i][0]) for i in w)
        assert all(c[i,j]==k for i,k in enumerate((16,-9,1)) for j in (3,15))
        compare(e+3,set(c),'N'+str(e+1)+' mit zwei Hilfsenden',t,w)


if __name__ == '__main__':
    assert sha256((HERE/'Plan.md').read_bytes()).hexdigest() == '6772598aaad47e25e6b7913d9aa72a12ebf17a7cb6aa4234084eabae51672d6e'
    check((U,U,U),9)
    chain = check((U,),28)
    refs(len(chain[1][1]),copy_weight((U,)))
    print('PASS I1.39 | bedingte Existenz im Staubterm, Transfer widerlegt | P3 HOLD')

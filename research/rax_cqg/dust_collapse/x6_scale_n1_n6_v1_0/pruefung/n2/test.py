# SPDX-License-Identifier: Apache-2.0
"""N2 · Ein Strom auf der positiven Teilordnung. Alle Zahlen sind rational."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, pairwise
from pathlib import Path
import runpy

here = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Ohne Optimierung starten')
assert sha256((here/'Plan.md').read_bytes()).hexdigest() == '325c412ec87925a8a8ad27d56063f8e6efb7af257cf5e15367eb69a912f67da4'
ref = runpy.run_path(str(here.parent/'ref/a36/test.py'))


def links(E):
    return {(i,j) for i,j in E if not any((i,k) in E for k,l in E if l==j)}


def ideals(V,E):
    pre = {i:{j for j,k in E if k==i} for i in V}
    order = sorted(V, key=lambda i:(len(pre[i]),i))
    assert all(pre[i]<pre[j] for i,j in E)
    def visit(a,U):
        if a == len(order):
            yield U
            return
        yield from visit(a+1,U)
        i = order[a]
        if pre[i] <= U:
            yield from visit(a+1,U|{i})
    return list(visit(0, set()))


def split(V,E,start):
    """Menge ab 'start' auf allen positiven unmittelbaren Nachfolgern gleich teilen."""
    L = links(E)
    q = {}
    out = {}
    for i in sorted(V, key=lambda x:(sum(j==x for _,j in E),x)):
        v = sum((a for (k,j),a in q.items() if j==i), Q(i==start))
        assert v>0
        nxt = [k for j,k in L if j==i]
        if not nxt:
            out[i]=v
        for j in nxt:
            q[i,j]=v/len(nxt)
    return q, out


def cuts(U,q,out):
    return (sum((a for (i,j),a in q.items() if i in U and j not in U),Q())+
            sum((v for k,v in out.items() if k in U),Q()))


def routes(q,start):
    children = sorted(j for i,j in q if i==start)
    if not children:
        yield (start,)
    for j in children:
        for path in routes(q,j):
            yield (start,)+path


def test(s):
    M = ref['schalte']('L',1941,s,0)[:3]
    e,c,_,_,w,*_ = ref['system'](s,M,1941,0,2049,ref['sym'](-3))
    # Das I1.36-Zertifikat schliesst auf der ganzen Box 0 < w < 1
    # ausser auf Z ein und kontrolliert die Zeitordnung.
    ref['box'](s)
    V = set(range(e+3))
    E = set(c)
    assert all(i!=j and i in V and j in V for i,j in E)
    Z = {i for i in V if not w[i]}
    assert Z==set(ref['Z'])=={15,17,20,22}
    P = V-Z
    G = {(i,j) for i,j in E if i in P and j in P}
    assert {i for i,j in links(E) if j==16} == {15}
    assert {i for i,j in links(G) if j==16} == {2}
    assert {i for i,j in links(E) if j==18} == {16,17,20}
    assert {i for i,j in links(E) if j==19} == {16}
    # Kandidat w als Durchsatz. Ein Pfad kann die Antikette höchstens einmal treffen.
    assert w[0]==w[3]==ref['Poly'](Q(1,8)) and (3,16) not in E and (16,3) not in E
    assert all((0,j) in E for j in V-{0})
    # Ausschluss beider Vorzeichen der Reaktionen, auf der vollen Ordnung
    assert not any(j in {0,1} and i not in {0,1} for i,j in E)
    assert M[0]==Q('-0.187') and M[0]+M[1]==Q('3.278')
    assert not any(i==10 for i,j in E)
    assert {i:v for (i,j),v in c.items() if j==10 and v}=={
        7:16, 8:-9, 9:1, 14:-8, 18:-8, 19:-8, 22:-8}
    assert all((i,7) in E for i in [14,18,19,22]) and {(7,8),(8,9),(9,10)}<=E
    assert 4*8-16-1 == 15
    q,out = split(P,G,0)
    assert sum(out.values())==1
    for m in (-1,1):
        k = {i:(11+m*i)%len(V) for i in P}
        r,h = split(set(k.values()), {(k[i],k[j]) for i,j in G}, k[0])
        assert r=={(k[i],k[j]):v for (i,j),v in q.items()} and h=={k[i]:v for i,v in out.items()}
    I = ideals(V,E)
    assert all(cuts(U,q,out)==int(0 in U) for U in I)
    print('N%d + 2 | %d Relationen, %d positive Links nach Reduktion, %d Ideale inkl. Rand'%
          (e+1,len(E),len(q),len(I)))
    print('J0+J1 =',M[0]+M[1], '| J10 > 15 w10 (t10-t7) | w3 = w0, w16 > 0')
    print('q(2,16) =',q[2,16], '| Ausgänge',', '.join(f'{i}={out[i]}' for i in sorted(out)))
    paths = list(routes(q,16))
    assert {p[-1] for p in paths} == {e,10}
    controls = []
    for dst in (10,e):
        pending = [p for p in paths if p[-1]==dst]
        disjoint = [(p,r) for p,r in combinations(pending,2)
                    if set(pairwise(p)).isdisjoint(pairwise(r))]
        # Vergleich zweier alternativer Belegungen mit gemeinsamer Ein- und Auslese.
        best = max((min(q[u] for path in pair for u in pairwise(path))
                    for pair in disjoint),default=Q())
        print('Ziel',dst,'| Wege',len(pending),'| kantendisjunkte Paare',len(disjoint),
              '| grösste so verdeckte Marke',best if disjoint else 'kein Paar')
        if dst==e:
            assert all(p[:3]==(16,19,21) for p in pending)
            # Zusatzprüfung nach dem negativen Test auf disjunkte Wege.
            assert pending == [(16,19,21,k,e) for k in range(23,e)]
            if s == 1:
                swap = lambda i:{23:24,24:23}.get(i,i)
                assert {(swap(i),swap(j)):v for (i,j),v in c.items()} == c
                assert {(swap(i),swap(j)):v for (i,j),v in q.items()} == q
            t=Q(1,16*len(pending))
            for path in pending:
                z = {edge:t for edge in pairwise(path)}
                assert min(q[edge] for edge in z)==t
                assert all(cuts(U,z,{dst:t})==t*int(16 in U) for U in I)
            print('Kontrolle Hauptende | Einzelwegkapazität',t,
                  '| Tausch 23/24 erhält Paarmatrix und Strom' if s==1 else '| Einzelweg')
            continue
        assert pending == [(16,18,7,8,9,10),(16,19,7,8,9,10)]
        A,B = [min(q[x] for x in list(pairwise(p))[:2]) for p in pending]
        assert A==q[2,16]/2 and B==q[2,16]/4
        assert all(q[x]>=A+B for x in pairwise((7,8,9,10)))
        # Beide Extrema der stückweise linearen Hülle an allen Knickpunkten.
        for t in (0,B,A,A+B):
            lo,hi = max(0,t-B),min(t,A)
            assert lo<=hi and (lo==hi)==(t in (0,A+B))
            for x in sorted(set((lo,hi))):
                z = dict.fromkeys(q,Q())
                for p,v in zip(pending,(x,t-x),strict=True):
                    for edge in pairwise(p):
                        z[edge]+=v
                assert all(0<=z[v]<=q[v] for v in q)
                assert z[16,18]==x and z[16,19]==t-x
                assert all(cuts(U,z,{10:t})==t*int(16 in U) for U in I)
                if t==B:
                    controls.append(z)
        print('Marke nach 10 | Kapazitäten über 18 und 19:',A,B,'| Summe',A+B)
    assert len(controls)==2
    # Sensor misst den Markenstrom auf genau einer Kante.
    sensors = sorted(edge for edge in q if controls[0][edge]!=controls[1][edge])
    assert sensors == [(16,18),(16,19),(18,7),(19,7)]
    print('Trennende Einzelkanten',sensors)
    print('PASS N2 | ergänzter Transport, Identität aus Gesamtstrom unbestimmt | P3 HOLD')


if __name__=='__main__':
    for s in (-1,1):
        test(s)

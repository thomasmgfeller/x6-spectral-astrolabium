# SPDX-License-Identifier: Apache-2.0
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import pairwise
from pathlib import Path
import json
import runpy

here = Path(__file__).resolve().parent
ref = here.parent/'ref'
if not __debug__:
    raise SystemExit('Bitte ohne Optimierung starten.')
assert sha256((here/'Plan.md').read_bytes()).hexdigest() == 'b74479c343ea8f5f3f5194400fc6acecadc00716ad901755c46d5df2a0c760c9'


def cuts(s):
    f = runpy.run_path(str(ref/'n2/test.py'))
    r = f['ref']
    M = r['schalte']('L',1941,s,0)[:3]
    e, C, _, _, w, *_ = r['system'](s,M,1941,0,2049,r['sym'](-3))
    V = set(range(e+3))
    P = {i for i in V if w[i]}
    flow, out = f['split'](P,{(i,j) for i,j in C if i in P and j in P},0)
    paths = [list(pairwise(p)) for p in f['routes'](flow,16) if p[-1]==10]
    assert [p[0][1] for p in paths] == [18,19]
    a,b = [min(flow[x] for x in p) for p in paths]
    assert (a,b)==(Q(1,8),Q(1,16))
    choices = [(b,0),(0,b),(a,b)]
    for x,y in choices:
        marked = Counter()
        for p,t in zip(paths,(x,y)):
            for edge in p:
                marked[edge]+=t
        assert all(0<=t<=flow[u] for u,t in marked.items())
    counts = Counter()
    I = f['ideals'](V,set(C))
    for U in I:
        assert f['cuts'](U,flow,out)==int(0 in U)
        if 16 not in U or 10 in U:
            continue
        edges = [[(i,j) for i,j in p if i in U and j not in U] for p in paths]
        assert list(map(len,edges))==[1,1]
        u,v = [x[0] for x in edges]
        assert (u==v)==(7 in U)
        counts['gleich' if u==v else 'anders']+=1
        for x,y in choices:
            z = Counter({u:x})
            z[v]+=y
            assert sum(z.values())==x+y
            if x+y==a+b:
                assert {i for i in z if z[i]>0}=={u,v}
    print(f'N{e+1}+2 | {len(I)} Ideale | aktiv {counts.total()} | verschieden {counts["anders"]} | gleich {counts["gleich"]}')


def closure(V,E):
    succ = {x:set() for x in V}
    for x,y in E:
        succ[x].add(y)
    for x in V:
        for y in V:
            if x in succ[y]:
                succ[y].update(succ[x])
    return {(x,y) for x in V for y in succ[x]}


def recover(V,E,positive):
    pre = {x:set() for x in V}
    for x,y in E:
        pre[y].add(x)
    rank = {}
    for x in sorted(V,key=lambda x:len(pre[x])):
        rank[x]=1+max((rank[y] for y in pre[x]),default=-1)
    down = {x:{y for y in pre[x] if rank[y]+1==rank[x]} for x in V}
    assert all(len(down[x])==1 for x in V if rank[x])
    root = {}
    for x in sorted(V,key=rank.get):
        root[x] = root[next(iter(down[x]))] if rank[x] else x
    chains = {i:[] for i in set(root.values())}
    for x in sorted(V,key=rank.get):
        chains[root[x]].append(x)
    assert all(list(map(rank.get,c))==list(range(max(rank.values())+1)) for c in chains.values())
    full = {root[x] for x in positive}
    assert positive=={x for x in V if root[x] in full}
    empty = chains.keys()-full
    near = {root[x] for a,b in E for x,y in ((a,b),(b,a)) if root[x] in empty and root[y] in full}
    return [chains[i] for i in near], [chains[i] for i in empty]


def radial(n,A,b):
    h = runpy.run_path(str(ref/'n6/praeparieren.py'))['history'](n,A,b)
    tracks = {}
    for e in h['events']:
        tracks.setdefault(e['track'],[]).append(e['id'])
    vacant = not A
    positive = set()
    for k in range(1,9):
        V = {e['id'] for e in h['events'] if e['tick']<=k}
        E = closure(V,[(x,y) for x,y in h['causal_edges'] if y in V])
        charges = [c['charge_ticks'][:k] for c in h['material_cells']]
        assert all(len(set(z))==1 and (z[0]>0)==bool(A) for z in charges)
        positive = {x for c in h['material_cells'] if c['charge_ticks'][k-1]>0 for x in c['events'][:k+1]}
        near,empty = recover(V,E,positive)
        p = {x:sha256(x.encode()).digest() for x in V}
        new,_ = recover(set(p.values()),{(p[x],p[y]) for x,y in E},{p[x] for x in positive})
        assert len(set(p.values()))==len(V) and new==[[p[x] for x in c] for c in near]
        if not A:
            assert not near and not positive and not h['outer_material_boundary']
            continue
        goal = h['outer_material_boundary'][:k+1]
        assert len(empty)==13 and goal in empty
        mirror = {x:y for i,c in tracks.items() for x,y in zip(c[:k+1],tracks[len(tracks)-1-i])}
        assert {(mirror[x],mirror[y]) for x,y in E}==E and mirror[goal[0]]!=goal[0]
        swaps = 0
        for other in empty:
            T = dict(zip(goal+other,other+goal))
            assert positive.isdisjoint(T)
            swaps+=int({(T.get(x,x),T.get(y,y)) for x,y in E}==E)
        assert swaps==(13 if k<7 else 1)
        assert near==([] if k<7 else [goal])
    print(f'{n} Zellen | a={A} |', 'Vakuum ohne Treffer' if vacant else 'Takte 1..6: 13 austauschbar | 7,8: eindeutig | ohne Träger Spiegelung')


if __name__=='__main__':
    for s in (-1,1):
        cuts(s)
    d=json.loads((ref/'n6/Oeffnung.json').read_text())
    for n in (16,32):
        for A,b in ((Q(0),Q(0)),(Q(1),Q(0)),(3+Q(d['U'],65536),Q(1,4)+Q(d['V'],262144))):
            radial(n,A,b)
    print('PASS N7 | Isomorphie- und Schnittkontrollen | P3 HOLD')

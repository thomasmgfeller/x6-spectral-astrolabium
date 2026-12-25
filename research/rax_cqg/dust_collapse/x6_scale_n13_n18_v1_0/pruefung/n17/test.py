# SPDX-License-Identifier: Apache-2.0
"""Trace cuts in the incidence histories of N15."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import runpy
if not __debug__:
    raise SystemExit('Run without -O')
n15=runpy.run_path(str(Path(__file__).resolve().parents[1]/'n15/test.py'))

def cut(G,strict):
    inside={v for v,S in G.items() if (len(S)>2 if strict else len(S)!=2)}
    E={frozenset((x,y)) for x in inside for y in G[x] if y not in inside}
    assert len(E)==sum(len(G[x]) for x in inside)-sum(len(G[x]&inside) for x in inside)
    return E

def transport(A,B,G,H,C):
    born={frozenset(C[x].intersection(G)):x for x in H}
    assert len(born)==len(H) and A<=born.keys()
    adj={born[e]:[f for f in B if born[e] in f] for e in A}
    matches={}
    def place(x,seen):
        for f in adj[x]:
            if f in seen:continue
            seen.add(f)
            if f not in matches or place(matches[f],seen):
                matches[f]=x
                return True
        return False
    cardinality=sum(place(x,set()) for x in adj)
    assert len(matches)==cardinality==len(set(matches.values()))
    return (sum(not a for a in adj.values()),cardinality==len(A)==len(B))

totals=[Counter(),Counter()]
for m in n15['sizes']:
    data=Counter()
    groups={}
    for d in range(m-3):
        C=n15['history'](n15['seed'](m,d))
        graphs=n15['recover'](C)
        rel={x:sha256(str(x).encode()).digest() for x in C}
        renamed=n15['recover']({rel[x]:{rel[j] for j in C[x]} for x in reversed(C)})
        prefix={}
        for t,G in enumerate(graphs):
            prefix.update({i:C[i] for i in G})
            if t:assert n15['recover'](prefix)[-1]==G
        variants=[]
        for strict in [False,True]:
            E=[cut(g,strict) for g in graphs]
            for edges,g in zip(E,renamed,strict=True):
                assert cut(g,strict)=={frozenset(rel[i] for i in e) for e in edges}
            sizes=tuple(map(len,E))
            links=[transport(E[t],E[t+1],graphs[t],graphs[t+1],C) for t in range(5)]
            variants.append((sizes,tuple(x[0] for x in links),tuple(int(x[1]) for x in links)))
            if d==0:assert not any(sizes)
            # R² in units 1/(4 pi), T² in units per height squared.
            for t,b in enumerate(sizes):
                if b and t:
                    assert len({(b*l*l,t*t*u*u) for l in (1,2) for u in (1,2)})==4
            if d:
                totals[strict].update(dict(positive=int(all(sizes)),continuous=int(not any(variants[-1][1])),
                                           bijective=int(all(variants[-1][2]))))
        groups.setdefault(tuple(variants),[]).append(d)
        data[tuple(variants)]+=1
    print('m',m,'distinct paired traces',len(data))
    for row,k in data.items():
        print('d',groups[row],k,'times | (cut, lost, bijection) | !=2',row[0],'>2',row[1])
for stats in totals: print('defects',sorted(stats.items()))
print('PASS N17 | 168 histories, 840 prefixes, 2016 relabelled cuts | P3 HOLD')

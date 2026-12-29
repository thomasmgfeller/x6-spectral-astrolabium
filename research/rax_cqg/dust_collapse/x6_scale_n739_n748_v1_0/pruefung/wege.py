# SPDX-License-Identifier: Apache-2.0
"""Enumerate histories, extensions and fibres. Python standard library only."""
from itertools import permutations, product
from functools import lru_cache
from collections import Counter,defaultdict
from math import prod
from pathlib import Path
import json

V=range(3)
P=dict(zip('ITSCDR',permutations(V)))
G=list(product(P.values(),repeat=2))
def inv(p):
    return sum(p[i]>p[j] for i in V for j in V if i<j)
def sign(s):
    return prod((-1)**inv(P[k]) for k in s)
def mat(s):
    return tuple(sum(P[k][i]==j for k in s) for i in V for j in V)
def act(m,g):
    r,c=g
    return tuple(m[3*i+j] for i in r for j in c)
@lru_cache(None)
def key(m):
    return min(act(m,g) for g in G)
def code(m):
    return ''.join(map(str,m))
def orbit(s):
    return code(key(mat(s)))

def tr(m):
    return tuple(m[3*j+i] for i in V for j in V)

def audit():
    names={mat(k):k for k in P}
    for g in G:
        chi=(-1)**sum(map(inv,g))
        for k in P:
            assert sign(names[act(mat(k),g)])==chi*sign(k)
    W=mat('IT')
    H=[g for g in G if act(W,g)==W]
    assert len(H)==4
    def rooted(m):
        return code(min(act(m,g) for g in H))
    via={orbit('ITI'):'A',orbit('ITS'):'B'}
    out={orbit('ITIS'):'X',orbit('ITIC'):'Y'}
    assert len(via)==len(out)==2
    ext=[]
    for p,q in product(P,repeat=2):
        s='IT'+p+q
        m=mat(s)
        ext.append(dict(pair=p+q,via=via.get(orbit(s[:-1]),'other'),end=out.get(orbit(s),'other'),
                        matrix=code(m),free=orbit(s),root=rooted(m),sign=sign(p+q),
                        staged=min(code(act(mat(s[:-1]),g))+':'+code(act(m,g)) for g in H)))
    counts={k:len({r[k] for r in ext}) for k in ('matrix','free','root','staged')}
    assert counts==dict(matrix=21,free=6,root=8,staged=10)
    for r in ext:
        m=mat('IT'+r['pair'])
        middle=mat('IT'+r['pair'][0])
        r['root_swap']=min(rooted(m),rooted(tr(m)))
        r['staged_swap']=min(r['staged'],min(code(act(tr(middle),g))+':'+code(act(tr(m),g)) for g in H))
    swapped={k:len({r[k] for r in ext}) for k in ('root_swap','staged_swap')}
    assert swapped==dict(root_swap=7,staged_swap=9)
    sub={}
    for z in 'XY':
        rows=[r for r in ext if r['end']==z]
        sub[z]={}
        for v in 'AB':
            group=[r for r in rows if r['via']==v]
            sub[z][v]=[r['pair'] for r in group]
        sub[z]['other']=[r['pair'] for r in rows if r['via']=='other']
        sub[z]['classes']={k:len({r[k] for r in rows}) for k in counts}
        sub[z]['signs']=Counter(r['sign'] for r in rows)
    assert sign('IS')==sign('SI')==-1 and sign('IC')==sign('ST')==1
    assert sign('SITC')==1
    data=[]
    for n in range(5):
        labelled=defaultdict(list)
        bykey=defaultdict(list)
        for t in product(P,repeat=n):
            s=''.join(t)
            assert key(mat(s))==key(tr(mat(s)))
            labelled[mat(s)].append(s)
            bykey[orbit(s)].append(s)
        mixed=lambda paths:len({sign(t) for t in paths})>1
        data.append(dict(n=n,paths=6**n,matrices=len(labelled),orbits=len(bykey),
                         mixed_matrices=sum(map(mixed,labelled.values())),
                         mixed_orbits=sum(map(mixed,bykey.values()))))
    assert mat('ICD')==mat('TSR')==(1,)*9 and sign('ICD')==-sign('TSR')
    assert all(len(set(''.join(sorted(t)) for t in paths))==1
               for paths in ([r['pair'] for r in ext if r['matrix']==m] for m in {r['matrix'] for r in ext}))
    return dict(permutations={k:dict(images=''.join('ABC'[i] for i in p),inv=inv(p),sign=sign(k)) for k,p in P.items()},
                levels=data,W_counts=counts,W_swap=swapped,labels=out,chosen=sub,extensions=ext,
                final={k:dict(size=len(v),plus=sum(sign(s)==1 for s in v),minus=sum(sign(s)==-1 for s in v),
                       matrices=len({mat(s) for s in v}),sequences=v) for k,v in sorted(bykey.items())})

if __name__=='__main__':
    result=audit()
    Path('wege.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    for k in ('levels','W_counts','labels','chosen'): print(k,result[k])
    print({k:(v['size'],v['plus'],v['minus']) for k,v in result['final'].items()})

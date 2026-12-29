# SPDX-License-Identifier: Apache-2.0
"""N740–742. Check complete strict past sets, including the two 99-site stems."""
from collections import Counter
import importlib.util
from itertools import permutations, product
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")
base = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('kern',base/'kern.py')
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)
I,T,S,C = (0,1,2),(0,2,1),(1,0,2),(1,2,0)
time = (k.r-9*k.q+32*k.ell-16*k.v)*k.Q(1,8)
names = {'I':I,'T':T,'S':S,'C':C}


def build(seq):
    o = k.Order()
    o.stem(6)
    o.stem(6)
    assert o.pins == [[98,83,90,97],[197,182,189,196]]
    for letter in seq:
        for i,j in enumerate(names[letter]):
            o.add('X',time,[o.pins[0][i+1],o.pins[1][j+1]],late=True,bridge=True)
    o.check()
    assert o.peak()[1].mag() < 25000*k.D
    assert max(map(len,o.past[:198])) == 31
    assert all(len(v)==64 for v in o.past[198:])
    assert all(not v.intersection(range(198,len(o.t))) for v in o.past)
    return o


def coverings(o,x):
    anc = o.past[x]
    return anc.difference(*(o.past[v] for v in anc))


def inspect(o):
    # Recover the two sets of r-sites from the strict order, up to a side swap.
    roots = {v for v,P in enumerate(o.past) if not P}
    assert roots == {0,99}
    contacts = [v for v,P in enumerate(o.past) if len(P)==64]
    incidence = Counter()
    for x in contacts:
        pred = coverings(o,x)
        assert len(pred)==2
        pin = {min(o.past[p] & roots):p for p in pred}
        assert all(len(o.past[p] & roots)==1 for p in pred)
        incidence[pin[0],pin[99]] += 1
    assert {i for i,j in incidence} == set(o.pins[0][1:])
    assert {j for i,j in incidence} == set(o.pins[1][1:])
    mat = [[incidence[u,v] for v in o.pins[1][1:]] for u in o.pins[0][1:]]
    groups = sorted(Counter(frozenset(o.past[v]) for v in contacts).values(),reverse=True)
    assert groups == sorted(incidence.values(),reverse=True)
    return dict(events=len(o.t),strict_relations=sum(map(len,o.past)),
                matrix=mat,equal_past_multiplicities=groups,triples=groups.count(3),
                contact_t=o.t[-1].dec(12),contact_w=o.w[-1].dec(12),
                peak=o.peak()[1].dec(9))


def mapping(left,right,round_image=()):
    # Bundle i contains two e-f-g triples and seven sites from h through r.
    f = list(range(198))
    for offset,g in [(0,left),(99,right)]:
        for i,j in enumerate(g):
            for start,width in [(59,6),(77,7)]:
                for d in range(width):
                    f[offset+start+width*i+d]=offset+start+width*j+d
    for h in round_image:
        f.extend(198+3*h+left[i] for i in I)
    return f


def compare(a,b,f):
    assert len(f)==len(a.t)==len(b.t) and sorted(f)==list(range(len(f)))
    for i,j in enumerate(f):
        # Equality of strict past sets under a bijection checks both directions.
        assert {f[u] for u in a.past[i]}==b.past[j]
        for name in ('t','w','R'):
            u,v=getattr(a,name)[i],getattr(b,name)[j]
            assert (u.a,u.b)==(v.a,v.b)
    assert (a.S.a,a.S.b)==(b.S.a,b.S.b)


def main():
    stems=build('')
    for r,s in product(permutations(I),repeat=2):
        compare(stems,stems,mapping(r,s))
    compare(stems,stems,[(i+99)%198 for i in range(198)])
    seq=dict(W='IT',A='ITI',B='ITS',AX='ITIS',BX='ITSI',AY='ITIC',BY='ITST',
             SS='ITSS',CI='ITCI')
    orders={key:build(val) for key,val in seq.items()}
    stats={key:inspect(o) for key,o in orders.items()}
    assert [stats[key]['triples'] for key in seq] == [0,1,0,2,2,1,1,1,1]
    certificates={}
    for label,g,rounds in [('X',I,(0,1,3,2)),('Y',T,(1,0,3,2))]:
        a,b=orders['A'+label],orders['B'+label]
        f=mapping(g,I,rounds)
        compare(a,b,f)
        assert sorted(f[:204])==list(range(204))
        assert sorted(f[:207])!=list(range(207))
        assert (f[:204]==list(range(204)))==(label=='X')
        for o in (a,b):
            assert o.past[:204]==orders['W'].past
        # Every new contact has its whole past in W. With W fixed pointwise
        # the multiset of its new strict pasts is a complete extension invariant.
        def added(o):
            return Counter(map(frozenset,o.past[204:]))
        assert (added(a)==added(b))==(label=='X')
        bb=[sum(coverings(o,x)=={90,189} for x in range(204,210)) for o in (a,b)]
        assert bb==([1,1] if label=='X' else [1,0])
        certificates[label]=dict(map_A_to_B=f,added_BB=bb,
                                 same_extension_pointwise_W=(added(a)==added(b)))
    a,b=orders['AY'],orders['SS']
    f=mapping((2,0,1),(2,1,0))
    for v in range(198,210):
        image={f[i] for i in a.past[v]}
        f.append(next(j for j in range(198,210) if b.past[j]==image and j not in f))
    compare(a,b,f)
    profiles=[sorted(added(o).values()) for o in (a,b)]
    assert profiles==[[1]*6,[2]*3] and sorted(f[:204])!=list(range(204))
    certificates['AY_to_SS']=dict(free_map=f,new_multiplicities=profiles)
    f=mapping(I,I,(0,1,3,2))
    compare(a,orders['CI'],f)
    assert f[:204]==list(range(204))
    certificates['AY_to_CI']=dict(pointwise_map=f)
    data=dict(sequences=seq,order_checks=stats,certificates=certificates,
              stem_permutations=36,stem_swap_checked=True,index_base=0,contact_past_size=64,
              max_stem_past_size=31,interval_outputs='rounded model values')
    Path('ordnung.json').write_text(json.dumps(data,indent=2,sort_keys=True)+'\n',encoding='utf8')
    print('PASS N740–742 | 36 stem symmetries | 9 orders | four 210-site bijections')


if __name__=='__main__':
    main()

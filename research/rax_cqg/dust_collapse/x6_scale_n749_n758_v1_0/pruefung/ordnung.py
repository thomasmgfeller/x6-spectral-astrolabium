# SPDX-License-Identifier: Apache-2.0
"""N750. Static causal orders and equality tests for the symmetric X6 data."""
from collections import Counter
from importlib import util
from itertools import product
import json
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")
spec=util.spec_from_file_location("kern",Path(__file__).with_name("kern.py"))
k=util.module_from_spec(spec)
spec.loader.exec_module(k)

moves=dict(I="ABC",C="BCA",D="CAB",T="ACB",S="BAC",R="CBA")
tX=(k.r-9*k.q+32*k.ell-16*k.v)*k.Q(1,8)


def interval(z):
    return z.a,z.b


def edges(word):
    return [(i,"ABC".index(j)) for c in word for i,j in enumerate(moves[c])]


def build(pairs):
    order=k.Order()
    order.stem(6)
    order.stem(6)
    assert len(order.t)==198
    pins=[ls[1:] for ls in order.pins]
    for i,j in pairs:
        order.add("X",tX,[pins[0][i],pins[1][j]],late=True,bridge=True)
    order.check()
    assert order.peak()[1].mag()<25000*k.D
    assert max(map(len,order.past[:198]))==31
    for index,(i,j) in enumerate(pairs,198):
        past=order.past[index]
        assert len(past)==64 and max(past)<198
        assert past.difference(*(order.past[v] for v in past))=={pins[0][i],pins[1][j]}
        assert order.R[index].zero()
    return order


def profile(order):
    return tuple(tuple(map(interval,field)) for field in (order.t,order.w,order.R)),interval(order.S)


def describe(order):
    groups=Counter(map(frozenset,order.past[198:]))
    return dict(events=len(order.t),relations=sum(map(len,order.past)),
                multiplicities=sorted(groups.values(),reverse=True),
                action=order.S.dec(),peak=order.peak()[1].dec())


def increments(initial):
    # Check by independent one-edge additions that the source reaction increment
    # in either stem depends on its own branch only. Use integer endpoint differences
    # on the common 10^-52 grid, not interval subtraction with lost correlations.
    deltas={}
    for i,j in product(range(3),repeat=2):
        order=build(edges("I")+[(i,j)])
        d=[(b.a-a.a,b.b-a.b) for a,b in zip(initial.R,order.R[:201],strict=True)]
        assert d[198:]==[(0,0)]*3
        deltas[i,j]=d[:99],d[99:198]
    counts=[]
    for side in (0,1):
        for branch in range(3):
            values=[d[side] for pair,d in deltas.items() if pair[side]==branch]
            assert values[0]==values[1]==values[2]
            counts.append(sum(v!=(0,0) for v in values[0]))
    assert counts==[6]*6
    return counts


def main():
    stages=[]
    first=build(edges("I"))
    for phase in range(1,5):
        plus,minus="IICD"[:phase],"ITSR"[:phase]
        a,b=[build(edges(s)) for s in (plus,minus)]
        assert a.past[:201]==b.past[:201]==first.past
        assert profile(a)==profile(b)
        u,v=describe(a),describe(b)
        assert (u==v)==(phase in (1,4))
        stages.append(dict(plus=plus,minus=minus,plus_data=u,minus_data=v,
                           indexwise_equal_t_w_R_S=True))
    assert u["relations"]==4474 and u["events"]==210
    assert u["multiplicities"]==[2]*3+[1]*6
    # Match each new contact by its entire past, uniquely after fixing all 201 old sites.
    f=list(range(201))
    for x in range(201,210):
        y,=[i for i in range(201,210) if b.past[i]==a.past[x]]
        f.append(y)
    assert sorted(f)==list(range(210))
    assert f[201:]==[201,208,206,204,202,209,207,205,203]
    for x,y in enumerate(f):
        assert {f[p] for p in a.past[x]}==b.past[y]
        for field in ("t","w","R"):
            assert interval(getattr(a,field)[x])==interval(getattr(b,field)[y])
    cross=[[sum((f[j]-201)//3==v for j in range(201+3*u,204+3*u))
            for v in range(3)] for u in range(3)]
    assert cross==[[1]*3]*3
    assert len(set(map(interval,a.t[198:])))==len(set(map(interval,a.w[198:])))==1
    result=dict(index_base=0,map_plus_to_minus=f,crossings=cross,
                contact_time=a.t[-1].dec(12),contact_weight=a.w[-1].dec(12),
                static_comparisons=stages,affected_sites_per_branch=increments(first),
                physical_growth="NOT_RUN")
    Path("ordnung.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("PASS N750 | 201 sites fixed | 4474 relations | symmetric t,w,R,S")


if __name__=="__main__":
    main()

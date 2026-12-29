# SPDX-License-Identifier: Apache-2.0
"""N799–802. Reference automaton, overlap pairs, and checks on the original core."""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dynamik as d
from kern import D, Q, Order, L

EDGES = tuple((i,j) for i in range(3) for j in range(3,6))
NAMES = [chr(65+i)+chr(62+j) for i,j in EDGES]
START = (0,)*6


def reference(state, proposal):
    if state == (37,)*6 or not proposal:
        return False
    used = set()
    for e in proposal:
        i,j = EDGES[e]
        if i in used or j in used or state[i]!=min(state[:3]) or state[j]!=min(state[3:]):
            return False
        used.update((i,j))
    return True


def advance(state, proposal):
    z = list(state)
    for e in proposal:
        for i in EDGES[e]:
            z[i] += 1
    return tuple(z)


def states():
    seen = {START}
    todo = deque([START])
    while todo:
        s = todo.popleft()
        for e in range(9):
            if reference(s,[e]):
                t = advance(s,[e])
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
    assert len(seen)==704
    return sorted(seen,key=lambda s:(sum(s),tuple(-i for i in s)))


def core(g=()):
    o = Order()
    o.stem(6)
    o.stem(6)
    for e in g:
        i,j = EDGES[e]
        o.add('X',d.x,[o.pins[0][1+i],o.pins[1][j-2]],bridge=True)
    o.check()
    assert all(len(p)==64 and max(p)<198 for p in o.past[198:])
    assert all(d.small(r) for r in o.R[198:])
    return o


def physics():
    base = core()
    assert max(r.mag() for r in base.R)<25000*D
    cols = []
    for e in range(9):
        o = core([e])
        b = d.diff(o.R[:198],base.R)
        assert d.small(-(o.S-base.S)*(L**2/4096)-d.dV)
        assert sum(not z.zero() for z in b)==12 and d.small(sum(b))
        cols.append(b)
    alpha = d.dV+d.dot(base.R,cols[0])*Q(1,d.k)
    beta = d.dot(cols[0],cols[0])*Q(1,2*d.k)
    assert alpha.b < -620*D and 0<beta.a<beta.b<2*D and d.dV.b<0
    limbs = {}
    for e,b in enumerate(cols):
        assert d.small(d.dV+d.dot(base.R,b)*Q(1,d.k)-alpha)
        for f,c in enumerate(cols):
            j = len(set(EDGES[e]) & set(EDGES[f]))
            assert d.small(d.dot(b,c)*Q(1,d.k)-j*beta)
        for h in EDGES[e]:
            indices = [l for l,r in enumerate(b) if not r.zero() and (l<99)==(h<3)]
            assert len(indices)==6 and d.small(sum(b[l] for l in indices))
            if h in limbs:
                assert set(indices)==limbs[h].keys()
                assert all(d.small(b[l]-limbs[h][l]) for l in indices)
            limbs[h] = {l:b[l] for l in indices}
    assert len(set().union(*limbs.values()))==36
    loads = {}
    for h,vec in limbs.items():
        for n in range(41):
            peak = max((base.R[l]+z*n for l,z in vec.items()),key=lambda x:x.mag())
            assert (peak.mag()<25000*D if n<=37 else peak.a>25000*D)
            if n in (37,38):
                loads[n]=peak.dec()
    ramps = []
    for j,second in enumerate([(2,2),(1,2),(1,1)]):
        t,_ = d.trial(((1,1),second))
        assert t['alpha']==alpha.dec() and t['beta']==beta.dec()
        assert (alpha+(j+2)*beta).b<0
        ramps.append([j,t['gamma'],t['steps'][-1]['T']])
    return dict(alpha=alpha.dec(),beta=beta.dec(),dV=d.dV.dec(),
                loads=loads,ramps=ramps,upper_per_contact=(alpha+77*beta).dec()),alpha,beta


def scan(alpha,beta):
    space = states()
    domain = set(space)
    proposals = []
    for k in range(10):
        for g in combinations(range(9),k):
            internal = sum(len(set(EDGES[e])&set(EDGES[f])) for e,f in combinations(g,2))
            proposals.append((g,internal))
    assert len(proposals)==512
    bins = Counter()
    totals = Counter()
    first = {}
    accepted_by_k,downhill_by_k = [0]*10,[0]*10
    for s in space:
        assert sum(s[:3])==sum(s[3:]) and max(s)-min(s)<=1
        m = min(s)
        for g,internal in proposals:
            k = len(g)
            ref = reference(s,g)
            t = advance(s,g)
            if ref:
                assert t in domain
            old = sum(s[i]+s[j] for i,j in (EDGES[e] for e in g))
            cross = old+internal
            excess = cross-2*k*m
            assert 0<=excess and cross<=76*k
            overload = max(t)>37
            decrease = (alpha.b+beta.b)*k+beta.b*cross<0
            assert decrease==bool(g)
            down = decrease and not overload
            equality = bool(g) and not overload and excess==0
            assert equality==ref
            accepted_by_k[k] += ref
            downhill_by_k[k] += down
            totals['overload'] += overload
            totals['sum_cross'] += cross
            totals['sum_excess'] += excess
            if s==(37,)*6:
                label = 'terminal'
            elif not k:
                label = 'empty_active'
            elif overload:
                label = 'overload_active'
            elif internal:
                label = 'repeated_in_bundle'
            elif old>2*k*m:
                label = 'above_minimum'
            else:
                label = 'accepted'
            bins[label] += 1
            if label not in first:
                first[label] = dict(state=s,proposal=[NAMES[e] for e in g],cross=cross)
    a,b = sum(accepted_by_k),sum(downhill_by_k)
    cases = len(space)*len(proposals)
    assert sum(bins.values())==cases and bins['accepted']==a
    assert bins['repeated_in_bundle']+bins['above_minimum']==b-a
    return dict(states=len(space),cases=cases,accepted=a,rejected=cases-a,empty=len(space),
                downhill=b,downhill_fp=b-a,downhill_fn=0,equality=a,equality_fp=0,equality_fn=0,
                accepted_by_k=accepted_by_k,downhill_by_k=downhill_by_k,**totals),bins,first


def causal(alpha,beta):
    # Same request in two preparations with one earlier, incomparable X.
    req = NAMES.index('AB')
    x,y = [core([NAMES.index(z),req]) for z in ('AA','CC')]
    p = x.past[-1]
    assert p==y.past[-1] and len(p)==64 and 198 not in p
    for i in p|{199}:
        assert x.past[i]==y.past[i] and d.small(x.t[i]-y.t[i]) and d.small(x.w[i]-y.w[i])
    changed = [i for i in sorted(p) if not d.small(x.R[i]-y.R[i])]
    assert len(changed)==6
    assert [reference(advance(START,[e]),[req]) for e in (0,8)]==[False,True]
    s = advance(START,[0,4])
    assert not reference(s,[8,req]) and reference(s,[8]) and reference(advance(s,[8]),[req])
    a,b = core([0,4,8,req]),core([0,4,req,8])
    assert a.past[:200]==b.past[:200] and a.past[200:]==b.past[200:][::-1]
    assert d.small(a.S-b.S) and all(d.small(z) for z in d.diff(a.R,b.R))
    # Every subset at the symmetric start. Check actual static columns and load.
    base = core()
    valid = permitted = 0
    for mask in range(1,512):
        g = [i for i in range(9) if mask>>i&1]
        o = core(g)
        assert max(r.mag() for r in o.R)<25000*D
        assert d.small(-(o.S-base.S)*(L**2/4096)-len(g)*d.dV)
        c = advance(START,g)
        energy = -(o.S-base.S)*(L**2/4096)+(d.dot(o.R,o.R)-d.dot(base.R,base.R))*Q(1,2*d.k)
        assert d.small(energy-alpha*len(g)-beta*Q(sum(t*t for t in c),2))
        valid += 1
        permitted += reference(START,g)
    return dict(ancestors=len(p),changed_final_reactions=changed,
                bundle_end=advance(s,[8,req]),static_nonempty=valid,allowed_first=permitted)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    values,alpha,beta = physics()
    counts,bins,first = scan(alpha,beta)
    print(json.dumps(dict(energy=values,counts=counts,partition=bins,first=first,
                          witnesses=causal(alpha,beta),physical_decider='UNDEFINED'),
                     sort_keys=True,indent=2))

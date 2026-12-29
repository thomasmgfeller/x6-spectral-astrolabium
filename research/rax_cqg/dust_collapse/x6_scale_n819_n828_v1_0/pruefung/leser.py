# SPDX-License-Identifier: Apache-2.0
"""N819–822. Interval certification and direct verification with 208 sites."""
import json
import sys
from pathlib import Path
from itertools import product, combinations
from collections import Counter, defaultdict
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import iv, I, Order, Q, D, r, q, v, ell, A, B, L, C, root

T=(r-9*q+32*ell-16*v)*Q(1,8)
M=A+2*B(T)
TYPES=[(s,i,j) for s in range(3) for i in range(3+s) for j in range(3+s-i)]


def poly(s,i,j):
    a,b,c=2,iv(0),iv(A)
    for n in [1]*(4-2*s)+[2]*s+[0]*j+[-1]*i:
        for layer,t in zip([0,1,2,2,3,3],[r,q,ell,ell,v,v]):
            k=n+layer
            if not 0<=k<4:
                continue
            a+=C[k]
            b+=C[k]*(T-t)
            c+=C[k]*(T-t)**2
    return a,b,c


def solve(key):
    a,b,c=poly(*key)
    info=dict(a=a,b=b.dec(10),c=c.dec(10))
    if (a<=0 and b.b<0) or (a>=2 and b.a>0):
        info['reason']='negative' if a<=0 else 'positive'
        return info,()
    assert key in [(0,2,0),(1,0,2),(1,0,3)]
    assert a<0 or a>2
    def values(h):
        d=(2*h-b)*Q(1,a)
        z=c+2*h**2-(b-2*h)**2*Q(1,a)
        x=M+16*h**2
        return d,z,x,16*x*h-z*(d-h)
    hi=Q(3,2) if a<0 else Q(1,10)
    for h in (iv(0),iv(hi)):
        d,z,x,f=values(h)
        assert d.a>h.b and z.inside(0,L) and x.inside(0,L)
    hstar=root(lambda h:values(h)[3],0,hi,18)
    sols=[]
    for h,mode in [(iv(0),'held'),(hstar,'joint')]:
        d,z,x,f=values(h)
        assert d.a>h.b and z.inside(0,L) and x.inside(0,L)
        assert f.zero() if mode=='joint' else f.b<0
        assert (b+a*d-2*h).zero()
        sols.append((h,d,z,x))
        info[mode]=dict(h=h.dec(12),tZ=(T+d).dec(12),wZ=(z*(1/L)).dec(12),
                        mZ=z.dec(12),mX=x.dec(12),gap=(d-h).dec(12),
                        force=(z*(d-h)).dec(9),residual=(-f).dec(9))
    info['h_interval_1e52']=[hstar.a,hstar.b]
    return info,sols


def matrices():
    rows=[r for r in product(range(4),repeat=3) if sum(r)==3]
    return [a+b+c for a,b,c in product(rows,repeat=3)
            if all(sum(col)==3 for col in zip(a,b,c))]


def edges(m):
    return [(k//3,3+k%3) for k,n in enumerate(m) for _ in range(n)]


def masks(used):
    yield from product(*[('0',) if k in used else ('0','q','r') for k in range(6)])


def clone(base):
    from copy import copy
    o=copy(base)
    for name in ('t','R','w','past','names','warn'):
        setattr(o,name,getattr(base,name).copy())
    return o


def stems():
    o=Order()
    o.stem(6)
    o.stem(6)
    o.check()
    o.rs=o.pins[0][1:]+o.pins[1][1:]
    assert all(o.names[n-1]=='q' for n in o.rs)
    return o


def contact(o,e,h=0):
    return o.add('X',T+h,[o.rs[k] for k in e],bridge=True,late=True)


def extras(o,mask):
    return [o.rs[k]-(x=='q') for k,x in enumerate(mask) if x!='0']


def full(base,pair,mask,sol,initial):
    h,d,z,x=sol
    o=clone(base)
    xs=[contact(o,e,h) for e in pair]
    assert xs==[205,206]
    assert all((o.w[k]*L-x).zero() and (o.R[k]+16*x*h).zero() for k in xs)
    before=o.R.copy()
    p=xs+extras(o,mask)
    idx=o.add('Z',T+d,p,bridge=True,late=True)
    assert idx==207 and (o.w[idx]*L-z).zero() and o.R[idx].zero()
    assert all((o.R[k]-before[k]-z*(d-h)).zero() for k in xs)
    assert all(o.R[k].zero() for k in range(198,205))
    assert all(o.R[k].zero() if h.a else o.R[k].a>0 for k in xs)
    o.check()
    assert all(o.R[k] is base.R[k] for k in o.held+o.targets+[98,197])
    name,peak=o.peak()
    assert peak.mag()<25000*D or min(abs(peak.a),abs(peak.b))>25000*D and not peak.zero()
    return dict(peak=peak.dec(7),site=name,load_ok=peak.mag()<25000*D,
                changed_stem_reactions=sum(not (l-u).zero() for l,u in zip(o.R[:198],initial.R[:198])))


def geometry(o,pair_ids,mask,key):
    p=set(pair_ids+extras(o,mask))
    ancestors=p.union(*(o.past[k] for k in p))
    assert all(not (o.past[k]&p) for k in p)
    assert ancestors.intersection(range(198,207))==set(pair_ids)
    counts=dict.fromkeys(ancestors,0)
    for k in ancestors:
        for u in o.past[k]:
            counts[u]+=1
    nums=Counter(counts.values())
    n=[nums[i] for i in range(4)]
    a,b,c=0,iv(0),iv(A)
    for u,k in counts.items():
        if k<4:
            assert u not in o.old_ids|o.target_ids
            a+=C[k]
            b+=C[k]*(T-o.t[u])
            c+=C[k]*(T-o.t[u])**2
    aa,bb,cc=poly(*key)
    assert aa==a and (bb-b).zero() and (cc-c).zero()
    return dict(new_layers=n,ancestors=len(ancestors),
                bracket=-377+1-sum(x*y for x,y in zip(C,n)))


def main():
    space=matrices()
    assert len(set(space))==len(space)==55
    data,solutions={},{}
    for key in TYPES:
        data[key],solutions[key]=solve(key)
    profiles={}
    counts=Counter()
    candidates=defaultdict(set)
    outcomes=defaultdict(set)
    checks=Counter()
    total=Counter()
    root_order=stems()
    for m in space:
        cells=edges(m)
        initial=clone(root_order)
        ids=[contact(initial,e) for e in cells]
        initial.check()
        assert all(initial.R[k].zero() for k in ids) and initial.peak()[1].mag()<25000*D
        d=sum(comb(n,2) for n in m)
        by_s=Counter()
        for u,w in combinations(range(9),2):
            pair=[cells[u],cells[w]]
            used=set().union(*pair)
            s=4-len(used)
            by_s[s]+=1
            assert len(initial.past[ids[u]]&initial.past[ids[w]])==38+13*s
            base=clone(root_order)
            for k,e in enumerate(cells):
                if k not in (u,w):
                    contact(base,e)
            for mask in masks(used):
                key=s,mask.count('q'),mask.count('r')
                counts[key]+=1
                candidates[mask].add(s)
                row=data[key]
                # The induced past of Z contains no other X. Cache by actual edges and mask.
                local=(tuple(pair),mask)
                if local not in profiles:
                    profiles[local]=geometry(initial,[ids[u],ids[w]],mask,key)
                g=profiles[local]
                assert row.setdefault('geometry',g)==g
                for mode,sol in zip(('held','joint'),solutions[key]):
                    ans=full(base,pair,mask,sol,initial)
                    assert row[mode].setdefault('direct',ans)==ans
                    checks[mode]+=1
                    if ans['load_ok']:
                        total[mode]+=1
                        if mode=='joint':
                            outcomes[mask].add(s)
        assert by_s==Counter({0:18+d,1:18-2*d,2:d})
    assert set(counts)==set(TYPES)
    for key,n in counts.items():
        s,i,j=key
        assert n==counts[s,0,0]*comb(2+s,i)*comb(2+s-i,j)
        data[key]['count']=n
    assert sum(counts[s,0,0] for s in range(3))==1980
    return dict(types={''.join(map(str,t)):row for t,row in data.items()},
                profiles=len(profiles),configs=sum(counts.values()),masks=len(candidates),
                multi_input_masks=sum(len(x)>1 for x in candidates.values()),
                admitted_masks=len(outcomes),multi_output_masks=sum(len(x)>1 for x in outcomes.values()),
                solves=checks,load_ok=total)


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))

# SPDX-License-Identifier: Apache-2.0
"""N729–738. An ideal acknowledgement protocol, no physical clock."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import defaultdict, Counter
from pathlib import Path
import json

B = (0,1,2)
empty = (0,)*6
stop = (37,)*6
def choices(s):
    return [tuple(i for i in ids if s[i]==min(s[k] for k in ids) and s[i]<37)
            for ids in (B,(3,4,5))]

def propose(s, g):
    a,b=choices(s)
    used=set(sum(g,()))
    ok=bool(g) and len(used)==2*len(g) and all(i in a and j in b for i,j in g)
    return (ok,tuple(x+int(ok and i in used) for i,x in enumerate(s)))

def serial():
    layer={empty: F(1)}
    seen=set()
    pending=0
    widths=[]
    for t in range(112):
        assert sum(layer.values())==1
        assert set(layer.values())=={F(1,len(layer))}
        widths.append(len(layer))
        nxt=defaultdict(F)
        for s,p in layer.items():
            assert s not in seen and sum(s[:3])==sum(s[3:])==t
            assert propose(s,())==(False,s)
            seen.add(s)
            a,b=choices(s)
            if t==111:
                assert s==stop and not (a or b)
                continue
            assert len(a)==len(b)==3-t%3
            for i,j in product(a,b):
                pending+=1
                ok,u=propose(s,((i,j),))
                assert ok
                if t%3!=2:
                    assert not propose(u,((i,j),))[0]
                # Signal h is the actual outcome, not an independent command.
                for h in (0,1):
                    plant=u if h else s
                    for ack in (None,h):
                        reader=u if ack else s
                        ready=ack is not None
                        if ready:
                            assert reader==plant
                        elif h:
                            assert reader!=plant
                nxt[u]+=p/F(len(a)*len(b))
        layer=nxt
    assert len(seen)==704 and pending==1998
    orders=Counter()
    def visit(s,path):
        if len(path)==3:
            orders[tuple(j-3 for i,j in sorted(path))]+=1
            return
        for pair in product(*choices(s)):
            ok,u=propose(s,(pair,))
            assert ok
            visit(u,path+[pair])
    visit(empty,[])
    assert len(orders)==6 and set(orders.values())=={6}
    return sorted(seen),dict(widths=widths,pending=pending,ordered=sum(orders.values()),
                             by_match=sorted(orders.values()))

def memory(states):
    gs=[tuple(zip(i,j)) for n in (1,2,3) for i in combinations(B,n)
        for j in permutations((3,4,5),n)]
    assert len(gs)==33
    ids={s:i for i,s in enumerate(states)}
    transitions=[[(ok,ids[u]) for ok,u in (propose(s,g) for g in gs)] for s in states]
    def refine(n):
        cls=[0]*len(states)
        record=[]
        for d in range(1,113):
            codes={}
            c=[]
            for edges in transitions:
                val=tuple((ok,cls[i]) for ok,i in edges[:n])
                c.append(codes.setdefault(val,len(codes)))
            record.append(len(codes))
            if len(codes)==len(states):
                return record
            cls=c
        raise AssertionError("no separation")
    full,single=refine(33),refine(9)
    assert full==[1+19*d for d in range(1,38)]
    assert len(single)==109
    return dict(all=full,single=single,bits=(len(states)-1).bit_length())

def reliability():
    out=[]
    for p,q in ((F(1),F(0)), (F(1,2),F(0)), (F(1),F(1,100)), (F(1,2),F(1,100))):
        # Conditional on entering an attempt. Loss on either outcome halts.
        r=p*(1-q)/(1-(1-p)*(1-q))
        hit=F(1)
        for k in range(111):
            z=r*hit
            assert z==(1-q)*(p*hit+(1-p)*z)
            hit=z
        assert hit==r**111
        out.append(dict(p=str(p),q=str(q),one=str(r),finish=str(hit)))
    return out

def phases():
    # Columns A,B. Rows X,Y. Actual matrix = entries / sqrt(2).
    # Test fourth roots on vertices and the optional negative edge BY.
    I,T,S,C=(0,1,2),(0,2,1),(1,0,2),(1,2,0)
    def swap(p):
        return (p[0],p[2],p[1])
    assert (swap(I),swap(T),swap(C))==(T,I,S)
    assert sorted((I,S))==sorted((S,I))
    assert sorted((swap(I),swap(C)))==sorted((S,T))
    units=(1,1j,-1,-1j)
    rows=[]
    for sign in (1,-1):
        n=0
        for a,b,x,y in product(units,repeat=4):
            xa,xb,ya,yb=x/a,x/b,y/a,sign*y/b
            loop=xa*yb*(xb*ya).conjugate()
            inner=(xa.conjugate()*xb+ya.conjugate()*yb)/2
            assert loop==sign and abs(inner)==(1+sign)//2
            n+=1
        rows.append(dict(edge=sign,vertex_tests=n,loop_unscaled=sign,loop_normalized=str(F(sign,4)),abs_overlap=(1+sign)//2))
    return rows

def probes():
    # Transmission amplitudes t = x + iy; eval at 0,1 and exp(i pi/3).
    triplets=[]
    for x,y2 in [(F(0),F(0)),(F(1),F(0)),(F(1,2),F(3,4))]:
        d,b,l=((1-x)**2+y2)/4,((1+x)**2+y2)/4,(1-x*x-y2)/2
        assert d+b+l==1
        triplets.append(dict(real_t=str(x),imaginary_squared=str(y2),
                             dark=str(d),bright=str(b),lost=str(l)))
    assert triplets[0]['dark']==triplets[2]['dark'] and triplets[0]['lost']!=triplets[2]['lost']
    return triplets

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    states,a=serial()
    data=dict(serial=a,phases=phases(),memory=memory(states),reliability=reliability(),
              dark_bright_lost=probes(),physical_loop="NOT_RUN",P3="HOLD")
    Path("folge.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\n",encoding="utf8")

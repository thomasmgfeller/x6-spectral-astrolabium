# SPDX-License-Identifier: Apache-2.0
import json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from kern import Q,D,L,iv,I,Order
from itertools import product

class Pair(Order):
    def add(self,name,t,*args,**kw):
        return super().add(name,Q(5,2) if name=='r' else t,*args,**kw)
    def __init__(self):
        super().__init__()
        for _ in range(2): self.stem(6)
        self.check()
        self.before=self.R.copy()
        self.arms=[a for pin in self.pins for a in pin[1:]]
    def append(self,j,i,b,omit=None):
        z=roots[f'2,{j},0']
        def val(k):
            l,h=map(Q,z[k])
            return I(iv(l).a,iv(h).b)
        X=self.add('X',val('x'),[self.arms[i],self.arms[3+b]])
        Y=self.add('Y',val('y'),[X]+[r for a,r in enumerate(self.arms) if a not in (i,3+b,omit)])
        assert len(self.past[Y]-self.past[X])>j
        for a in (X,Y):
            assert self.R[a].zero() and self.R[a].mag()<D//10**10
            assert (self.w[a]*L-val('m'+self.names[a])).zero()
roots=json.loads((here/'gegenprobe.json').read_text())['roots']
def front(j,extra):
    g=Pair()
    g.append(j,0,0,2 if j==3 else None)
    # Evaluate the half derivative twice directly from column reactions.
    from kern import C
    parents=[199]+([g.arms[2]] if extra else [])
    anc=set(parents).union(*(g.past[a] for a in parents))
    coeff={a:C[k] for a in sorted(anc) if (k:=sum(a in g.past[b] for b in anc))<4}
    slope=sum(coeff.values())
    start=sum(z*(g.t[199]-g.t[a]) for a,z in coeff.items())
    assert slope<0 and start.b < -28*D
    for d in (Q(1,1000),1):
        u=g.add('U',g.t[199]+d,parents)
        assert (g.R[u]+L*g.w[u]*(start+d*slope)).zero()
    return [j,extra,start.dec(6),slope]

def run():
    table=[front(3,False),front(3,True),front(4,False)]
    ans={}
    for j in (3,4):
        g=Pair()
        g.append(j,0,0,2 if j==3 else None)
        a,b,c=[g.R[t-4]-g.before[t-4] for t in g.arms[:3]]
        assert (c-(b if j==4 else 0)).zero()
        total=2*a+j*b
        assert total.a>(2670 if j==3 else 2048)*D
        if j==4:
            assert a.a>642*D and b.a>190*D
        ans[j]=[a.dec(6),b.dec(6),total.dec(6)]
    assert all(g.before[t-4].inside(-2065,-2064) for t in g.arms)
    assert 80*2048>6*27065 and 78*2048+2670>6*27065
    assert 27*642+52*190>27065
    rows=[]
    for cycle in (1,3):
        g=Pair()
        for n in range(1,80):
            i=(n-1)%cycle
            g.append(4,i,i)
            g.check()
            assert all(g.R[t] is g.before[t] for t in g.held+g.targets+[98,197])
            assert all(z.zero() and z.mag()<D//10**10 for z in g.R[198:])
            name,peak=g.peak()
            if peak.mag()>25000*D:
                assert name=='l' and peak.a>25000*D
                break
            assert peak.mag()<25000*D
            last=peak.dec(6)
        assert n==(43 if cycle==1 else 79)
        rows.append(dict(cycle=cycle,accepted=n-1,peak_last=last,peak_fail=peak.dec(6)))
    return dict(front=table,increments=ans,series=rows)
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))

# SPDX-License-Identifier: Apache-2.0
"""Explorative Synthese N337. Unzentrierter Rang und lokale Zeitskala."""
from pathlib import Path
import sys
from itertools import combinations
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kern import Order, Q, I, D, band, r

class Ranked(Order):
    def add(self,name,time,*args,**kw):
        if name=='r':time=band(r+self.mark*Q(1,10000),self.error/5)
        return super().add(name,time,*args,**kw)

def candidates(blocks,width):
    assert all(a%width==0 for a in blocks)
    return [(i,j) for i,j in combinations(range(len(blocks)),2)
            if blocks[i]!=blocks[j] and blocks[i]//(2*width)==blocks[j]//(2*width)]

def run(marks,error=Q(0)):
    g=Ranked()
    g.error=error
    sizes=set()
    packages=[]
    def send(parents,last=False):
        z=I(max(g.t[i].a for i in parents),max(g.t[i].b for i in parents))
        return [g.add('T',z+band(a*duration/4,error),parents,late=True,bridge=True)
                for a in ([4] if last else range(1,5))]
    for mark in marks:
        g.mark=mark
        g.stem(6)
        p,*rs=g.pins[-1]
        stages=set().union(*(g.past[i] for i in rs))
        for e in g.past[p].difference(*(g.past[i] for i in g.past[p])):
            f,=[i for i in stages if e in g.past[i] and not g.past[i]&{j for j in stages if e in g.past[j]}]
            gap=g.t[f]-g.t[e]
            assert gap.a==gap.b
            sizes.add(Q(gap.a,D))
        duration,=sizes
        packages.append(send(g.pins[-1]))
    def decode(packet,width):
        # In diesem Angebot sind genau die r im Zeitband [1.79,1.82].
        past=g.past[packet[0]]
        assert all(g.past[j]==past for j in packet)
        roles=[i for i in past if g.t[i].inside('1.79','1.82')]
        assert all(g.names[i]=='r' for i in roles)
        tally=Counter()
        for i in roles:
            diff=(g.t[i]-r)*10000
            a=round(Q(diff.a,D))
            assert (diff-a).inside('-0.5','0.5')
            tally[a]+=1
        u=min(tally)
        assert tally==Counter({i:3 for i in range(u,u+width)})
        return u
    w=1
    offers=0
    while w<len(marks):
        blocks=[decode(p,w) for p in packages]
        matches=candidates(blocks,w)
        assert Counter(i for pair in matches for i in pair)==Counter(range(len(blocks)))
        offers+=len(blocks)*(len(blocks)-1)//2
        packages=[send(packages[i]+packages[j],2*w==len(marks)) for i,j in matches]
        w*=2
    (end,),=packages
    g.check()
    assert set(g.targets)<=g.past[end] and len(g.t)==107*w-7
    assert g.peak()[1].mag()<25000*D and g.t[end].b*2<11*D
    return g,offers,end

assert len(candidates([0,1,1,3],1))==2 # Beide Angebote greifen auf dieselbe Null zu.
assert candidates([0,0,2,2],1)==[]
print('negative',candidates([0,1,1,3],1),candidates([0,0,2,2],1))
print('K N offers peak S end ceilingJitter endUpperMicro')
for k in (2,4,8,16,32,64,128):
    a,o,e=run(range(k))
    b,u,f=run(list(reversed(range(k))),Q(1,10000))
    assert o==u and (a.S-b.S).zero() and (a.t[e]-b.t[f]).zero()
    print(k,len(a.t),o,a.peak()[1].dec(6),a.S.dec(6),a.t[e].dec(8),
          (b.peak()[1].mag()+D-1)//D,-(-b.t[f].b*10**6//D))

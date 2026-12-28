# SPDX-License-Identifier: Apache-2.0
from collections import Counter,defaultdict
from itertools import permutations, combinations
from pathlib import Path
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kern import Order,D,L

M=(0,1,1,2,3)
V=tuple(range(5))
def pairs(order):
    for n,u in enumerate(order):
        for v in order[:n]:
            if abs(M[u]-M[v])==1:
                yield tuple(sorted((u,v)))
def greedy(seq,replay=False):
    deg=[0]*5
    keep=[]
    for a,b in seq:
        if max(deg[a],deg[b])<2 and (replay or (a,b) not in keep):
            keep.append((a,b))
            deg[a]+=1
            deg[b]+=1
    return tuple(sorted(keep))
def choice(seq,marks=M):
    memory=[set() for _ in marks]
    for a,b in seq:
        memory[a].add(b)
        memory[b].add(a)
    def accepts(a,b):
        return sum(marks[i]>=marks[b] for i in memory[a])<=2
    return tuple(sorted((a,b) for a,b in set(seq) if accepts(a,b) and accepts(b,a)))
def shape(edges):
    deg=[0]*5
    label=list(V)
    for u,v in edges:
        deg[u]+=1
        deg[v]+=1
        label=[label[u] if x==label[v] else x for x in label]
    return len(set(label)),max(deg)
def name(edges):
    return '-'.join('ABCDE'[a]+'ABCDE'[b] for a,b in edges)
E=tuple(sorted(pairs(V)))
F=choice(E)
assert name(E)=='AB-AC-BD-CD-DE'
assert name(F)=='AB-AC-DE'
hist=Counter()
for p in permutations(V):
    seq=list(pairs(p))
    assert tuple(sorted(seq))==E and shape(seq)==(1,3)
    direct=greedy(seq)
    hist[direct]+=1
    assert choice(seq)==F
    assert choice(seq+seq)==F
    marks=[0]*5
    for i in V: marks[p[i]]=M[i]
    def perm(edges):
        return tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in edges))
    assert choice(perm(E),marks)==perm(F)
    print('N339', ''.join('ABCDE'[j] for j in p), name(direct),*shape(direct))
assert sum(n for e,n in hist.items() if shape(e)==(1,2))==80
assert sum(n for e,n in hist.items() if shape(e)==(2,2))==40
for e,n in sorted(hist.items()): print('N340',name(e),n,*shape(e))
print('N341',name(F),*shape(F))
allsets=[frozenset(t) for n in range(6) for t in combinations(E,n)]
assert len(allsets)==32
assert all((A|B)|C==A|(B|C) and A|B==B|A and A|A==A for A in allsets for B in allsets for C in allsets)
assert all(any((e in A)!=(e in B) for e in E) for A,B in combinations(allsets,2))
assert len({choice(s) for s in permutations(E)})==1
for i in V:
    k=sum(i in e for e in E)
    print('N342','ABCDE'[i],k,2**k)
print('N343', name(greedy([E[0],*E],True)),name(choice([E[0],*E])))
assert greedy([E[0],*E],True).count(E[0])==2
assert choice([E[0],*E])==F
assert choice(E[:-1])==E[:-1] and not set(E[:-1])<=set(F)
print('N344',name(choice(E[:-1])),name(F))

def build(m,extra='',buffer=False):
    g=Order()
    for _ in V: g.stem(6)
    base=g.R.copy()
    S0=g.S
    links=[]
    def add(role,time,parents):
        j=g.add(role,time,parents,late=True,bridge=True)
        links.extend((i,j) for i in parents)
        return j
    step=Q(1,256)
    clock=Q(24,5)
    pins=g.pins
    if buffer:
        pins=[[add('P',g.t[group[0]]+h*step,group) for h in range(1,5)] for group in pins]
    cells={e:[add('W',clock,[i for u in e for i in pins[u]]) for _ in range(m)] for e in E}
    readers=[add('T',clock+step,[j for e in E if a in e for j in cells[e]]) for a in V]
    outs=F+({'':(),'double':(F[0],),'swap':()}[extra])
    if extra=='swap': outs=(F[0],F[0],F[2])
    for a,b in outs:
        add('O',clock+2*step,[readers[a],readers[b]])
    assert len(links)==80*buffer+50*m+2*len(outs)
    assert len(g.t)==20*buffer+500+5*m+len(outs)
    assert sum(g.R).zero() and all(x is g.R[i] for i,x in zip(g.held,g.base))
    assert all(g.R[i].zero() and g.R[i].mag()<D//10**13 for i in g.targets)
    if not g.warn: g.check()
    k=max(range(len(g.t)),key=lambda j:g.R[j].mag())
    j=max(range(len(base)),key=lambda j:(g.R[j]-base[j]).mag())
    passed=not g.warn and g.R[k].mag()<25000*D
    print('buffer' if buffer else 'model',m,extra or 'clean',clock,len(g.t),len(links),len(g.warn),min(g.w,key=lambda z:z.a).dec(8),max(g.w,key=lambda z:z.b).dec(8),g.names[k],g.R[k].dec(8),g.names[j],(g.R[j]-base[j]).dec(8),(g.S-S0).dec(8),g.S.dec(8),int(passed))
    if buffer and m==1:
        assert g.names[k]=='l' and all(z.mag()<24000*D for z,n in zip(g.R,g.names) if n!='l')
        rb,rc=(g.R[readers[i]] for i in (1,2))
        increment=g.w[525]*L*step
        assert (rb-rc-increment*{'':0,'double':1,'swap':2}[extra]).zero()
        print('reader',extra or 'clean',(rb-rc).dec(10),increment.dec(10))
        # Conserved auxiliary units from the four pins of each stem.
        bal=Counter({i:4 for grp in g.pins for i in grp})
        for a,b in links:
            units=4 if g.names[b]=='T' else 1
            assert bal[a]>=units
            bal[a]-=units
            bal[b]+=units
        totals={r:sum(u for i,u in bal.items() if g.names[i]==r) for r in 'PWTO'}
        assert totals==dict(P=40,W=0,T=40-2*len(outs),O=2*len(outs))
        assert sum(bal.values())==80
        print('flow',extra or 'clean',totals)
        rows=defaultdict(list)
        for i,(role,weight,reaction) in enumerate(zip(g.names,g.w,g.R)):
            old=base[i] if i<len(base) else 0
            rows[role,weight.dec(8),reaction.dec(8),(reaction-old).dec(8)].append(i)
        for row,ids in rows.items():
            print('vector',extra or 'clean',*row,','.join(map(str,ids)))
    return passed,[(w.a,w.b) for w in g.w],(g.S.a,g.S.b),g.R[k].dec(8),[z.dec(8) for z in g.R]

for buffered in (False,True):
    for m in range(1,5):
        clean,doubled,swap=[build(m,mode,buffered) for mode in ('','double','swap')]
        assert all(run[0]==buffered for run in (clean,doubled,swap))
        assert clean[1:4]==swap[1:4]
        assert doubled[2]!=clean[2]
        if buffered and m==1:
            assert clean[-1]!=swap[-1]
            print('change',[(i,a,b) for i,(a,b) in enumerate(zip(clean[-1],swap[-1])) if a!=b])

from fractions import Fraction as Q
from pathlib import Path
import runpy
if not __debug__: raise SystemExit('Run without optimization')
model=runpy.run_path(str(Path(__file__).resolve().parents[1]/'n25/test.py'))
pendulum=[(0,1),(1,1),(2,-1),(1,-1)]
start=(0,pendulum[0])
def advance(z,t):
    w,(x,v)=z
    for _ in range(t):
        w=(w+1)%5
        x+=v
        if x in (0,2): v=-v
    return w,(x,v)
def direct(t):
    return t%5,pendulum[t%4]
def audit():
    for i in range(33):
        assert advance(start,i)==direct(i)
        for j in range(i+1):
            assert advance(advance(start,j),i-j)==direct(i)
    assert len(set(map(direct,range(20))))==20 and direct(20)==start
    # A missed pendulum update can masquerade as a different elapsed tick.
    assert (direct(1)[0],direct(0)[1])==direct(16)
    for r in (1,2,4,8):
        samples=[direct(r*j) for j in range(5)]
        print('refinement',r,'distinct readings at boundaries',len(set(samples)),
              'max identical-reading separation',max(t//20*20 for t in range(4*r+1)), 'ticks')
    durations=[(Q(1),Q(1)+a,Q(1)-a,Q(1)) for a in (Q(-1,2),Q(1,2))]
    assert all(sum(d)==4 and sum(d[:3])==3 for d in durations)
    assert [sum(d[:2]) for d in durations]==[Q(3,2),Q(5,2)]
    return durations
def carry(m,d):
    par,L=model['grow'](m,d)
    graphs,ports,born=model['reconstruct'](par,L)
    for k in range(2):
        B=[]
        for g in graphs[:5]:
            inside={v for v in g if (len(g[v])>2 if k else len(g[v])!=2)}
            B.append({born[frozenset((v,w))] for v in inside for w in g[v]-inside})
        if not B[0]:continue
        images=[]
        for j in range(4):
            succ={x:[y for y in B[j+1] if x in par[y]] for x in B[j]}
            if not all(len(z)==1 for z in succ.values()):break
            nxt={x:z[0] for x,z in succ.items()}
            if set(nxt.values())!=B[j+1] or len(nxt)!=len(B[j+1]):break
            images.append(nxt)
        if len(images)<4:continue
        for x in B[0]:
            for r in (1,2,4,8):
                v=x
                state=start
                for j,move in enumerate(images,1):
                    select=model['kernels'](v,graphs[j],ports)[2]
                    z,=select
                    assert select[z]==1 and move[v]==born[frozenset((v,z))]
                    v=move[v]
                    state=advance(state,r)
                    assert state==direct(j*r)
        yield k,len(B[0])
audit()
counts=[0,0]
paths=[0,0]
for m in [12,24,48,96]:
    for d in range(m-3):
        for k,num in carry(m,d):
            counts[k]+=1
            paths[k]+=num
assert counts==[136,140]
print('four-step cases',counts,'tracer tracks',paths,'total',sum(paths))
print('PASS | phase repeat 20 | half-width at rank 2 = 1/2 | P3 HOLD')

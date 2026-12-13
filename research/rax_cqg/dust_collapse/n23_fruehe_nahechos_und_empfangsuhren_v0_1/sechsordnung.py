"""Die sechs frühen, winkelmarkierten Streuer und sechs Stationsrückläufe als N35-Ordnung."""
from lichtordnung import propagate
from sechsstrahl import TILTS,DAQ,SETS
from nahecho import leg,direction,shot_order,dot


def build(t,p,old,r,shift,g):
    I=g.I
    s=t[17];o=[q-h for q,h in zip(p[17],shift,strict=True)]
    rel=set(old);lengths=[];times=t.copy()
    ns=[];rings=[]
    for j,(tilt,angles) in enumerate(zip(TILTS,SETS,strict=True)):
        d=direction(I(tilt-DAQ,tilt+DAQ))
        for u,v in angles:
            n=[u*d[0],v*d[0],d[2]]
            e=leg(o,s,n,I(r),g)
            shot=shot_order(t,p,s,e,n,old,g)
            offset=len(times)-23
            rel.update((i if i<23 else i+offset,b if b<23 else b+offset) for i,b in shot-old)
            times.extend([s+e,s+2*e]);lengths.append(e);ns.append(n);rings.append(j)
    for i,first in enumerate(lengths):
        for j,second in enumerate(lengths[i+1:],i+1):
            # Earlier near root decreases strictly with n·(C-P); true for an exterior emitter.
            # The common vertical component cancels within a ring.
            if rings[i]==rings[j]:
                toward=-dot(o[:2],[ns[i][a]-ns[j][a] for a in range(2)])
            else:
                toward=second-first
            assert toward.l*toward.h>0
            earlier,later=(i,j) if toward.l>0 else (j,i)
            rel.update([(23+2*earlier,24+2*later),(24+2*earlier,24+2*later)])
    assert len(times)==35 and len(lengths)==6
    assert all((a,d) in rel and a!=d for a,b in rel for c,d in rel if b==c)
    G=propagate(rel,35)
    for i in range(6):
        c,q=23+2*i,24+2*i
        assert G[c][17]*G[q][c]==1
        for j in range(6):
            earlier=24+2*j
            if (earlier,q) in rel:
                assert G[c][17]*G[earlier][c]==0
    return times,rel

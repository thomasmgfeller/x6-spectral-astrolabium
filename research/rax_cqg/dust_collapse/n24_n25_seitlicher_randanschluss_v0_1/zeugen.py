"""Nonnegative combinations of necessary upper/lower bounds on every free clock equation."""
from fractions import Fraction as F
from quellen.brueche import I
from quellen.modell import POS,FREE

def inequalities(edges,y,w,family,bchoice):
    # G_i(w) = A_i w + c_i. Bound both signs on the same unknown weights.
    clocks=(*FREE,*range(23,23+len(family)))
    variables=(*POS,*range(23,23+len(family)))
    times=[*y,*(t for t,m,k in bchoice)]
    wrange=[I(0,1) for _ in POS]+[m for t,m,k in bchoice]
    ci={s:i for i,s in enumerate(clocks)}
    wi={s:i for i,s in enumerate(variables)}
    mat=[[I() for _ in variables] for _ in clocks]
    const=[I() for _ in clocks]
    for (a,b),k in edges.items():
        v=k*(times[b]-times[a])
        for i,sign in ((a,1),(b,-1)):
            if i not in ci: continue
            row=ci[i]
            if b in wi: mat[row][wi[b]]+=sign*v
            elif b in (7,8,9,10,0,1,2,3): const[row]+=sign*v*w[b]
    lhs=[];rhs=[]
    for row,c in zip(mat,const,strict=True):
        for sign in (1,-1):
            lhs.append([(sign*v).l for v in row])
            rhs.append((sign*c).l)
    return lhs,rhs,wrange

def objective(lhs,rhs,weights,dual):
    assert len(dual)==len(lhs) and all(v>=0 for v in dual)
    constant=sum(q*c for q,c in zip(dual,rhs))
    coeff=[sum(q*v for q,v in zip(dual,col)) for col in zip(*lhs)]
    return constant+sum(min(c*w.l,c*w.h) for c,w in zip(coeff,weights))

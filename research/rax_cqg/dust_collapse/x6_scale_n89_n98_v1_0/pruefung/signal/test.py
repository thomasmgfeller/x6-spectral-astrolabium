# SPDX-License-Identifier: Apache-2.0
"""Exact two-way pulse control. No external inputs or random seed."""
from fractions import Fraction as Q
from itertools import product
assert __debug__

def history(m, lag, end):
    """Strict past sets. The clock stations start after the joint arm cut."""
    past, time = {}, {}
    def add(v, t, *parents):
        past[v] = set(parents).union(*(past[p] for p in parents))
        time[v] = Q(t)
        assert all(time[x] < t for x in past[v])
    prev = []
    for v, t in enumerate([Q(-5,4), 0, 1, 2, 3]):
        add(v, t, *prev)
        prev = [v]
    for b in range(m):
        for j in range(1, 5):
            add((b,j), 3+j, (b,j-1) if j>1 else 4)
    for n in range(end+1):
        for side, other in [('A','B'),('B','A')]:
            parents = [(side,n-1)] if n else [(b,4) for b in range(m)]
            parents.extend((other,r) for r in range(n) if r+(lag if r else 3)==n)
            add((side,n), 7+Q(n+1,16), *parents)
    return past,time

def weights(past,time,u):
    t = dict(time)
    t[4] += u
    U, R, flux = {}, dict.fromkeys(t,Q(0)), Q(0)
    for v in list(t)[4:]:
        col = {}
        for x in past[v]:
            count = sum(x in past[y] for y in past[v])
            if count < 4:
                col[x] = [1,-9,16,-8][count]*(t[v]-t[x])
        if isinstance(v,tuple) and v[0] in ('A','B'):
            assert 4 not in col
        U[v] = Q(137,2)+sum((t[v]-t[x])*c for x,c in col.items())
        assert 0<U[v]<Q(4096*137,1062)
        for x,c in col.items():
            R[x] += c*U[v]
            R[v] -= c*U[v]
            if isinstance(v,tuple) and v[0] in ('A','B') and isinstance(x,tuple) and type(x[0])==int:
                flux += c*U[v]
    assert sum(R.values())==0
    assert sum(R[v] for v in R if not isinstance(v,tuple) or type(v[0])==int)==flux
    return U,R,flux

def receive(P,side,n):
    other = 'A' if side=='B' else 'B'
    return min(j for tag,j in (x for x in P if isinstance(x,tuple))
               if tag==other and (side,n) in P[tag,j])

def run(m,d):
    P,t=history(m,d,14)
    small,ts=history(m,d,10)
    assert all(P[x]==small[x] and ts[x]==t[x] for x in small)
    for x in P:
        if isinstance(x,tuple) and x[0] in ('A','B'):
            side,n=x
            if n<=10:
                assert receive(P,side,n)==n+(d if n else 3)
    for u in [Q(-1,100), Q(0), Q(1,200), Q(1,100)]:
        U,R,F=weights(P,t,u)
        old,_,_=weights(small,ts,u)
        assert all(old[x]==U[x] for x in old)
        assert R[4]==99-18*u-m*(Q(99,2)+7306*u-3561*u*u+402*u**3)
        if u==0:
            assert R['A',14]==R['B',14]!=0
            load=R['A',14]
            lo=min(U[x] for x in U if isinstance(x,tuple) and isinstance(x[0],str))
            assert all(4 not in P[x] or sum(4 in P[y] for y in P[x])>=4
                       for x in U if isinstance(x,tuple) and isinstance(x[0],str))
            cut=F
            if d==3:
                for tag in ("A","B"):
                    V = [U[tag,i] for i in range(15)]
                    ratio=(V[4]+V[5])/(V[1]+V[2])
                    assert ratio==Q(17782,17519-3422*m)
                    assert len(set(V[4:]))==1
    for a,b in [('A','B'),('B','A')]:
        r=[receive(P,a,i) for i in (0,2,4)]
        echo=[receive(P,b,j) for j in r]
        assert r==[3,2+d,4+d] and echo==[3+d,2+2*d,4+2*d]
        assert all(receive(small,a,i)==j and receive(small,b,j)==z
                   for i,j,z in zip([0,2],r,echo))
        assert Q(r[2]-r[1],2)==1
    print('M',m,'d',d,'min Uobs',lo,'cut',cut,'last R/k',load,
          'arrivals',r,'echoes',echo)
    return Q(r[1]-r[0],2),Q(echo[0],2),Q(echo[1]-2,2)

values={(m,d):run(m,d) for m,d in product(range(1,4),range(2,5))}
for s in (-1,0,1):
    for j in range(101):
        p=Q(j,100)
        probs={1:p/2,2:1-p,3:p/2}
        assert sum(probs.values())==1 and sum(m*v for m,v in probs.items())==2
        rows={m:values[m,3+s*(m!=2)] for m in probs}
        mean=lambda i:sum(probs[m]*row[i] for m,row in rows.items())
        assert (mean(0),mean(1),mean(2))==(1+s*p/2,3+s*p/2,3+s*p)
        assert sum(probs[m]/row[0] for m,row in rows.items())==1-p+p*Q(2,2+s)
print('PASS N91/93-96 | 9 orders, 303 ensembles | conditional timing only')

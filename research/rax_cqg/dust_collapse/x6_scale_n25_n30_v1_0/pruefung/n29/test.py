from fractions import Fraction as Q
from itertools import product,combinations
from math import sqrt
if not __debug__: raise SystemExit('Run without optimization')
def powers(s,x):
    m=s*s
    R3=1000*(1-s*x/4)**2
    return R3**2,(2*m)**3/R3,m**6/R3**4
def test(rows,e,n):
    def ok(i,j):
        return all(max(a,b)*(1-e)**6<=min(a,b)*(1+e)**6 for a,b in zip(rows[i][:n],rows[j][:n]))
    pairs=list(combinations(range(3),2))
    edges=[(i,j) for i,j in pairs if not ok(i,j)]
    for k in [1,2,3]:
        allowed=[p for p in product(range(k),repeat=3) if all(p[i]!=p[j] for i,j in edges)]
        if allowed:break
    clique=max(len(b) for l in [1,2,3] for b in combinations(range(3),l) if all(ij in edges for ij in combinations(b,2)))
    assert k==clique
    return k,''.join(str(i) for i in min(allowed))
print('x | R v_abs a_abs per M | radius 2.5%, 5%, 10% | triple 5% (states,example)')
counts=[]
for j in range(5):
    x=Q(j,4)
    assert powers(Q(0),x)==(10**6,0,0)
    rows=[powers(s,x) for s in (Q(1,2),Q(1),Q(2))]
    result=[test(rows,e,1) for e in [Q(1,40),Q(1,20),Q(1,10)]]
    triple=test(rows,Q(1,20),3)
    assert triple[0]==3
    counts.append(result[1][0])
    print(x,'|',*[','.join(f'{float(q)**(1/6):.7f}' for q in row) for row in rows],'|',*result,'|',triple)
    if j==2:
        lo,hi=[float(row[0])**(1/6) for row in rows[::-2]]
        print('minimax_relative_two_extremes',f'{(hi-lo)/(hi+lo):.8f}')
assert counts[0]==1 and counts[1]==1 and counts[2]>=2
print('PASS | classical bands only |',counts,'| P3 NOT_RUN')

# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations,product
from collections import Counter
H=F(19,3528)
C=(1,-9,16,-8)
rows=[tuple(tuple(map(int,a)) for a in line.split()) for line in
      Path(__file__).resolve().parents[1].joinpath('Arme.txt').read_text().splitlines()]
profiles={}
for m,row in enumerate(rows,1):
    all5=[]
    unique=[]
    for k in range(1,10):
        for S in combinations(range(9),k):
            A=[row[j] for j in S]
            cnt=Counter(i for pair in A for i in pair)
            g=tuple(sorted(cnt[i] for i in range(6)))
            profiles.setdefault(g,(m,S))
            if g==(1,1,2,2,2,2):
                all5.append(S)
                if len(set(A))==5:unique.append(S)
    hits=[sum(j in S for S in all5) for j in range(9)]
    assert min(hits)>1
    print('class, all, distinct pairs, minimum coverage',m,len(all5),len(unique),min(hits))

def terms(g,t):
    k=len(t)
    yield sum(g)//2*C[k],F(0)
    for j,z in enumerate(t[::-1]):yield C[j],z
    for n in g:
        if n:
            for i,z in enumerate((-8,-16,-32),n+k):
                if i<4:yield C[i],F(z)
def W(g,t,x):
    return (531+H*sum(c*(x-y)**2 for c,y in terms(g,t)))/4096
def find(g):
    A=list(terms(g,[]))
    d=sum(c*y for c,y in A)/sum(c for c,y in A)
    if d<=0:return
    for a,q in product([5,6,7,8,9,10,12],[1,2,3,4,6,8]):
        t=[d,a*d/4,(a+q)*d/4]
        w=[W(g,t[:i],z) for i,z in enumerate(t)]
        if not all(0<v<1 for v in w):continue
        P=sum(c*u*v for c,u,v in zip(C,t,w))
        def f(z):return P-8*z*W(g,t,z)
        for j in range(1,25):
            l,r=t[-1]+(j-1)*d/4,t[-1]+j*d/4
            if f(l)*f(r)<0 and 0<W(g,t,l)<1 and 0<W(g,t,r)<1:
                for _ in range(170):
                    z=(l+r)/2
                    if f(l)*f(z)<=0:r=z
                    else:l=z
                z=(l+r)/2
                # bound weight variation by the triangle inequality
                bound=H*(r-l)*sum(abs(c)*(2*r+2*abs(y)) for c,y in terms(g,t))/4096
                assert bound<W(g,t,z)<1-bound and l>t[-1] and f(l)*f(r)<=0
                assert abs(f(z))<F(1,10**40)
                return t+[z],w+[W(g,t,z)],a,q
samples={g:ans for g in sorted(profiles) if (ans:=find(g))}
print("five-child controls with hits",[g for g in samples if sum(g)==10])
found={g:ans for g,ans in samples.items() if sum(g)!=10}
print('found',len(found),list(found))
for g,(t,w,a,q) in found.items():
    print(g,profiles[g],a,q,[float(z) for z in t],[float(z) for z in w])
    # Rebuild the 38-event order via predecessor sets.
    m,S=profiles[g]
    pred=[set()]
    times=[F(0)]
    for j in range(6):
        for u in [17,32,48,56]:
            pred.append({0} if u==17 else {len(pred)-1})
            times.append(F(u))
    for pair in rows[m-1]:
        pred.append({4*(i+1) for i in pair})
        times.append(F(64))
    for z in t:
        pred.append({25+i for i in S} if len(pred)==34 else {len(pred)-1})
        times.append(64+z)
    weights=[F(1,8)]*25+[F(493,4096)]*9+w
    p=[F(0)]*38
    total=F(0)
    for j,A in enumerate(pred):
        A.update(set().union(*(pred[i] for i in A)))
        sq=F(0)
        for i in A:
            n=sum(i in pred[b] for b in A)
            c=C[n] if n<4 else 0
            gap=times[j]-times[i]
            assert gap>0
            r=weights[j]*c*gap
            p[i]+=r
            p[j]-=r
            sq+=c*gap**2
        if j>=25:assert weights[j]==(531+H*sq)/4096
        total+=weights[j]*sq
        if j==34:assert p[j]==0
    assert sum(p)==0 and total+sum(x*y for x,y in zip(p,times))==0
    assert max(map(abs,p[25:34]))<F(1,10**40)
    print('p(0..37)',*[f'{float(z):.9f}' for z in p])
assert sorted(sum(g)//2 for g in found)==[2,3,4,6,7]
print('PASS N58 | changed spacings | open boundary')

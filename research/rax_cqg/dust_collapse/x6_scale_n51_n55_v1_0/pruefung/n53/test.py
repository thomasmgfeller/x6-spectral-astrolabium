# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
from pathlib import Path
H=Q(19,3528)
C=(1,-9,16,-8)
def rows():
    return [list(map(lambda e:tuple(map(int,e)),r.split())) for r in Path(__file__).resolve().parents[1].joinpath('Arme.txt').read_text().splitlines()]
def profile(row,m):
    deg=[0]*6
    for j,pair in enumerate(row):
        if m>>j&1:
            for a in pair: deg[a]+=1
    return tuple(sorted(deg))
def column(deg,k,d):
    # times relative to 64, multiplicities explicit
    r=sum(deg)//2
    terms=[(C[k-1],0)]*r
    terms.extend((C[k-1-j],j*d) for j in range(1,k))
    for n in deg:
        if n:
            terms.extend((C[i],t) for i,t in enumerate([-8,-16,-32],n+k-1) if i<4)
    return terms
def delta(deg):
    a=column(deg,1,0)
    return Q(sum(c*t for c,t in a),sum(c for c,t in a))
def weight(terms,t):
    return (531+H*sum(c*(t-u)**2 for c,u in terms))/4096
def bisect(f,a,b,n=54):
    a,b=Q(a),Q(b)
    assert f(a)*f(b)<0
    sign=f(a)>0
    for _ in range(n):
        x=(a+b)/2
        if f(x)==0:return x,x
        if (f(x)>0)==sign:a=x
        else:b=x
    return a,b
@lru_cache(None)
def result(deg):
    r=sum(deg)//2
    d=delta(deg)
    if d<=0:return 'early',d
    w=[weight(column(deg,k,d),k*d) for k in range(1,4)]
    if not all(0<v<1 for v in w):return 'weight',d
    p=(w[0]-18*w[1]+48*w[2])/8
    def W(x):return (531+H*d*d*(8*(1-r)*x*x-2*x-11))/4096
    f=lambda x:x*W(x)-p
    for x in [3,4,5]:
        assert W(x)==weight(column(deg,4,d),x*d)
    assert r>=2 and p>0
    # f strictly concave for x>=3. Double root excluded by discriminant.
    a,b,c,e=8*(1-r)*H*d*d/4096,-2*H*d*d/4096,(531-11*H*d*d)/4096,-p
    disc=18*a*b*c*e-4*b**3*e+b*b*c*c-4*a*c**3-27*a*a*e*e
    deriv=27*a+6*b+c
    assert disc and f(3)
    if f(3)<0 and (deriv<=0 or disc<0):return 'none',d
    lo=Q(3)
    if f(lo)<0:
        hi=Q(4)
        while 3*a*hi**2+2*b*hi+c>0:hi*=2
        while f(lo)<=0:
            mid=(lo+hi)/2
            if f(mid)>0:lo=mid
            elif 3*a*mid**2+2*b*mid+c>0:lo=mid
            else:hi=mid
    hi=lo*2
    while f(hi)>=0:hi*=2
    roots=([bisect(f,3,lo)] if f(3)<0 else [])+[bisect(f,lo,hi)]
    for l,h in roots:assert 0<W(h)<=W(l)<1 and 3<l<=h and f(l)*f(h)<=0
    return ('two' if len(roots)==2 else 'one'),d,w,roots
if __name__=='__main__':
    total=Counter()
    seen=set()
    for i,row in enumerate(rows(),1):
        cnt=Counter()
        for m in range(1,512):
            g=profile(row,m)
            seen.add(g)
            cnt[result(g)[0]]+=1
        print(i,sorted(cnt.items()))
        total.update(cnt)
    assert total['early']==1060 and total.total()==4599
    for g in sorted(seen):
        R=result(g)
        print(''.join(map(str,g)),R[0],R[1],*[round(float(l),7) for l,h in (R[3] if len(R)>2 else [])])
    print('PASS N53',sorted(total.items()))

# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F

def order(rows,z,fixed=0):
    # Unit of time is the spacing. p is divided by that spacing.
    t=[]; past=[]; p=[]; weights=[]; moment=0
    for x,parents in rows:
        a=set(parents)
        for i in parents:
            a.update(past[i])
        t.append(x)
        j=len(p)
        p.append(0)
        past.append(a)
        links=[]
        for i in sorted(a):
            assert x>t[i]
            n=sum(i in past[k] for k in a)
            if n<4:
                links.append((i,(1,-9,16,-8)[n]))
        D=sum(c*(x-t[i])**2 for i,c in links)
        w=F(1,8) if j<fixed else (531+z*D)/4096
        assert 0<w<1
        weights.append(w)
        for i,c in links:
            q=c*w*(x-t[i])
            p[i]+=q
            p[j]-=q
        moment-=w*D
        assert sum(p)==0 and sum(v*r for v,r in zip(t,p))==moment
    return p,weights

z=F(19,3528)
for m,full,L,D in [(1,True,4,-19),(2,False,4,-19),(2,True,2,130),
                   (3,True,2,-93),(4,True,1,4)]:
    rows=[]
    for j in range(14):
        for k in range(m):
            parents=[] if j==0 else list(range((j-1)*m,j*m)) if full else [(j-1)*m+k]
            rows.append((j,parents))
        p,w=order(rows,z)
        assert all(a==(531+z*D)/4096 for a in w[L*m:])
        assert not any(p[L*m:-L*m])
        if j+1>=2*L:
            assert all(p[-(h+1)*m]!=0 for h in range(L))
            assert all(p[h]==p[h//m*m] for h in range(len(p)))
    print('width',m,'cross',full,'layers open',L,'w',w[-1],'right',*p[-L*m:])
# An exact fork. Both twins have time 5 relative to start of the open block.
z=F(3186,134)
W=(531-19*z)/4096
base=[(i-4,[i-1] if i else []) for i in range(8)]
fork=base+[(5,[7]),(5,[7])]
before,_=order(base,z,4)
assert before[-4:]==[k*W for k in (32,-16,2,1)]
p,w=order(fork,z,4)
assert p[4]==0 and p[5]>F(80,3)*W
assert w[-2:]==[(531-21*z)/4096]*2
joined=fork+[(6,[8,9])]
q,ww=order(joined,z,4)
assert ww[-1]==(531+18*z)/4096
assert q[:6]==p[:6] and q[6]!=p[6]
assert order(fork+[(6,[9,8])],z,4)==(q,ww)
print('fork reactions',*p)
print('join reactions',*q)
print('PASS N64 | 5 families | fork closes first, strands second')

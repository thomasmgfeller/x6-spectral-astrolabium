# SPDX-License-Identifier: Apache-2.0
# Independent diagnostic from N614 rounded values only
from math import comb
m = 43.187631877
r,q = 1.8,1.7
x = r + 37.603669331/m
l = x - 702.076560470/(16*m)
v = x - 532.227448803/(8*m)
print('times',x,l,v)
print('x reconstructed',(r-9*q+32*l-16*v)/8)
L = 280576/531
C = (1,-9,16,-8) + (0,)*45
def fields(ns,nx,h=0):
    d = [(1,x+h)]*nx
    for n in ns:
        d.extend((C[n+j],u) for j,u in enumerate((r,q,l,v)))
        d += [(C[n+2],l),(C[n+3],v)]
    slope = sum(c for c,t in d)
    bias = sum(c*(x+h-t) for c,t in d)
    intercept = 68.5 + sum(c*(x+h-t)**2 for c,t in d)
    if slope == 0:
        assert abs(bias)>1e-9
        return slope,bias,intercept,0,0
    delay = -bias/slope
    mass = intercept+bias*delay
    return slope,bias,intercept,delay,mass
count=passed=0
for k in range(1,112):
    u = [((k+i)//3) for i in range(3)]*2
    for j in range(u.count(0)+1):
        a,b,c,d,mz = fields([n for n in u if n]+[0]*j,k)
        valid = d>1e-8 and 0<mz<L
        count+=comb(u.count(0),j)
        passed+=comb(u.count(0),j)*valid
        if k<=12 or valid:print(k,j,a,b,c,d,mz,valid)
print('cases',count,passed)
assert count==129 and passed==0
roots=[]
ns = [2,2,1,1,0,0]
def test(h):
    a,b,c,d,mz = fields(ns,3,h)
    return (d*mz-16*h*(m+16*h*h),d,mz,m+16*h*h,x+h,x+h+d,a,b)
print('control at h=0',test(0))
lo=0
for i in range(1,6001):
    hi=i/1000
    if test(lo)[0]*test(hi)[0]<0:
        for j in range(60):
            mid=(lo+hi)/2
            if test(lo)[0]*test(mid)[0]<0:hi=mid
            else:lo=mid
        roots.append(mid)
        print('root',mid,test(mid))
    lo=i/1000
assert len(roots)==1 and abs(roots[0]-0.013505178)<1e-8

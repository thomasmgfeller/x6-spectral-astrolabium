# SPDX-License-Identifier: Apache-2.0
"""Two N112 sectors. All checks use integer or rational arithmetic."""
from fractions import Fraction as Q
from math import comb

assert __debug__
ROWS = ((310600,-8261,80682,-154481,-73240),
        (318216,-14105,82980,-136431,219720))
DS = [a[::-1]+a[1:] for a in ROWS]


def plus(z,w):
    return z[0]+w[0], z[1]+w[1]


def times(z,w):
    return z[0]*w[0]-z[1]*w[1], z[1]*w[0]+z[0]*w[1]


def power(z,n):
    v = (1,0)
    for _ in range(n):
        v = times(v,z)
    return v


def norm1(z):
    return abs(z[0])+abs(z[1])


def lower(d,center,t):
    c = tuple(Q(a,10**6) for a in center)
    eps = Q(1,10**6)
    assert sum(x*x for x in c)<(t-eps)**2 and t<1
    b = []
    for k in range(9):
        v = (0,0)
        for i in range(k,9):
            v = plus(v,times((d[i]*comb(i,k),0),power(c,i-k)))
        b.append(v)
    assert max(map(abs,b[1]))*eps > sum(norm1(v)*eps**i for i,v in enumerate(b) if i!=1)
    for delay in (4,7):
        a = t**(2*delay)/(1-t*t)
        if c[1]:
            z = power(c,2*delay)
            x,y = power(c,2)
            w = (z[0]*(1-x)-z[1]*y)/((1-x)**2+y*y)
            delta = eps*(2*delay/(1-t*t)+2/(1-t*t)**2)
            a = (a+w+delta)/2
        print('delay',delay,'sum u^2 >', (100/a)//1, '/100')
        assert 1/a > ((Q(106,100) if delay==4 else 2) if c[1] else (2787 if delay==4 else 10**6))


def advance(d,history,total):
    return (128*total-sum(d[i]*history[-i] for i in range(1,9)))/Q(d[0])


def command(d,history,mem):
    xs = history[-14:-6]
    assert len(xs)==8 and len(mem)==6
    for u in mem:
        xs.append(advance(d,xs,u))
    return -advance(d,xs,0)*d[0]/128


def impulse(d):
    b = [0]*8
    for j in range(7):
        b.append(advance(d,b,int(j==0)))
    b = b[8:]
    u = [sum(d[i]*b[j-i] for i in range(9) if 0<=j-i<7)/Q(128)-int(j==0)
         for j in range(15)]
    assert u[:7]==[0]*7 and u[-1]
    print('pulse floors: peak x times 10^6, peak u, sum u^2',
          int(10**6*max(map(abs,b))),int(max(map(abs,u))),int(sum(v*v for v in u)))
    return b,u


def conv(c,p,j):
    return sum(v*p[j-k] for k,v in enumerate(c) if 0<=j-k<len(p))


def paired(ps,fault):
    # Both stations compute both sectors. Station A applies the sum,
    # station B the difference. Prefix histories are indexed from -10.
    xs = [[0]*14 for d in DS]
    ms = [[[0]*6 for d in DS] for side in (0,1)]
    if fault:
        ms[1][0][-1] = 1
    logs, resets = [], []
    for j in range(len(ps[0])+32):
        if j>=3 and logs[j-3][0]!=logs[j-3][1]:
            resets.append(j)
            ms = [[[0]*6 for d in DS] for side in (0,1)]
        logs.append([[command(d,x,m) for d,x,m in zip(DS,xs,mem)] for mem in ms])
        for mem,cmd in zip(ms,logs[-1]):
            for m,u in zip(mem,cmd):
                m[:] = m[1:]+[u]
        a,b = logs[-1]
        ua,ub = a[0]+a[1], b[0]-b[1]
        us = ((ua+ub)/2,(ua-ub)/2)
        for d,x,p,u,(bx,bu) in zip(DS,xs,ps,us,KERNELS):
            x.append(advance(d,x,u+(p[j] if j<len(p) else 0)))
            if not fault or j>=11:
                assert x[-1]==conv(bx,p,j), (j,x[-1],conv(bx,p,j),u)
            if not fault or j>=19:
                assert u==conv(bu,p,j)
    if fault:
        assert resets[0]==3 and resets[-1]<=5
    assert not any(any(x[-11:]) for x in xs)
    print('two stations, input length',len(ps[0]),'resets',resets)


KERNELS = []
for d,c,t in zip(DS,[(-364422,0),(652105,590880)],[Q(364424,10**6),Q(88,100)]):
    print('D',*d)
    lower(d,c,t)
    KERNELS.append(impulse(d))
for n in (1,32,128,512):
    ps = [[Q(((j*j+11*j+5*k+9)%17)-8,8) for j in range(n)] for k in range(2)]
    paired(ps,False)
    paired(ps,True)
print('PASS N122-124 | exact linear plant, delayed active control | no physical energy claim')

# SPDX-License-Identifier: Apache-2.0
"""Exakte Spaltensummen mit festen und variierten linken Gewichten."""
from fractions import Fraction as Q

H = Q(19, 3528)
L = (1, -9, 16, -8)
assert __debug__
assert sum(L) == 0
assert [sum(c*j**k for j,c in enumerate(L,1)) for k in (1,2)] == [-1,-19]
assert [sum(c*j**k for j,c in enumerate(L[:3],1)) for k in (1,2)] == [31,109]
assert 8*2*9-109 == 35 and 8*2*3-31 == 17
assert (32-Q(48,17))*Q(531*16,35*4096)>1

def columns(s, fixed):
    a = H*s*s
    W = (531-19*a)/4096
    t,p = [],[]
    boundary = [s*W*c for c in (32,-16,2,1)]
    moment = 0
    for j in range(32):
        x = Q(-7,3) + j*s
        links = [(i,L[j-i-1]) for i in range(max(0,j-4),j)]
        D = sum(c*(x-t[i])**2 for i,c in links)
        w = Q(1,8) if fixed and j<4 else (531+H*D)/4096
        assert 0<w<1
        if j>=4:
            assert w==W
        elif not fixed:
            assert 4096*w==531+a*(0,1,-35,109)[j]
        t.append(x)
        p.append(Q(0))
        for i,c in links:
            r = c*w*(x-t[i])
            p[i] += r
            p[j] -= r
        moment -= w*D
        assert sum(p)==0 and sum(u*v for u,v in zip(t,p))==moment
        if j>=7:
            assert p[-4:]==boundary and not any(p[4:-4])
            assert sum(p[:4])==-19*s*W

def roots(s):
    a = H*s*s
    W = (531-19*a)/4096
    assert W>0
    other = (531-19*a)/(2*H*s)
    for R in (4*s,other):
        w = (531+H*sum(c*(R-(4-j)*s)**2 for j,c in enumerate(L,1)))/4096
        assert w==(531-11*a-2*H*s*R)/4096
        assert 8*R*w==32*s*W
        assert (R>3*s)==(R==4*s or a< Q(531,25))
    def g(R):
        return (8*R-31*s)*(531+H*(109*s*s-8*R*R))/4096
    for R in (4*s,5*s,6*s):
        B = 8*R-31*s
        w = g(R)/B
        def f(x):
            return 8*x*(531+H*sum(c*(x-R+j*s)**2 for j,c in enumerate(L[:3],1))-8*H*x*x)/4096
        # Exakte Ableitungen der Polynome bis Grad drei.
        def first(h):
            return (h(R-2)-8*h(R-1)+8*h(R+1)-h(R+2))/12
        assert first(g)==first(f)==8*(w-2*H*R*B/4096)
        assert 4096*(g(R+1)-2*g(R)+g(R-1))==-16*H*(16*R+B)
        if R==4*s:
            assert g(R)==s*W and first(g)==8*(531-27*a)/4096
    print('s',s,'W',W,'Gitter zuerst',4*s<other,'zweite Zeit geordnet',other>3*s)

for s in map(Q,('1','144/35','25','60','61','62','63','70','72')):
    columns(s,True)
    if H*s*s < Q(531,35):
        columns(s,False)
    roots(s)
assert 531-19*H*73**2<0
print('PASS N61 | 9 Gitter | beide Steigungsseiten | Randbilanzen und Ableitungen')

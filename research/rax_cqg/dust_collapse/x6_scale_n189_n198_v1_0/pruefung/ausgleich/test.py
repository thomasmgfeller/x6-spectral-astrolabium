# SPDX-License-Identifier: Apache-2.0
"""N192–193. Existence by opposite signs and uniqueness by derivative bounds."""
from fractions import Fraction as Q


class I:
    def __init__(self, a, b=None):
        if isinstance(a, I):
            self.l, self.h = a.l, a.h
        else:
            self.l, self.h = Q(a), Q(a if b is None else b)
        assert self.l <= self.h

    def __add__(self, r):
        r = I(r)
        return I(self.l+r.l, self.h+r.h)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.h, -self.l)

    def __sub__(self, r):
        return self + (-r)

    def __rsub__(self, r):
        return -self+r

    def __mul__(self, r):
        r = I(r)
        p = [x*y for x in (self.l, self.h) for y in (r.l, r.h)]
        return I(min(p), max(p))
    __rmul__ = __mul__

    def show(self, tag, n=12):
        d = 10**n
        print(tag, self.l*d//1, -(-self.h*d//1), 'x 10^'+str(-n))


x, t = Q(1,64), Q(1,4)
V = Q(37,2)-12*x-x*x
def W(y):
    return Q(201,2)+x*x+(64-2*x)*y+8*y*y
def base(y):
    return 45+x*V-9*y*W(y)

y0 = Q('0.0485575758052803516056683853888392977165579142812652195')
y = I(y0, y0+Q(1,10**55))
assert y.l > 3*x and base(y.l)>0>base(y.h)
y.show('y', 48)
H = Q(137,2)+2*((t-y)*(t-y)-9*(t-x)**2+16*t*t)
E = 16*t*H
F = V*(6+x)+W(y)*(y-x)-9*(t-x)*H
G = -W(y)*(32-x+8*y)+(t-y)*H
assert 0<E.l<E.h<279 and F.h < -33 and G.h < -3340
assert (3*E+2*F+G).h < -2571
for tag, item in zip(('E78','F78','G78'),(E,F,G)):
    item.show(tag)

A = Q(137,2)+t*t-18*y*y+32*x*x
B = 36*y-64*x-2*t
C = Q(137,2)-9*t*t+32*y*y-16*x*x
D = 18*t-64*y+32*x
assert 68<A.l<A.h<Q('68.6') and 0<B.l<B.h<t
assert 68<C.l<C.h and 1<D.l<D.h<2

def K(v):
    return A+B*v-v*v
def L(v,w):
    return C+v*v-2*v*w+8*w*w+D*w
def P(u):
    return Q(201,2)+64*u+18*u*u

def r(u,v):
    return E+u*P(u)-8*v*K(v)
def s(v,w):
    return 2*F+G+(23*v-32*x+9*y)*K(v)-16*(y-x)*L(v,w)
def g(v,w):
    return G-9*(v-y)*K(v)+16*(w-y)*L(v,w)

def box(value, m):
    c, a = Q(value), Q(m,10**40)
    return I(c-a,c+a)
u = box('2.496238120767771913902962117760186590680151047541',5)
v = box('2.379665445146165030872282403590230412180471185179',1)
w = box('2.530539961858584161734390056216435007638839347402',5)
assert t<v.l<v.h<u.l<u.h<w.l
for name, z, f in [('u',u,lambda a:r(a,v)), ('v',v,lambda b:s(b,w)),
                   ('w',w,lambda c:g(v,c))]:
    z.show(name, 41)
    low, high = f(I(z.l)), f(I(z.h))
    assert low.h<0<high.l
    low.show(name+'-',40)
    high.show(name+'+',40)
for name, weight in [('P',P(u)),('K',K(v)),('L',L(v,w))]:
    assert 0<weight.l<=weight.h<Q(4096*137,1062)
    weight.show(name)

# Any admissible root satisfies L<2K<138 and L>68+7w².
m = Q(16,5)
assert (A+B*B*Q(1,4)).h<69 and 68+7*m*m>138
a = b = I(t,m)
kv = B-2*a
lv = I(-2*m,0)
lw = 16*b-2*a+D
assert K(a).l>57 and kv.h<0
# 16w-2v+D >= 14w+D by v<=w.
sv = 23*K(a)+(23*a-32*x+9*y)*kv-16*(y-x)*lv
sw = -16*(y-x)*lw
gv = -9*(K(a)+(a-y)*kv)+16*(b-y)*lv
assert sv.l>800 and -31<sw.l<=sw.h<31
assert -1000<gv.l<=gv.h<1000 and 16*68>1000
print('Uniqueness: s_v>800, |s_w|<31, |g_v|<1000, g_w>1000')
for tag, value in [('A6=B6 delta',-8*(u+4)*P(u)),('A7=B7 delta',16*(u+3)*P(u))]:
    value.show(tag)
# Two alternative futures with a single common first birth k.
a = box('3.171167219650429456818760050914843580489624742012',5)
b = box('2.361089354635703556977697584688957321053706833865',1)
c = box('3.945620024875041899657329363809770818414734317641',5)
d = Q(2,5)
assert t<b.l<b.h<a.l<a.h<c.l
for name, z, f in [
    ('mix_u',a,lambda m:E+(1-d)*m*P(m)-8*b*K(b)),
    ('mix_v',b,lambda m:2*F+G+(23*m-32*x+9*y)*K(m)-16*(y-x)*d*L(m,c)),
    ('mix_w',c,lambda m:G-9*(b-y)*K(b)+16*d*(m-y)*L(b,m))]:
    z.show(name, 41)
    low, high = f(I(z.l)), f(I(z.h))
    assert low.h<0<high.l
    low.show(name+'-',40)
    high.show(name+'+',40)
for name, weight in [('P',P(a)),('K',K(b)),('L',L(b,c))]:
    assert 0<weight.l<=weight.h<Q(4096*137,1062)
    weight.show('mix_'+name)
for name, term in [('E',E-8*b*K(b)), ('F',F+16*(b-x)*K(b)), ('G',G-9*(b-y)*K(b))]:
    term.show('mix_after_k_'+name)
    assert term.l>0 or term.h<0
assert (E+9*F+65*G).h+400*Q(4096*137,1062)<0
assert (81*x-65*y).h<0 and (-449*t-144*x+585*y).h<0

# A separating functional for every projected pattern with two births.
times = (0,x,y,t)
coeff = (1,-9,16,-8,0)
cuts = ((1,0,0),(0,-1,0),(0,0,-1),(-3,-2,-1),(-1,-9,0),(1,0,-10),(-1,0,-1))
assert G.h+t*Q(4096*137,1062)<0
def positive(k,j,cut):
    # k is the last old chain index below this birth. j is the
    # last chain index below a strictly intermediate first birth.
    a = [cut[i]*coeff[k-i+int(j>=i)] if i<=k else 0 for i in range(3)]
    u0 = times[k] if k>=0 else 0
    if k==j==2:
        u0=t   # necessary for a hypothetical zero of G
    return sum(a)>=0 and I(sum(a[i]*(u0-times[i]) for i in range(3))).l>=0

def certificate(a,b,linked):
    for index, cut in enumerate(cuts):
        if (cut[0]*E+cut[1]*F+cut[2]*G).l<=0:
            continue
        if positive(a,-1,cut) and positive(b,a if linked else -1,cut):
            return str(index+1)
    raise AssertionError((a,b,linked))

for linked in (False,True):
    for i in range(-1,4):
        print('cut',int(linked),i,*(certificate(i,j,linked)
              if not linked or i<=j else '-' for j in range(-1,4)))
print('PASS N192 N193')

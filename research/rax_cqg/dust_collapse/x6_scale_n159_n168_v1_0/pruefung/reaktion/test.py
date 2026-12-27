# SPDX-License-Identifier: Apache-2.0
"""N159/N160. Exact rational comparisons, independent of floating-point output."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product

if not __debug__:
    raise SystemExit("Ohne -O starten.")

z = Q(1062, 137)
s = z*z / 4096
x = Q(1, 64)
free = ('F', 'A1', 'B1')
mats = ['00101/00220/12021/02200/10100', '00020/02002/00600/20020/02000',
        '00101/01030/10401/03010/10100']


def coeff(k):
    return (1, -9, 16, -8)[k] if 0 <= k < 4 else 0


class Order:
    def __init__(self):
        self.times, self.past, self.layers = {}, {}, {}
        self.w, self.R = {}, Counter()
        self.S = Q(0)

    def add(self, e, t, *parents):
        assert e not in self.past
        old = set(parents).union(*(self.past[p] for p in parents))
        assert all(t > self.times[p] for p in old)
        self.times[e], self.past[e] = Q(t), old
        c = {p: coeff(sum(p in self.past[q] for q in old)) for p in old}
        self.layers[e] = {p:v for p,v in c.items() if v}
        D = sum(v*(t-self.times[p])**2 for p,v in c.items())
        w = Q(1,8) if e.startswith('L') else (531+z*D)/4096
        assert 0 < w < 1
        self.w[e] = w
        self.S += 1024*(w-Q(1,8))**2-w*(19+z*D)/2
        d = {p:z*w*v*(t-self.times[p]) for p,v in c.items()}
        d[e] = -sum(d.values())
        self.R.update(d)
        assert sum(self.R.values()) == 0
        assert sum(self.times[p]*v for p,v in d.items()) == -z*w*D
        return d


def base():
    g = Order()
    g.add('L0', Q(-5,4))
    for i in range(1,4):
        g.add('L'+str(i), i-1, 'L'+str(i-1))
    g.add('F',3,'L3')
    for arm in 'AB':
        p = 'F'
        for i in range(1,10):
            q = arm+str(i)
            g.add(q, i+3, p)
            p = q
    assert len(g.times)==23 and all(g.R[p]==0 for p in free)
    return g


def release(t):
    g = Order()
    g.add('a',0)
    g.add('b',1,'a')
    for p in 'cd':
        g.add(p,Q(3,2),'b')
    return g.add('e',t,'c','d')


initial, final = release(2), release(Q(19,10))
assert sum(initial[b] for b in 'abcd') == 53*s
assert sum(final[b] for b in 'abcd') == 0 and final['e']==0
assert initial['a'] != final['a']
print("N159 Randprobe | vor 0 | sofort",53*s,"| nach Freigabe 0 (Summe)")


def constants(a,b):
    U = Q(69,2)-2*(a+b)
    V = Q(73,2)-a*a-b*b-2*(a+b)*x-x*x

    def W(y):
        return Q(73,2)+(y-x)**2-9*y*y+8*((a+y-1)**2+(b+y-1)**2)

    def residual(y):
        return 2*U+x*V-9*y*W(y)
    return U,V,W,residual


def isolate(a,b):
    U,V,W,B = constants(a,b)
    lo,hi = x,Q(1,4)
    assert 0 < U < 35 and 0 < V < 35 and 36 < W(lo) < W(hi) < 221
    assert B(lo)>0>B(hi)
    for _ in range(48):
        m = (lo+hi)/2
        if B(m)>0:
            lo=m
        else:
            hi=m
    assert x<lo<hi<Q(1,4) and hi-lo < Q(1,2**50)
    assert B(lo)>0>B(hi)
    return lo,hi


brackets = {(a,b): isolate(a,b) for a,b in product(range(1,6), repeat=2)
            if a*a+b*b < Q(73,2)}
assert len(brackets)==22 and 221*z/4096 < 1
print("N160 mögliche Paare | 22/25 | x=1/64 | exakte y-Intervalle")
for (a,b),(lo,hi) in sorted(brackets.items()):
    if a <= b:
        print("a,b",a,b,"| y",lo,hi)


def certify(name, matrix):
    tips = [(5+i,5+j) for i,row in enumerate(matrix.split('/'))
            for j,n in enumerate(row) for _ in range(int(n))]
    assert len(tips)==18
    g = base()
    old = set(g.times)
    S0 = g.S
    for n,(i,j) in enumerate(tips):
        e = 'E'+str(n)
        d = g.add(e,13,'A'+str(i),'B'+str(j))
        assert not set(free).intersection(g.layers[e])
        assert all(d[p]==0 for p in free)
        assert sum(d[p] for p in old if p in d) == -2*z*g.w[e] == -d[e]
    assert g.S-S0 == Q(39088750887,153755648)
    frozen = {p:g.R[p] for p in old}
    assert sum(g.R['E'+str(n)] for n in range(18)) == 1620*s/2
    print("N159",name,"| 18 Spitzen | J=0 | R_e=2zw_e | Summe Spitzen",810*s)

    # All first successors precede the second layer. They require no final data.
    for n,(i,j) in enumerate(tips):
        e,f = 'E'+str(n),'F'+str(n)
        U,V,_,_ = constants(10-i,10-j)
        g.add(f,13+x,e)
        assert (g.w[e],g.w[f]) == (z*U/4096,z*V/4096)
        assert g.R[e]==s*(2*U+x*V)>0
    assert len(g.times)==59

    # Enclose each term separately. A maximal g has no descendants and
    # W(y)*(13+y-t_p) increases for all ancestors p throughout the box.
    L,H = g.R.copy(),g.R.copy()
    for n,(i,j) in enumerate(tips):
        e,f,h = 'E'+str(n),'F'+str(n),'G'+str(n)
        a,b=10-i,10-j
        U,V,W,B=constants(a,b)
        endpoint=[]
        for y in brackets[a,b]:
            d = g.add(h,13+y,f)
            assert g.w[h] == z*W(y)/4096
            assert g.R[e] == s*B(y)
            assert g.R[f] == s*(V*(a+b+x)+W(y)*(y-x)) > 0
            assert g.R[h] == -s*W(y)*(8*(a+b-2)+8*y-x) < 0
            assert all(d[p]==0 for p in free)
            endpoint.append(d)
            if len(endpoint)==1:
                # Remove this isolated maximal element before checking the upper endpoint.
                g.R.subtract(d)
                del g.R[h],g.past[h],g.times[h],g.w[h],g.layers[h]
                g.S -= 16-1024*(z*W(y)/4096)**2
        for p in endpoint[0]:
            vals = [d[p] for d in endpoint]
            L[p] += min(vals)
            H[p] += max(vals)
    assert len(g.times)==77
    assert all(L[k]==0==H[k] for k in free)
    assert all(L['E'+str(n)]<0<H['E'+str(n)] for n in range(18))
    assert all(L['F'+str(n)]>0>H['G'+str(n)] for n in range(18))
    assert all(-1000<L[p]<=H[p]<1000 for p in g.times)
    a,b = L['A8']-frozen['A8'],H['A8']-frozen['A8']
    assert b-a < Q(1,10**9)
    floor = a//1
    assert floor<a<b<floor+1
    print("N160",name,"| 77 Orte | 18 Nullstellen | |R|<1000 | Delta A8 in",floor,floor+1)
    return frozen,floor


cases = [certify(n,m) for n,m in zip(('I','II','III'),mats)]
assert cases[0][0]==cases[1][0]==cases[2][0]
assert [v for _,v in cases]==[131,167,138]
print("PASS N159/N160 | stationäre Weitergabe | autonome Dynamik NOT_RUN")

# SPDX-License-Identifier: Apache-2.0
"""N188. Variation der reduzierten Wirkung aus der Hasse-Grafik, ohne Datenimport."""
from fractions import Fraction as Q


class Box:
    """Rationale, abgeschlossene Intervalle."""
    def __init__(self, lo, hi=None):
        self.lo, self.hi = (lo.lo, lo.hi) if isinstance(lo, Box) else (lo, lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = Box(other)
        return Box(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = Box(other)
        x = [u*v for u in (self.lo, self.hi) for v in (other.lo, other.hi)]
        return Box(min(x), max(x))

    __rmul__ = __mul__

    def bounds(self, digits=12):
        m = 10**digits
        i = self.lo*m // 1
        j = -((-self.hi*m) // 1)
        assert j-i <= 2
        return f'[{i},{j}]/10^{digits}'


T, past, coeff = {}, {}, {}
z = Q(1062,137)


def add(p, time, *parents):
    assert p not in T
    T[p] = time
    past[p] = set(parents).union(*(past[q] for q in parents))
    c = (1, -9, 16, -8)
    coeff[p] = {}
    for q in sorted(past[p]):
        n = sum(q in past[j] for j in past[p])
        if n < len(c):
            coeff[p][q] = c[n]


def M(j, p=None, u=0):
    def clock(i):
        if isinstance(p,tuple):
            return T[i]+u if i in p else T[i]
        return T[i]+u if i == p else T[i]
    value = 531/z
    for q, c in coeff[j].items():
        d = clock(j)-clock(q)
        value += c*(d*d)
    return value


def variation(p, new=None, second=False):
    # Nur von p betroffene freie Summanden, z²/4096 ausgeklammert.
    moved = p if isinstance(p,tuple) else (p,)
    support = list(new) if new is not None else [
        j for j in T if any(q == j or q in coeff[j] for q in moved)]
    h = Q(1,1024)
    stencil = [-1,16,-30,16,-1] if second else [1,-8,0,8,-1]
    result = 0
    for i, a in enumerate(stencil):
        if a:
            for j in support:
                m = M(j,p,(i-2)*h)
                result -= a*(m*m)
    return result * (1/(48*h**(2 if second else 1)))


for i, u in enumerate([Q(-5,4),0,1,2,3]):
    add('T'+str(i),u,*(['T'+str(i-1)] if i else []))
for arm in 'AB':
    for i in range(1,10):
        add(arm+str(i),3+i,arm+str(i-1) if i>1 else 'T4')
selected = []
y_by_cell = {}
x,t = Q(1,64),Q(1,4)
cells = '00020/02002/00600/20020/02000'.split('/')
for i, row in enumerate(cells,5):
    for j, count in enumerate(row,5):
        for l in range(int(count)):
            key = f'{i}{j}{l}'
            e,f,g = ('e'+key,'f'+key,'g'+key)
            add(e,13,'A'+str(i),'B'+str(j))
            add(f,13+x,e)
            add(g,13+t,f)
            if (i,j) not in y_by_cell:
                def B(y):
                    T[g] = 13+y
                    return variation(e)
                lo,hi = x,t
                assert B(lo)>0>B(hi)
                for _ in range(180):
                    mid = (lo+hi)/2
                    if B(mid)>0:
                        lo = mid
                    else:
                        hi = mid
                assert B(lo)>0>B(hi)
                y_by_cell[i,j] = Box(lo,hi)
            T[g] = 13+y_by_cell[i,j]
            if i == j == 7:
                selected.append((e,f,g))

assert len(T)==77 and len(selected)==6
for i,j in sorted(y_by_cell):
    print('A%d B%d  y'%(i,j), y_by_cell[i,j].bounds(20))
for p in T:
    if p.startswith('e'):
        R = variation(p)
        assert -Q(1,10**26)<R.lo<=0<=R.hi<Q(1,10**26)
for p in T:
    if p not in ('T0','T1','T2','T3'):
        m=Box(M(p))
        assert 0<m.lo<=m.hi<4096/z


def report(label):
    print(label)
    for p in selected[0]:
        print('R',p,variation(p).bounds())
    diag=variation(selected[0][0],second=True)
    same=variation((selected[0][0],selected[1][0]),second=True)*Q(1,2)
    anti=2*diag-same
    print('dR_e / dt_e',diag.bounds())
    print('gleich',same.bounds(),'gegen',anti.bounds())
    if label in ('77','80') or label=='79' and T['k'].hi<14:
        assert same.lo>0 and anti.lo>0
    else:
        assert same.hi<0 and anti.hi<0


e,f,g=selected[0]
report('77')
add('h',13+t,g,selected[1][2])
assert len(past['h'])==25
print('H', M('h').bounds(17))
assert 0<M('h').lo<=M('h').hi<4096/z
report('78')
add('k',14,'h')
assert len(past['k'])==26


def delta(v):
    T['k']=13+v
    return variation(e,'hk')


# Addition von h und k. Delta ist als Funktion von v höchstens kubisch.
for a,b,sign in ((Q(1,4),Q(1),1),(Q(8),Q(9),-1)):
    assert (sign*delta(a)).lo>0 and (sign*delta(b)).hi<0
    for _ in range(128):
        mid=(a+b)/2
        d=sign*delta(mid)
        if d.lo>0:
            a=mid
        else:
            assert d.hi<0
            b=mid
    v=Box(a,b)
    d=delta(v)
    assert d.lo<=0<=d.hi
    assert 0<M('k').lo<=M('k').hi<4096/z
    print('v',v.bounds(18),'K',M('k').bounds(14))
    report('79')
    if a<1:
        short=v
    for p,q,r in selected[:2]:
        R=variation(p)
        assert -Q(1,10**14)<R.lo<=0<=R.hi<Q(1,10**14)
        assert variation(q).lo>0 and variation(r).hi<0
    for p in ('h','k'):
        print('R',p,variation(p).bounds())
assert delta(-16).lo<0 and delta(0).lo>0
T['k']=13+short
add('l',14,'k')
assert len(past['l'])==27 and all(p not in coeff['l'] for p,_,_ in selected)
def last(w):
    T['l']=13+w
    return variation(f)
a,b=Q(4,5),Q(9,10)
assert last(a).lo>0 and last(b).hi<0
for _ in range(75):
    mid=(a+b)/2
    d=last(mid)
    if d.lo>0:
        a=mid
    else:
        assert d.hi<0
        b=mid
w=Box(a,b)
d=last(w)
assert d.lo<=0<=d.hi and variation(g).hi<0
assert 0<M('l').lo<=M('l').hi<4096/z
print('w',w.bounds(14),'L',M('l').bounds(12))
report('80')
print('N188 OK')

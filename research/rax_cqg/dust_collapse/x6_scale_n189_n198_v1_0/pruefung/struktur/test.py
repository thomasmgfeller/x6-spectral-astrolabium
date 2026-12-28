# SPDX-License-Identifier: Apache-2.0
"""N194–197. Rational interval arithmetic adapted from N179–188, last/test.py."""
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Ohne -O starten.")

class I:
    def __init__(self, a, b=None):
        self.lo = Q(a)
        self.hi = self.lo if b is None else Q(b)
        assert self.lo <= self.hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        p = interval(other)
        return I(self.lo+p.lo, self.hi+p.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        p = interval(other)
        ends = [a*b for a in (self.lo, self.hi) for b in (p.lo, p.hi)]
        return I(min(ends), max(ends))

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n == 2
        return self*self

def interval(q):
    return q if isinstance(q, I) else I(q)

from collections import Counter

# Outward enclosures of the proof boxes. Independent solution in kontrolle.
def box(q):
    return I(q,Q(q)+Q(1,10**12))
x,t=I(Q(1,64)),I(Q(1,4))
y=box('0.048557575805')
v=box('2.379665445146')
u=box('2.496238120767')
w=box('2.530539961858')
print('Box / 10^12',*[int(r.lo*10**12) for r in (y,v,u,w)])
def bounds(a):
    return (a.lo//1,-(-a.hi//1))

def hessian():
    A=[[0]*6 for _ in range(6)]
    def term(time,idx,parents):
        M=I('68.5')
        b=[0]*6
        C=[[0]*6 for _ in range(6)]
        for c,old,j in parents:
            q=time-old
            M+=c*q*q
            d=[int(i==idx)-int(i==j) for i in range(6)]
            for i in range(6):
                b[i]+=c*q*d[i]
                for k in range(6):
                    C[i][k]+=c*d[i]*d[k]
        assert 0<M.lo<=M.hi<Q(4096*137,1062)
        for i in range(6):
            for k in range(6):
                A[i][k]-=M*C[i][k]+2*b[i]*b[k]
    def old(cs):
        return [(2*c,-3-i,None) for i,c in enumerate(cs)]
    for i in [0,3]:
        term(I(0),i,old([1,-9,16,-8]))
        term(x,i+1,[(1,0,i)]+old([-9,16,-8]))
        term(y,i+2,[(1,x,i+1),(-9,0,i)]+old([16,-8]))
    for time,cs,extra in [(t,[16,-9,1],[]),(v,[-8,16,-9],[(1,t,None)]),
                          (u,[1,0,0],old([16,-8])),(w,[0,-8,16],[(1,v,None),(-9,t,None)])]:
        term(time,None,extra+[(c,q,i+j) for i in [0,3]
                            for j,(c,q) in enumerate(zip(cs,[0,x,y]))])
    return A

A=hessian()
for sign in [1,-1]:
    a,b,c,d,e,f=[A[i][j]+sign*A[i][j+3] for i in range(3) for j in range(i,3)]
    minors=[a,a*d-b*b,a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b]
    flags=[1]+[1 if m.lo>0 else -1 if m.hi<0 else 0 for m in minors]
    assert flags==([1,-1,1,-1] if sign==1 else [1,-1,-1,-1])
    print('Block',sign,'Minoren',*[bounds(m) for m in minors],'f',bounds(2*d))

# Reconstruct the order, permitting different perfect matchings for h and p.
def pairs(items):
    if not items:
        yield ()
    else:
        i,*rest=items
        for j in rest:
            for tail in pairs([a for a in rest if a!=j]):
                yield ((i,j),)+tail

def order(hpairs,ppairs):
    past={}
    def put(j,*parents):
        past[j]=set(parents).union(*(past[i] for i in parents))
    for i in range(5):
        put(str(i),*([str(i-1)] if i else []))
    for tag in 'AB':
        for i in range(1,10):
            put(tag+str(i),tag+str(i-1) if i>1 else '4')
    n=6
    chosen=0
    for i,row in enumerate('00020/02002/00600/20020/02000'.split('/'),5):
        for j,count in enumerate(row,5):
            for _ in range(int(count)):
                if i==j==7:
                    index=chosen
                    chosen+=1
                else:
                    index=n
                    n+=1
                z=str(index)
                put('e'+z,'A'+str(i),'B'+str(j))
                put('f'+z,'e'+z)
                put('g'+z,'f'+z)
    assert len(past)==77 and chosen==6
    for label,edges in [('h',hpairs),('k',hpairs),('p',ppairs),('l',hpairs)]:
        for m,(i,j) in enumerate(edges):
            suffix=str(m)
            if label in 'hp':
                base='g' if label=='h' else 'e'
                put(label+suffix,base+str(i),base+str(j))
            else:
                put(label+suffix,('h' if label=='k' else 'k')+suffix)
    return past

def study(hpairs,ppairs):
    past=order(hpairs,ppairs)
    def layers(a,b):
        return sum(a in past[m] for m in past[b])
    hist=Counter(layers(a,b) for b in past for a in past[b])
    eta={'e':0,'f':x,'g':y,'h':t,'k':v,'p':u,'l':w}
    rc={r+str(i):I(0) for r in 'efg' for i in range(6)}
    V=I('18.5')-12*x-x*x
    W=I('100.5')+x*x+(64-2*x)*y+8*y*y
    for i in range(6):
        rc['e'+str(i)]=45+x*V-9*y*W
        rc['f'+str(i)]=V*(6+x)+W*(y-x)
        rc['g'+str(i)]=-W*(32-x+8*y)
    corr={a:I(0) for a in ['A6','A7','B6','B7']}
    for j in list(past)[77:]:
        terms={}
        for a in sorted(past[j]):
            d=layers(a,j)
            if d<4:
                gap=eta[j[0]]-(int(a[1:])-10 if a in corr else eta[a[0]])
                terms[a]=((1,-9,16,-8)[d],gap)
        weight=I('68.5')+sum(c*q*q for c,q in terms.values())
        assert 0<weight.lo<=weight.hi<Q(4096*137,1062)
        for a,(c,q) in terms.items():
            if a in rc:
                rc[a]+=weight*c*q
            elif a in corr:
                corr[a]+=weight*c*q
    def free(i):
        return all(-Q(1,10**6)<r.lo<=0<=r.hi<Q(1,10**6)
                   for r in [rc[tag+str(i)] for tag in 'efg'])
    assert all(free(i)==(i<2*len(hpairs)) for i in range(6))
    # Undirected components on the induced upper suborder of the six triples.
    left={a for a in past if a in rc or a[0] in 'hkpl'}
    sizes=[]
    while left:
        S={min(left)}
        while True:
            T=S|{a for a in left if any(a in past[b] or b in past[a] for b in S)}
            if T==S: break
            S=T
        sizes.append(len(S))
        left-=S
    return tuple(sorted(hist.items())),tuple(sorted(sizes)),[bounds(corr[p]) for p in ('A6','A7')]

H=((0,1),(2,3),(4,5))
for i in range(1,4):
    hist,sizes,delta=study(H[:i],H[:i])
    print('Kopien',i,'N',77+4*i,'frei',6*i,'A6,A7',*delta)
cases=Counter()
for edge in pairs(list(range(6))):
    tab,sizes,diffs=study(H,edge)
    assert tab==hist and diffs==delta
    cases[sizes]+=1
assert cases=={(10,10,10):1,(10,20):6,(30,):8}
print('Paarungen',sorted(cases.items()))
print('Intervalle',hist,'Relationen',sum(n for d,n in hist),'von',89*88//2)
def side(q):
    return q*(I('100.5')+64*q+18*q*q)
error=side(u+Q(1,1000))-side(u)
print('Stoerung',bounds(1000*error),' / 1000')

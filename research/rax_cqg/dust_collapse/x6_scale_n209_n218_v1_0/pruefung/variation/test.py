# SPDX-License-Identifier: Apache-2.0
"""N216/217. Box, branch, LDL nach X6 N199–201 (174cbc4f), neue Ordnung."""
from fractions import Fraction as Q
if not __debug__:
    raise SystemExit("Ohne Optimierungsoption starten.")

class Box:
    """Geschlossene rationale Intervalle. Quadrieren durch Produkt genügt."""
    def __init__(self, a, b=None):
        self.l, self.r = Q(a), Q(a if b is None else b)
        assert self.l <= self.r
    def __add__(self, other):
        p = B(other)
        return Box(self.l+p.l, self.r+p.r)
    __radd__ = __add__
    def __neg__(self):
        return Box(-self.r, -self.l)
    def __sub__(self, other):
        return self + (-B(other))
    def __rsub__(self, other):
        return (-self) + other
    def __mul__(self, other):
        p = B(other)
        vals = [u*v for u in self.ends() for v in p.ends()]
        return Box(min(vals), max(vals))
    __rmul__ = __mul__
    def __pow__(self, k):
        assert k == 2
        return self*self
    def ends(self):
        return self.l, self.r
    def mid(self):
        return (self.l+self.r)/2
    def __str__(self):
        return "[%.14g, %.14g]" % self.ends()

def B(a):
    return a if isinstance(a, Box) else Box(a)

def near(s, rad):
    return Box(Q(s)-Q(rad), Q(s)+Q(rad))

def admissible(a):
    return 0 < B(a).l <= B(a).r < limit

x, t, z = Q(1,64), Q(1,4), Q(1062,137)
limit = 4096/z
matrices = ("00101/00220/12021/02200/10100", "00020/02002/00600/20020/02000",
            "00101/01030/10401/03010/10100")

def cells(matrix):
    return [(5-i,5-j) for i,line in enumerate(matrix.split('/'))
            for j,n in enumerate(line) for _ in range(int(n))]

def branch(a,b,r,s):
    U = Q(69,2)-2*(a+b)
    V = Q(73,2)-a*a-b*b-2*(a+b)*r-r*r
    W = Q(73,2)+(s-r)**2-9*s*s+8*((a+s-1)**2+(b+s-1)**2)
    return U,V,W,2*U+r*V-9*s*W

def zero(fun,a,b):
    lo,hi=Q(a),Q(b)
    assert B(fun(lo)).r<0<B(fun(hi)).l
    for _ in range(180):
        mid=(lo+hi)/2
        z=B(fun(mid))
        if z.r<0: lo=mid
        elif z.l>0: hi=mid
        else: break
    assert hi-lo<Q('1e-16')
    return Box(lo,hi)

Y={(a,b):zero(lambda s:-branch(a,b,x,s)[3],x,t) for a,b in cells(matrices[1])}
y=Y[3,3]
V,W=branch(3,3,x,y)[1:3]
H=Q(137,2)+2*((t-y)**2-9*(t-x)**2+16*t*t)
F0,G0=V*(6+x)+W*(y-x)-9*(t-x)*H,-W*(32-x+8*y)+(t-y)*H
v=near("1.13025358156932349256429537023698","1e-23")
w=near("1.65467793842674027029298210556638","4e-23")
def K(v):
    return Q(137,2)+(v-t)**2+2*(-9*(v-y)**2+16*(v-x)**2-8*v*v)
def L(v,w):
    return Q(137,2)+(w-v)**2-9*(w-t)**2+2*(16*(w-y)**2-8*(w-x)**2)
def S(v,w):
    return 2*F0+G0+2*(23*v-32*x+9*y)*K(v)-32*(y-x)*L(v,w)
def G(v,w):
    return G0-18*(v-y)*K(v)+32*(w-y)*L(v,w)
assert (2*(w-v)-18*(w-t)+64*(w-y)-32*(w-x)).l>0
for key,a,b in [('G',G(v,w.l),G(v,w.r)),('2F+G',S(v.l,w),S(v.r,w))]:
    print(key,a,b)
    assert a.r<0<b.l
T=16*v*K(v)-16*t*H
print('v w T',v,w,T)
assert 942<T.l<T.r<943
q,r,d=Q('1.7'),Q('1.8'),Q('5.5')
def inertia(A):
    n=len(A)
    def outward(val):
        scale=10**28
        return Box(Q((val.l*scale)//1,scale),-Q((-val.r*scale)//1,scale))
    signs=[]
    for p in range(n):
        h=A[p][p]
        assert h.l*h.r>0
        signs.append(1 if h.l>0 else -1)
        inv=Box(1/h.r,1/h.l)
        for i in range(p+1,n):
            ratio=A[i][p]*inv
            for j in range(i,n):
                A[i][j]=A[j][i]=outward(A[i][j]-ratio*A[p][j])
    return signs.count(-1),signs.count(1)

def run(m,copies=2,extra=False):
    age,past={},{}
    def put(i,time,*parents):
        age[i]=B(time)
        past[i]=set(parents).union(*(past[a] for a in parents))
        assert all(age[a].r<age[i].l for a in past[i])
    for i,l in enumerate((Q(-5,4),0,1,2,3)):
        put(i,l,*([i-1] if i else []))
    for a in 'AB':
        last=4
        for i in range(1,10):
            put(a+str(i),3+i,last)
            last=a+str(i)
    data=[(3,3)]*m+[j for j in cells(matrices[1]) if j!=(3,3)]
    for i,(a,b) in enumerate(data):
        put(('e',i),13,'A'+str(10-a),'B'+str(10-b))
        put(('f',i),13+x,('e',i))
        put(('g',i),13+Y[a,b],('f',i))
    old=set(age)
    names=[(tag,i) for i in range(m) for tag in 'efg']
    assert len(old-set(names))==59
    for i in range(m//2):
        put(('h',i),13+t,('g',2*i),('g',2*i+1))
        for j in range(copies):
            put(('k',i,j),13+v,('h',i))
            put(('l',i,j),13+w,('k',i,j))
        put(('q',i),13+q,*(('l',i,j) for j in range(copies)))
        put(('r',i),13+r,('q',i))
    u=zero(lambda a:a*(Q(137,2)+m*a*a)-T,3,d)
    put('p',13+u,*(('e',i) for i in range(m)))
    if extra:
        put('p2',13+u,*(('e',i) for i in range(m)))
    put('s',13+d,'p',*(('r',i) for i in range(m//2)))
    if m==6 and copies==2:
        assert len(past['s'])==19+18+21+1 and 'p2' not in past['s']
    R={i:Box(0) for i in age}
    A=[[Box(0) for _ in names] for i in names]
    pos=dict(zip(names,range(len(names))))
    M={}
    for j in list(age)[4:]:
        terms=[]
        M[j]=Box(Q(137,2))
        bvec={}
        for i in past[j]:
            n=sum(i in past[k] for k in past[j])
            if n>=4: continue
            assert not (j not in old and i in old-set(names))
            gap=age[j]-age[i]
            c=(1,-9,16,-8)[n]
            M[j]+=c*gap**2
            terms.append((i,c,gap))
        if not admissible(M[j]):
            print('STOP',m,copies,j,M[j],'u',u)
            assert M[j].r<0 or M[j].l>limit
            return j
        for i,c,gap in terms:
            R[i]+=c*gap*M[j]
            R[j]-=c*gap*M[j]
            changes=[(pos[a],s0) for a,s0 in ((i,-1),(j,1)) if a in pos]
            for k,sgn in changes:
                bvec[k]=bvec.get(k,0)+c*gap*sgn
                for l,sg in changes: A[k][l]-=M[j]*c*sgn*sg
        for k,b in bvec.items():
            for l,b2 in bvec.items(): A[k][l]-=2*b*b2
    if extra:
        assert M['p'].ends()==M['p2'].ends()
        assert all(942<R['e',i].l<R['e',i].r<943 for i in range(m))
        assert all(R[j,i].l<=0<=R[j,i].r for j in 'fg' for i in range(m))
        print('Zweites p',len(age),len(past['s']),R['e',0],R['p2'],R['s'])
        return 'unsichtbar'
    if copies==1:
        print('Ein Pfad je Paar',*(str(R[tag,0]) for tag in 'efg'))
        assert all(R[tag,0].l*R[tag,0].r>0 for tag in 'efg')
        return 'Fehler'
    assert all(R[i].l<=0<=R[i].r and R[i].r-R[i].l<Q('1e-14') for i in names)
    assert all(R[j].l*R[j].r>0 for j in set(age)-old)
    total=sum(R.values())
    assert total.l<=0<=total.r and total.r-total.l<Q('1e-12')
    if m==6:
        for j in [('h',0),('k',0,0),('l',0,0),('q',0),('r',0),'p','s']:
            print('M,R',j,M[j],R[j])
        print('f plus/minus',A[1][1]+A[4][4]+2*A[1][4],A[1][1]+A[4][4]-2*A[1][4])
    # Permutationsinvariante Richtungen. Alle e, f bzw. g gruppenweise gleich.
    C=[[sum(A[i][j] for i in range(a,3*m,3) for j in range(b,3*m,3))
        for b in range(3)] for a in range(3)]
    sig,sym=inertia(A),inertia(C)
    assert sig==((2*m,m) if m<=12 else (2*m+1,m-1))
    assert sym==((2,1) if m<=12 else (3,0))
    print('m',m,'Orte',len(age),'u',u,'M_s',M['s'],'Trägheit',sig,sym)
    return 'gut'
for m in range(4,18,2): assert run(m)=='gut'
assert run(18)=='s'
assert run(6,1)=='s'
assert run(6,extra=True)=='unsichtbar'
# Unabhängige Zeitfehler für q_i, r_i und s, ohne die bereits
# abgeschlossenen Ereignisse zu ändern.
a,b,c=[near(z,'0.001') for z in (q,r,d)]
assert w.r<a.l<a.r<b.l<b.r<c.l
u=zero(lambda z:z*(Q(137,2)+6*z*z)-T,3,d)
assert u.r<c.l
A=Q(137,2)+2*((a-w)**2-9*(a-v)**2)
B1=Q(137,2)+(b-a)**2-18*(b-w)**2+32*(b-v)**2
C=Q(137,2)+(c-u)**2+3*((c-b)**2-9*(c-a)**2+32*(c-w)**2-16*(c-v)**2)
Rs=-C*((c-u)+3*((c-b)-9*(c-a)+32*(c-w)-16*(c-v)))
assert all(map(admissible,(A,B1,C))) and Rs.r<0
print('Zeitband M_q M_r M_s R_s',A,B1,C,Rs)
print('PASS N216–217')

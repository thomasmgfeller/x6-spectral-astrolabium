# SPDX-License-Identifier: Apache-2.0
"""N232–234, N237. Intervallgrundlage aus N228/ressource (83ce1658)."""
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
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations


@lru_cache(None)
def side(b):
    return zero(lambda a:a*(Q(137,2)+b*a*a)-T,3,d)

def partitions(n,low=4):
    if n==0:yield ()
    for i in range(low,n+1):
        for rest in partitions(n-i,i):yield (i,)+rest

from itertools import product
sigma=z*z/4096
def fmt(j):
    return '%.8f'%float(B(j).mid())
# N233. Ein Paar, zwei ganzzahlige Eingänge à 2 bei e.
solutions=[(a,b,k,a+b-k) for a,b in product(range(3),repeat=2) for k in range(a+b+1)]
assert len(solutions)==27
assert [s for s in solutions if min(*s,2-s[0],2-s[1])>0]==[(1,1,1,1)]
print('Flüsse für drei Paare',len(solutions)**3,'streng positiv',1)
# m Zweige, h-Paare und p-Blöcke sind zwei Partitionen desselben Schnitts.
def components(parts):
    todo=list(parts)
    while todo:
        group=[todo.pop()]
        support=set(group[0])
        while True:
            add=[a for a in todo if support.intersection(a)]
            if not add:break
            for a in add:
                todo.remove(a)
                group.append(a)
                support.update(a)
        yield group

def trial(blocks,pairs=None,one=False,med=False,delay=0,detail=False):
    m=sum(blocks)
    if pairs is None:pairs=[(i,i+1) for i in range(0,m,2)]
    assert sorted(sum(pairs,()))==list(range(m))
    age,past,parents,M,R,action,flux={},{},{},{},{},{},Counter()
    bad=[]
    ledger={}
    def paths(a,j):
        if a==j:yield ()
        else:
            for b in parents[j]:
                if a==b or a in past[b]:
                    for p in paths(a,b):yield p+((b,j),)
    def put(i,time,*ps):
        assert i not in age
        age[i]=B(time)
        parents[i]=ps
        past[i]=set(ps).union(*(past[a] for a in ps))
        assert all(age[a].r<age[i].l for a in past[i])
        D=Box(0)
        terms=[]
        for a in past[i]:
            n=sum(a in past[j] for j in past[i])
            if n>=4:continue
            c=(1,-9,16,-8)[n]
            gap=age[i]-age[a]
            D+=c*gap**2
            terms.append((a,c*gap))
        M[i]=Q(137,2)+D
        weight=Box(Q(1,8)) if i in range(4) else z*M[i]*Q(1,4096)
        if weight.l<=0 or weight.r>=1:
            assert i[0]=='s' and weight.l>1
            bad.append(i)
        action[i]=1024*(weight-Q(1,8))**2-weight*(19+z*D)*Q(1,2)
        R[i]=Box(0)
        for a,val in terms:
            f=val*weight*(4096/z)
            R[a]+=f
            R[i]-=f
            if detail:
                routes=list(paths(a,i))
                assert routes
                for route in routes:
                    for link in route:flux[link]+=f*Q(1,len(routes))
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
    before=R.copy()
    # Signierte Herkunft je e. Die beiden Marken sind Zusatzdaten.
    for i in range(m):
        ledger['e',i]={('seite',i)}
        ledger['g',i]={('paar',i)}
    def create(j,time,ps,portion=None):
        assert ps and all(ledger[i] for i in ps)
        selected=[(i,ledger[i].copy() if portion is None else {portion}) for i in ps]
        assert all(a<=ledger[i] for i,a in selected)
        put(j,13+time,*ps)
        if j in bad:return
        ledger[j]=set()
        for i,a in selected:
            ledger[i]-=a
            ledger[j]|=a
        assert sum(map(len,ledger.values()))==len(set.union(*ledger.values()))==2*m
    ends={}
    for i,pair in enumerate(pairs):
        ps=[('g',a) for a in pair]
        if med and i==0:
            create(('a',i),(t+y)*Q(1,2),ps)
            ps=[('a',i)]
        h=('h',i)
        create(h,t,ps)
        ls=[]
        for packet in sorted(ledger[h]):
            k=('k',packet[1])
            l=('l',packet[1])
            create(k,v,[h],packet)
            create(l,w,[k])
            ls.append(l)
        create(('q',i),q,ls)
        create(('r',i),r,[('q',i)])
        ends[pair]=('r',i)
    offset=0
    for i,b in enumerate(blocks):
        block=tuple(range(offset,offset+b))
        create(('p',i),side(b)+delay,[('e',j) for j in block])
        ends[block]=('p',i)
        offset+=b
    groups=[list(ends)] if one else list(components(ends))
    for i,group in enumerate(groups):
        ps=[ends[part] for part in group]
        arrivals=set.union(*(ledger[j] for j in ps))
        assert {a for tag,a in arrivals if tag=='seite'}=={a for tag,a in arrivals if tag=='paar'}
        create(('s',i),d,ps)
        size=sum(len(a) for a in group if len(a)==2)
        expect=Q(137,2)+sum((d-side(len(a))-delay)**2 for a in group if len(a)>2)+Q(size,2)*(
            (d-r)**2-9*(d-q)**2+32*(d-w)**2-16*(d-v)**2)
        assert (M['s',i]-expect).l<=0<=(M['s',i]-expect).r
    assert all(R[a].ends()==before[a].ends() for a in old-set(names))
    for a in names:
        if med and a[1]<2:
            assert R[a].l*R[a].r>0
        elif delay and a[0]=='e':assert R[a].l>0
        else:assert R[a].l<=0<=R[a].r and R[a].r-R[a].l<Q('1e-13')
    assert sum(R.values()).l<=0<=sum(R.values()).r
    if not bad:assert all(not s for j,s in ledger.items() if j[0]!='s')
    assert all(R[j].l*R[j].r>0 for j in set(R)-old)
    if detail and m==6 and not (med or delay):
        cut=old|{i for i in set(age)-old if i[0] in 'hk'}
        assert all(past[j]<=cut for j in cut)
        for subset in (old,cut):
            val=sum(R[j] for j in subset)
            print('Ideal',len(subset),fmt(val))
            assert val.l>19000 if subset==old else val.r < -30700
        assert flux[('k',0),('l',0)].r < -6060
    if detail:
        print('Fall',blocks,'global',one,'Zusatz',med,'Verzug',delay,'N',len(age),'S',fmt(sum(action.values())),'STOP',len(bad))
        for a in names[:3]:print(a,fmt(R[a]))
        for j in age:
            if j not in old:print(j,fmt(M[j]),fmt(z*M[j]*Q(1,4096)),fmt(action[j]),fmt(R[j]))
        divergence={a:Box(0) for a in age}
        for (a,b),f in sorted(flux.items(),key=lambda item:repr(item[0])):
            divergence[a]+=f
            divergence[b]-=f
            if (a in names[:3] or a not in old and a[1]==0 or b==('e',0)):print('Q',a,b,fmt(f))
        for a in age:
            residual=divergence[a]-R[a]
            assert residual.l<=0<=residual.r and residual.r-residual.l<Q('1e-11')
        if not med and not delay:
            assert flux[('e',0),('p',0)].l>942
    return len(groups),not bad,sum(action.values()),M['s',0],R['s',0]

for opts in ({},{'med':True},{'delay':Q(1,100)}):trial((6,),detail=True,**opts)
for opts in ({},{'one':True},{'pairs':[(0,4),(1,5),(2,3),(6,7)]}):
    trial((4,4),detail=True,**opts)
trial((8,),detail=True)
trial((6,6,6),detail=True)
# Anzahl beschrifteter Paarungen pro Multimenge der Komponentengrössen.
def ways(n):
    if n%2:return 0
    if not n:return 1
    return (n-1)*ways(n-2)
@lru_cache(None)
def counts(bs):
    if not bs:return {():1}
    n=sum(bs)
    out=Counter()
    for k in range(1,len(bs)):
        for ix in combinations(range(1,len(bs)),k-1):
            front=(bs[0],)+tuple(bs[i] for i in ix)
            rest=tuple(bs[i] for i in range(1,len(bs)) if i not in ix)
            size=sum(front)
            join=counts(front).get((size,),0)
            for other,count in counts(rest).items():
                if join*count:out[tuple(sorted((size,)+other))]+=join*count
    left=ways(n)-sum(out.values())
    assert left>=0
    if left:out[n,]=left
    return dict(out)
for n in range(4,19,2):
    for bs in partitions(n):
        ways_by_size=counts(bs)
        assert sum(ways_by_size.values())==ways(n)
        g,ok,_,ms,_=trial(bs,one=True)
        assert ok==(n<=16)
        g2,ok2,*_=trial(bs)
        assert g2==sum(sum(bs[:i])%2==0 for i in range(1,len(bs)+1))
        assert ok2==(n<=16 or g2>1)
        good=sum(c for sizes,c in ways_by_size.items() if max(sizes)<=16)
        print('Transfer',bs,'M_gemeinsam',fmt(ms),'lokal',g2,ok2,'Erfolg',Q(good,ways(n)),sorted(ways_by_size.items()))
assert counts((4,4))=={(4,4):9,(8,):96}
assert 1-Q(counts((6,6,6))[18,],ways(18))==Q(683,51051)

# Eintreffen an den Enden, Modell mit gemeinsamem, unteilbarem
# Zusammenführen nur benachbarter Teilmengen. Zustand = offene und
# abgeschlossene Gruppen. Keine Abfrage aller aktiven Zweige beim Abschluss.
def stream(bs,pairs):
    labels=[frozenset(range(sum(bs[:i]),sum(bs[:i+1]))) for i in range(len(bs))]
    labels+=list(map(frozenset,pairs))
    assert len(set(labels))==len(labels)
    def step(state,packet):
        waiting,done=map(set,state)
        if any(packet in block for block in waiting|done):return state
        near={block for block in waiting if any(p&packet for p in block)}
        new=frozenset({packet}).union(*near)
        waiting-=near
        def collect(pair):
            return frozenset().union(*(p for p in new if (len(p)==2)==pair))
        if collect(True)==collect(False):done.add(new)
        else:waiting.add(new)
        return frozenset(waiting),frozenset(done)
    states={0:(frozenset(),frozenset())}
    total=0
    for mask in range(1<<len(labels)):
        for i,packet in enumerate(labels):
            nxt=mask|(1<<i)
            s2=step(states[mask],packet)
            assert states.setdefault(nxt,s2)==s2
            total+=1
    pending,done=states[len(states)-1]
    assert not pending
    expected={frozenset(map(frozenset,group)) for group in components([tuple(a) for a in labels])}
    assert done==expected
    print('Empfang',bs,len(states),total,len(done))
    return len(done)
for n in (6,8,18):
    bs={6:(6,),8:(4,4),18:(6,6,6)}[n]
    assert stream(bs,[(i,i+1) for i in range(0,n,2)])==len(bs)
    assert stream(bs,[(i,(i+1)%n) for i in range(1,n,2)])==1
print('PASS N232–234 N237')

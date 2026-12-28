# SPDX-License-Identifier: Apache-2.0
"""N222, N224–227. Box und Zeitklammern aus N216–217 (1133696e)."""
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

# Zusätzliche Buchführung. Jeder Eingang hat eine unveränderliche
# e-Vergangenheit. Aktive Bestände getrennt von den alten Uhrprotokollen.
class Flow:
    def __init__(self,m):
        self.ledger={}
        self.cone={}
        self.used=set()
        for i in range(m):
            for a in 'eg':
                j=(a,i)
                self.ledger[j]={frozenset({i}):frozenset({j})}
                self.cone[j]=frozenset({i})
        self.source=self.live()
    def live(self):
        tokens=[t0 for store in self.ledger.values() for pack in store.values() for t0 in pack]
        assert len(tokens)==len(set(tokens))
        return frozenset(tokens)
    def fire(self,j,parents,choice=None):
        assert parents and len(set(parents))==len(parents) and j not in self.ledger
        if any(not self.ledger.get(p) or p in self.used for p in parents):return False
        if len(parents)==1:
            a=parents[0]
            if choice is None:
                if len(self.ledger[a])!=1:return False
                choice=next(iter(self.ledger[a]))
            if choice not in self.ledger[a]:return False
        out={}
        for p in parents:
            self.used.add(p)
            packet=self.ledger[p].pop(choice) if len(parents)==1 else frozenset().union(*self.ledger[p].values())
            if len(parents)>1:self.ledger[p].clear()
            elif self.ledger[p]:self.used.remove(p)
            key=self.cone[p]
            out[key]=out.get(key,frozenset())|packet
        self.ledger[j]=out
        self.cone[j]=frozenset().union(*out)
        assert self.live()==self.source
        return True

def partitions(n,low=4):
    if n==0:yield ()
    for i in range(low,n+1):
        for rest in partitions(n-i,i):yield (i,)+rest

def run(blocks,cross=False,delay=Q(0)):
    m=sum(blocks)
    age,past={},{}
    def put(i,time,*parents):
        assert i not in age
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
    flow=Flow(m)
    def fire(j,u,ps,choice=None):
        assert flow.fire(j,ps,choice)
        put(j,13+u,*ps)
        assert flow.cone[j]==frozenset(i for i in range(m) if ('e',i) in past[j])
    rs=[]
    for i in range(m//2):
        h=('h',i)
        fire(h,t,[('g',2*i),('g',2*i+1)])
        ls=[]
        for lane in list(flow.ledger[h]):
            k=('k',i,len(ls))
            l=('l',i,len(ls))
            fire(k,v,[h],lane)
            fire(l,w,[k])
            ls.append(l)
        assert len(ls)==2 and not flow.fire('extra',[h],lane)
        fire(('q',i),q,ls)
        assert len(flow.ledger['q',i])==1
        fire(('r',i),r,[('q',i)])
        rs.append(('r',i))
    order=list(range(m))
    if cross:order=order[::2]+order[1::2]
    ps=[]
    for i,b in enumerate(blocks):
        group=[('e',a) for a in order[:b]]
        order=order[b:]
        p=('p',i)
        fire(p,side(b)+delay,group)
        ps.append(p)
        assert not flow.fire('duplicate',group)
    assert not order
    # Vorschlag für s vor Prüfung seiner Zulässigkeit. Keine Freigabe bei STOP.
    fire('s',d,rs+ps)
    assert sum(map(len,flow.ledger['s'].values()))==2*m
    assert all(not z for a,z in flow.ledger.items() if a!='s')
    counts=Counter(j[0] for j in set(age)-old)
    assert [counts[i] for i in 'hklpqrs']==[m//2,m,m,len(blocks),m//2,m//2,1]
    M={}
    R={i:Box(0) for i in age}
    support=set()
    for j in list(age)[4:]:
        terms=[]
        M[j]=Box(Q(137,2))
        for a in past[j]:
            n=sum(a in past[i] for i in past[j])
            if n>3:continue
            c=(1,-9,16,-8)[n]
            gap=age[j]-age[a]
            terms.append((a,c,gap))
            M[j]+=c*gap**2
            if j not in old:support.add(a)
        if not admissible(M[j]):
            assert j=='s' and M[j].l>limit and m==18
            return M[j],False
        for a,c,gap in terms:
            R[a]+=c*gap*M[j]
            R[j]-=c*gap*M[j]
    assert not support&(old-set(names))
    if delay:
        assert m==6 and blocks==(6,)
        assert all(R['e',i].l>0 for i in range(m))
        assert all(R[tag,i].l<=0<=R[tag,i].r for tag in 'fg' for i in range(m))
        print('Verspätung',delay,'E',R['e',0],'M_s',M['s'])
    else:
        assert all(R[i].l<=0<=R[i].r and R[i].r-R[i].l<Q('1e-13') for i in names)
    assert all(R[i].l*R[i].r>0 for i in set(age)-old)
    total=sum(R.values())
    assert total.l<=0<=total.r and total.r-total.l<Q('1e-11')
    if m==6 and not delay:
        h,k,l,a,b=(M[j] for j in [('h',0),('k',0,0),('l',0,0),('q',0),('r',0)])
        assert k.r<l.l and a.r<b.l and (k+l).l>(a+b).r and h.r<2*k.l
        print('N222 M_k+M_l M_q+M_r',k+l,a+b)
    if m in (6,8) and not delay:
        print('Aufbau',blocks,'quer',cross,len(age),'M_s',M['s'],'R_s',R['s'])
        for j in [('h',0),('k',0,0),('l',0,0),('p',0),('q',0),('r',0),'s']:
            print(j,M[j],R[j])
    return M['s'],True

# Konkurrenz. Alle zeitlich nacheinander abgearbeiteten Kantenangebote
# auf vier g. Keine Auswahl anhand einer Nummer im Modell.
edges=list(combinations(range(4),2))
match=Counter()
for seq in permutations(edges):
    f=Flow(4)
    accepted=[]
    for i,j in seq:
        if f.fire(('h',i,j),[('g',i),('g',j)]):accepted.append((i,j))
    assert len(accepted)==2
    match[tuple(sorted(accepted))]+=1
assert len(match)==3 and set(match.values())=={240}
print('N224 K4',sum(match.values()),'Reihenfolgen',sorted(match.values()))
f=Flow(4)
for i,j in [(1,2),(0,1),(2,3)]:f.fire(('h',i,j),[('g',i),('g',j)])
assert sum(bool(f.ledger['g',i]) for i in range(4))==2
print('Pfad mit mittlerer Kante zuerst: zwei g übrig')
# Lokale Konkurrenz zwischen allen Seitenangeboten ab vier e.
for m in (6,8):
    sizes=Counter()
    for i in range(4,m+1):
        for offer in combinations(range(m),i):
            f=Flow(m)
            assert f.fire('p',[('e',j) for j in offer])
            left=[('e',j) for j in range(m) if f.ledger['e',j]]
            if len(left)>=4:
                assert f.fire('p2',left)
                left=[]
            assert not f.fire('p3',[('e',j) for j in range(m)])
            sizes[len(left)]+=1
    print('Erstes Angebot',m,'Restzahl:Häufigkeit',sorted(sizes.items()))
# Ein Schritt pro Angebot, keine globale Fortschrittsgarantie.
for n in range(5):
    f=Flow(6)
    parents=[('e',j) for j in range(6)]
    p=sum(f.fire(('p',j),parents) for j in range(n))
    assert f.fire('h',[('g',0),('g',1)])
    k=sum(f.fire(('k',j),['h'],frozenset({j%2})) for j in range(n))
    assert (p,k)==(min(n,1),min(n,2))
    print('Angebote',n,'p k',p,k)
# Alle zeitordnungstreuen Interleavings zweier getrennter Prüf-/Schreibschritte.
race=Counter()
for seq in permutations('AaBb'):
    if seq.index('A')>seq.index('a') or seq.index('B')>seq.index('b'):continue
    avail=True
    seen={}
    accepted=0
    for z0 in seq:
        if z0.isupper():seen[z0]=avail
        elif seen[z0.upper()]:
            accepted+=1
            avail=False
    race[accepted]+=1
assert race=={1:2,2:4}
print('N226 Ohne Atomizität',sorted(race.items()))
for m in range(4,19,2):
    rows=[run(blocks) for blocks in partitions(m)]
    assert all(ok==(m<=16) for _,ok in rows)
    print('N227',m,len(rows),sum(ok for _,ok in rows),'M_s Grenzen',
          min(a.l for a,_ in rows)*1000//1,-(-max(a.r for a,_ in rows)*1000//1))
    if m==8:
        x1=run((4,4),True)
        assert x1[0].ends()==rows[0][0].ends()
assert run((6,),delay=Q(1,100))[1]
# Fehlende Anfangseinheit e5: ein Sechserangebot blockiert,
# eine Vierergruppe ist noch möglich. Kein partieller Verbrauch.
f=Flow(6)
f.ledger['e',5].clear()
f.source=f.live()
assert len(f.source)==11 and not f.fire('all',[('e',i) for i in range(6)])
assert f.live()==f.source and f.fire('sub',[('e',i) for i in range(4)])
assert f.live()==f.source and len(f.ledger['e',4])==1
print('Defekte Präparation: 11 Einheiten, 6 blockiert, 4 möglich')
# Gleiches h, aber dasselbe Eingangspaket zweimal angefordert
f=Flow(6)
assert f.fire('h',[('g',0),('g',1)])
assert f.fire('k',['h'],frozenset({0}))
assert not f.fire('k2',['h'],frozenset({0})) and len(f.ledger['h'])==1
print('Gleiche Spur erneut: abgewiesen, eine Spur übrig')
print('PASS N222 N224–N227')

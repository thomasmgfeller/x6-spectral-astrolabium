# SPDX-License-Identifier: Apache-2.0
"""N252–254. Kontaktinformation, Einzelausgaben und konkrete Zwischenorte."""
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod, factorial
from functools import lru_cache
from collections import Counter
if not __debug__: raise SystemExit('Bitte ohne -O starten')

# Gleichverteilte perfekte Paarung bei vorgegebener 6+6+6-Gruppierung.
@lru_cache(None)
def counts(sizes,hit):
    if sum(sizes)==0: return (1,int(hit!=7),int(hit==0))
    rest=list(sizes)
    i=next(k for k,n in enumerate(rest) if n)
    rest[i]-=1
    res=[0,0,0]
    for j,n in enumerate(rest):
        if n:
            rest[j]-=1
            cut=hit if i==j else hit|(1<<i)|(1<<j)
            for k,v in enumerate(counts(tuple(rest),cut)): res[k]+=n*v
            rest[j]+=1
    return tuple(res)

N,C,D=counts((6,6,6),0)
P=factorial(18)//(factorial(6)**3*6)
assert N==prod(range(1,18,2)) and C==461025 and D==15**3
assert P*C%N==P*D%N==0
print('N252 Paarungen / kompatibel / rein intern',N,C,D)
print('Partitionen je Paarung / kompatibel / rein intern',P,P*C//N,P*D//N)
print('Zwei hoch Informationsgrenze (Bit)',Q(N,C),Q(N,D))

# Zwei konkurrierende Anträge, sechs lokale Register. Antwortmöglichkeiten
# A,B oder keine Antwort. Alle Zuordnungen, keine Zufallsannahme.
for q in range(1,7):
    hist=Counter()
    for replies in product('AB-',repeat=6):
        n=sum(replies.count(k)>=q for k in 'AB')
        if '-' not in replies: hist[n]+=1
        assert not (q>3 and n==2)
    print('N253 Quote',q,'0/1/2 Abschlüsse ohne Verlust',hist[0],hist[1],hist[2])
    assert (hist[2]==0)==(q>=4)
    assert (hist[0]==0)==(q<=3)
assert hist[1]==2 and hist[0]==62
# Alle Umbenennungen eines Konkurrenzfalls, einschliesslich Wiederholungen.
def grant(stream,limit):
    used={}
    for key,bid in stream:
        used.setdefault(key,bid)
    return tuple(b for b in 'AB' if list(used.values()).count(b)>=limit)
for rename in permutations(range(6)):
    stream=[(key,'A' if i<3 else 'B') for i,key in enumerate(rename)]
    stream+=list(reversed(stream))+[(key,bid) for key in rename for bid in 'AB']
    assert grant(stream,3)==('A','B') and grant(stream,4)==()
print('N253 720 Umbenennungen mit Wiederholung geprüft')

@dataclass(frozen=True)
class Ball:
    mid:Q
    rad:Q=Q(0)
    def __add__(self,z):
        z=B(z)
        return Ball(self.mid+z.mid,self.rad+z.rad)
    __radd__=__add__
    def __neg__(self):return Ball(-self.mid,self.rad)
    def __sub__(self,z):return self+(-B(z))
    def __rsub__(self,z):return B(z)+(-self)
    def __mul__(self,z):
        z=B(z)
        return Ball(self.mid*z.mid,abs(z.mid)*self.rad+abs(self.mid)*z.rad+self.rad*z.rad)
    __rmul__=__mul__
    def __pow__(self,k):
        assert k==2
        return self*self
    def bound(self):return abs(self.mid)+self.rad
    def positive(self):return self.mid>self.rad

def B(z):return z if isinstance(z,Ball) else Ball(Q(z))
def label(z):
    assert z.rad<Q('1e-10')
    return '%.7f'%z.mid

A=Q('68.5')
x=Q(1,64)
@lru_cache(None)
def gap(i,j):
    a,b=10-i,10-j
    V=Q('36.5')-a*a-b*b-2*x*(a+b)-x*x
    def f(y):
        W=Q('36.5')+(y-x)**2-9*y*y+8*((a+y-1)**2+(b+y-1)**2)
        return 9*y*W-(69-4*(a+b))-x*V
    lo,hi=x,Q(1,4)
    assert f(lo)<0<f(hi)
    for _ in range(135):
        mid=(lo+hi)/2
        if f(mid)<0:lo=mid
        else:hi=mid
    return Ball((lo+hi)/2,(hi-lo)/2)

# Von N218 eingeschlossene Zeiten
v,w,u=[Ball(Q(i),Q('1e-24')) for i in (
    '1.1302535815693234925642953702369783303949',
    '1.6546779384267402702929821055663844881126',
    '4.6956479011719660864534192950407365185382')]
T=u*(A+6*u*u)
y=gap(7,7)
assert (T-942).positive() and (y-Q('.048')).positive()
assert 942+16*Q('.048')*A-8*7*Q('.25')*71>0
V=Q('18.5')-12*x-x*x
W=Q('36.5')+(y-x)**2-9*y*y+16*(2+y)**2

def fn(a,b,c):
    M=A+2*((a-y)**2-9*(a-x)**2+16*a*a)
    N=A+(b-a)**2+2*(-9*(b-y)**2+16*(b-x)**2-8*b*b)
    O=A+(c-b)**2-9*(c-a)**2+2*(16*(c-y)**2-8*(c-x)**2)
    return (T+64*a*M-128*b*N,
            V*(6+x)+W*(y-x)-36*(a-x)*M+256*(b-x)*N-176*(c-x)*O,
            -W*(32-x+8*y)+4*(a-y)*M-144*(b-y)*N+352*(c-y)*O)
pt=[Q(i) for i in ['.15249364617969150544875337876383303',
                   '.18416055004432218944114888657563634',
                   '.24114075753681517962566371004185119']]
rho=Q('1e-19')
abc=[Ball(i,rho) for i in pt]
def jac(z):
    J=[]
    for k in range(3):
        rows=[fn(*(v+(i==k)*h for i,v in enumerate(z))) for h in (-2,-1,1,2)]
        J.append([(a-8*b+8*c-d)*Q(1,12) for a,b,c,d in zip(*rows)])
    return list(zip(*J))

J=jac(abc)
H=[[v.mid for v in row]+[Q(i==k) for k in range(3)] for i,row in enumerate(J)]
for k in range(3):
    H[k]=[z/H[k][k] for z in H[k]]
    for j in range(3):
        if j!=k:H[j]=[z-H[j][k]*t for z,t in zip(H[j],H[k])]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
for i,row in enumerate(H):
    gain=sum((dot(row[3:],col)-int(i==j)).bound() for j,col in enumerate(zip(*J)))
    err=dot(row[3:],fn(*pt)).bound()
    assert gain<Q('1e-10') and err<rho/100
    print('N254 Zeile',i,'Kontraktion, Rest / Radius %.4g %.4g'%(gain,err/rho))

def network(mode):
    nodes={}
    def put(key,t,*parents):
        assert key not in nodes
        nodes[key]=B(t),set(parents)
    for i,t in enumerate((Q(-57,4),-13,-12,-11,-10)):
        put('c'+str(i),t,*(['c'+str(i-1)] if i else []))
    for arm in 'AB':
        for i in range(1,10):put(arm+str(i),i-10,arm+str(i-1) if i>1 else 'c4')
    for i,(j,k) in enumerate([(7,7)]*6+[(5,8),(6,6),(6,9),(8,5),(8,8),(9,6)]*2):
        put('e'+str(i),0,'A'+str(j),'B'+str(k))
        put('f'+str(i),x,'e'+str(i))
        put('g'+str(i),gap(j,k),'f'+str(i))
    for j in range(3):
        parents=['g'+str(2*j),'g'+str(2*j+1)]
        if not j and mode!='Basis':
            a,b,c=abc
            for i in range(4):put('X'+str(i),a,*parents)
            for i in range(16):put('Y'+str(i),b,'X'+str(i//4))
            parents=[]
            for i in range(22+int(mode=='Kopie')-int(mode=='Ausfall')):
                key='Z'+str(i)
                put(key,c+(Q('0.001') if mode=='Spät' and i==21 else 0),'Y'+str(i if i<16 else 0))
                parents.append(key)
        put('h'+str(j),Q('.25'),*parents)
        for i in [2*j,2*j+1]:
            put('k'+str(i),v,'h'+str(j))
            put('l'+str(i),w,'k'+str(i))
        put('q'+str(j),Q('1.7'),'l'+str(2*j),'l'+str(2*j+1))
        put('r'+str(j),Q('1.8'),'q'+str(j))
    put('p',u,*['e'+str(i) for i in range(6)])
    put('s',Q('5.5'),'p','r0','r1','r2')
    return nodes

def calc(nodes,fixed):
    @lru_cache(None)
    def past(i):
        t,ps=nodes[i]
        assert all((t-nodes[k][0]).positive() for k in ps)
        return ps.union(*(past(k) for k in ps))
    R={i:B(0) for i in nodes}
    z=Q(1062,137)
    mass={}; weights={}; act={}
    for j,(t,_) in nodes.items():
        terms=[]
        for i in past(j):
            n=sum(i in past(k) for k in past(j))
            if n<4:terms.append((i,t-nodes[i][0],(1,-9,16,-8)[n]))
        D=sum((c*d*d for _,d,c in terms),B(0))
        mass[j]=M=A+D
        weights[j]=r=B(Q(1,8)) if j in fixed else M*z*Q(1,4096)
        act[j]=1024*(r-Q(1,8))**2-r*(19+z*D)*Q(1,2)
        for i,d,c in terms:
            flow=c*d*r*(4096/z)
            R[i]+=flow
            R[j]-=flow
    assert sum(R.values()).mid==0
    return {k:(mass[k],weights[k],act[k],R[k]) for k in nodes}

fixed={'c'+str(i) for i in range(4)}
goals={r+str(i) for r in 'efg' for i in range(6)}
old=dict(list(network('Basis').items())[:77])
held=set(old)-goals
assert len(held)==59
ref=calc(old,fixed)
for mode in ('Basis','Netz','Spät','Ausfall','Kopie'):
    nodes=network(mode)
    out=calc(nodes,fixed)
    assert all(out[k]==ref[k] for k in held)
    bad=sorted(k for k,(_,r,_,_) in out.items() if (r-1).positive() or (-r).positive())
    assert all((r.positive() and (1-r).positive()) or k in bad for k,(_,r,_,_) in out.items())
    zeros=sum(out[k][3].bound()<Q('1e-12') for k in goals)
    S=sum(i[2] for i in out.values())
    if mode=='Basis':S0=S
    assert not bad and zeros==(18 if mode in ('Basis','Netz') else 14)
    assert all((out[k][3].bound()<Q('1e-12') and abs(out[k][3].mid)<=out[k][3].rad)
               or abs(out[k][3].mid)-out[k][3].rad>Q('0.5') for k in goals)
    print(mode,len(out),'S',label(S),'ΔS',label(S-S0),'Zielnullen',zeros,'unverändert 59, verworfen',bad)
    print('R e0 f0 g0',*(label(out[k][3]) for k in ('e0','f0','g0')))
    if mode=='Netz':
        assert zeros==18 and not bad
        # Jede Z-Kante trägt eine Einheit. Flüsse bis zum g-Paar zurückrechnen.
        carry=Counter({'Z'+str(i):1 for i in range(22)})
        for name in reversed(list(nodes)):
            if name.startswith(('Z','Y','X')):
                parents=nodes[name][1]
                assert carry[name]>=len(parents) and carry[name]%len(parents)==0
                for mother in parents:carry[mother]+=carry[name]//len(parents)
        assert carry['g0']==carry['g1']==11 and len(nodes['h0'][1])==22
        print('Zufluss pro g an die vier X',*(carry['X'+str(i)]//2 for i in range(4)))
        keys=list(nodes)
        rename={k:(53*i+11)%len(keys) for i,k in enumerate(keys)}
        renamed={rename[k]:(nodes[k][0],{rename[p] for p in nodes[k][1]}) for k in reversed(keys)}
        assert calc(renamed,{rename[k] for k in fixed})=={rename[k]:out[k] for k in keys}
        print('Umbenennung aller Orte bestätigt. Ort M w Einzelwirkung R')
        for k,zs in out.items():print(k,*(label(z) for z in zs))
print('PASS')

# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from itertools import product, combinations, permutations
from math import comb, perm, factorial
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kern import Order,Q,D,A,L,r,band,iv,x,side,v,ell
M=2**16
dt=x/4
step=Q(1,2**26)

def elect(word,offers,strict=True):
    k=len(word)
    near=[[None,None] for _ in word]
    seen=[set() for _ in word]
    for a,b in offers:
        for i,j in [(a,b),(b,a)]:
            if j in seen[i]:continue
            seen[i].add(j)
            z=word[j]-word[i]
            if z==0:return None
            h=int(z>0)
            old=near[i][h]
            if old is None or abs(z)<abs(word[old]-word[i]):
                near[i][h]=j
    if strict and any(len(s)!=k-1 for s in seen):return None
    return {(i,j) for i in range(k) for j in near[i] if j is not None and i<j and i in near[j]}

def ref(w):
    if len(set(w))<len(w):return None
    v=sorted(range(len(w)),key=lambda i:w[i])
    return {tuple(sorted(t)) for t in zip(v,v[1:])}

for k in range(2,7):
    pairs=list(combinations(range(k),2))
    n=0
    for word in product(range(k),repeat=k):
        ok=ref(word)
        assert ok==elect(word,pairs)==elect(word,pairs[::-1]+pairs)
        n+=ok is not None
    assert n==factorial(k)
    print('words',k,k**k,n)
a=list(combinations(range(4),2))
assert all(elect([3,1,2,0],p)==ref([3,1,2,0]) for p in permutations(a))
for k in (4,8,16,32):
    pairs=set(combinations(range(k),2))
    lost=0
    for edge in pairs:
        assert elect(range(k),pairs-{edge}) is None
        lost+=elect(range(k),pairs-{edge},False)!=ref(range(k))
    assert lost==k-1
    print('missing',k,len(pairs),lost)
assert (0,1) in ref((1,3)) and (0,1) not in ref((1,3,2))
print('K pairs receipts wordBits p_floor_1e15')
for k in (2,4,8,16,32,64,128,256,512,1024):
    p=Q(perm(M,k),M**k)
    print(k,comb(k,2),k*(k-1),16*k,int(10**15*p))
    if k==128:assert int(p*10**15)==883288022874261
for b in range(16,33):
    if Q(perm(2**b,128),2**(128*b))>=Q(99,100):
        print('bits99',b)
        break

class Clock(Order):
    def add(self,name,time,*args,**kw):
        if name=='r':time=self.code
        return super().add(name,time,*args,**kw)
def leaf(g,m):
    g.code=band(r+m*step,step/4)
    g.stem(6)
    p,*rr=g.pins[-1]
    for i in rr:
        z=(g.t[i]-r)*2**26
        assert round(Q(z.a,D))==round(Q(z.b,D))==m
    return [g.add('P',g.t[p]+j*dt,g.pins[-1],late=True,bridge=True) for j in range(1,5)]
# Four places with identical times at each subsequent comparison and collection.
def explicit(k):
    g=Clock()
    marks=[(40503*j+23)%M for j in range(k)]
    pairs=list(combinations(range(k),2))
    P=[leaf(g,m) for m in marks]
    chosen=elect(marks,pairs)
    assert chosen==ref(marks)
    def send(name,h,parents,count=4):
        return [g.add(name,side(6)+x+h*dt,parents,late=True,bridge=True) for _ in range(count)]
    W={e:send('W',1,P[e[0]]+P[e[1]]) for e in pairs}
    T=[send('T',2,[u for e in pairs if i in e for u in W[e]]) for i in range(k)]
    for i,j in sorted(chosen):send('O',3,T[i]+T[j],1)
    g.check()
    return g

def sm(m):return 16-1024*(m/L)**2 if isinstance(m,Q) else 16-1024*(m*(1/L))**2
def reduced(k):
    # Column mass for W, T, O. Only the immediate parents contribute.
    d=k-1
    W=A+2*sum((j*dt)**2 for j in range(1,5))
    T=A+4*d*dt**2
    O=A+8*dt**2
    assert 0<min(W,T,O)<=max(W,T,O)<L
    extra=4*comb(k,2)*sm(W)+4*k*sm(T)+d*sm(O)
    out={'W':[-W*20*dt+8*T*dt],'T':[-T*4*d*dt+h*O*dt for h in ([1] if k==2 else [1,2])],'O':[-8*O*dt]}
    return extra,out,[4*d*W*j*dt for j in range(4,0,-1)]
# Enclose the complete alphabet, also allowing independent errors in each r.
class Range(Clock):
    def add(self,name,time,*a,**kw):
        if name=='r':
            self.code=band(r+step*Q(M-1,2),step*Q(2*M-1,4))
        return super().add(name,time,*a,**kw)
g0=Range()
g0.stem(6)
p=g0.pins[0][0]
for j in range(1,5):g0.add('P',g0.t[p]+j*dt,g0.pins[0],late=True,bridge=True)
g0.check()
def bound(k):
    s,out,inc=reduced(k)
    R=g0.R[:-4]+[u+v for u,v in zip(g0.R[-4:],inc)]+[iv(u) for row in out.values() for u in row]
    peak=max(R,key=lambda u:u.mag())
    return peak,g0.S*k+s
for k in (2,3,4,5,8,12,16):
    g=explicit(k)
    s,out,inc=reduced(k)
    assert (bound(k)[1]-g.S).zero()
    assert len(g.t)==107*k+4*comb(k,2)+k-1
    for i,(name,y) in enumerate(zip(g.names,g.R)):
        if name in out:assert any((y-t).zero() for t in out[name])
        else:
            j=i%103
            assert (y-g0.R[j]-(inc[j-99] if j>=99 else 0)).zero()
    print('full',k,len(g.t),(g.peak()[1].mag()+D-1)//D,g.S.a//D,-(-g.S.b//D))
for k in (2,8,16,32,64,128,256,512,1024,2048,4096,8192):
    peak,s=bound(k)
    print('reduced',k,107*k+4*comb(k,2)+k-1,16*k+64*comb(k,2)+8*(k-1),
          (peak.mag()+D-1)//D,'S',s.a//D,-(-s.b//D))
for j in range(4):
    print('base P',j+1,g0.R[-4+j].a//D,-(-g0.R[-4+j].b//D))
# Coarse interval test for P1, with every earlier size checked algebraically in text.
slope=reduced(2)[2][0]
n=2+int((25000-Q(g0.R[-4].a,D))/slope)
print('P1 coarse fail',n,'slope',slope)
assert bound(n)[0].a>25000*D
# Explorativ: transition for the whole alphabet. Linear interpolation for checks on P.
for k in range(n-5,n+1):
    assert k<M
    P=g0.R[-4]+reduced(k)[2][0]
    print('P1',k,P.a//D,-(-P.b//D))
# independent distinct words, deterministic test input, no random sampling
for k in (128,512):
    w=[(40503*j+23)%M for j in range(k)]
    assert elect(w,combinations(range(k),2))==ref(w)
    print('constructed',k,len(ref(w)),16*k*(k-1))
# Integer resources for a realised path
for k in (2,3,16,128,512):
    d=k-1
    W=comb(k,2)
    assert 4*k*4*d==4*W*8
    assert 4*W*8==4*k*4*d
    left=4*sum(4*d-h for h in [1,1]+[2]*(k-2))
    assert left+8*d==16*k*d
    print('flow',k,16*k*d,left,8*d)
# Endpoints cover the remaining roles (affine or monotone bounds).
for k in [2,7311]:
    _,out,inc=reduced(k)
    assert all((a+b).mag()<25000*D for a,b in zip(g0.R[-3:],inc[1:]))
    assert all(abs(u)<25000 for vs in out.values() for u in vs)
assert all(z.mag()<25000*D for z in g0.R[:-4])
assert side(6).inside("4.695647901","4.695647902")
assert v.inside("1.130253581","1.130253582")
assert ell.inside("1.654677938","1.654677939")

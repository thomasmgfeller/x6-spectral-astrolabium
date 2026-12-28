# SPDX-License-Identifier: Apache-2.0
"""N223. Vollständige Spalten am rationalen Gitter und Intervalltest."""
from fractions import Fraction as F
if not __debug__: raise SystemExit("Ohne -O ausführen")
z=F(1062,137)
sigma=z*z/4096
x,t=F(1,64),F(1,4)
D=10**40
limit=4096/z
v,w,u=[F(i,D) for i in (11302535815693234925642953702369783303949,
                        16546779384267402702929821055663844881126,
                        46956479011719660864534192950407365185382)]
def old(a,b):
    def B(i):
        y=F(i,D)
        V=F(73,2)-a*a-b*b-2*(a+b)*x-x*x
        W=F(73,2)+(y-x)**2-9*y*y+8*((a+y-1)**2+(b+y-1)**2)
        return 69-4*(a+b)+x*V-9*y*W
    l,h=D//64,D//4
    assert B(l)>0>B(h)
    while h-l>1:
        j=(l+h)//2
        if B(j)>0:l=j
        else:h=j
    return F(l,D)
rows=('00020','02002','00600','20020','02000')
chains=[(5-i,5-j) for i,row in enumerate(rows) for j,n in enumerate(row) for _ in range(int(n))]
chains.sort(key=lambda ab:ab!=(3,3))
Y={ab:old(*ab) for ab in chains}
y=Y[3,3]
def fmt(a):return '%.8f'%float(a)
def model(tag,extra='',count=0,join=False,wrong=False,end='5.5'):
    past={};age={};M={};L={};R={};geom={};bad=[]
    def put(j,agej,*parents):
        assert j not in past and all(age[p]<agej for p in parents)
        age[j]=F(agej)
        past[j]=set(parents).union(*(past[p] for p in parents))
        coeff={}
        for i in past[j]:
            n=sum(i in past[k] for k in past[j])
            if n<=3:coeff[i]=(1,-9,16,-8)[n]
        geom[j]=1-sum(coeff.values())
        d=sum(c*(age[j]-age[i])**2 for i,c in coeff.items())
        M[j]=F(137,2)+d
        a=F(1,8) if j in range(4) else z*M[j]/4096
        L[j]=1024*(a-F(1,8))**2-a*(19+z*d)/2
        assert min(abs(a),abs(1-a))>F(1,10**10)
        if not 0<a<1:bad.append(j)
        if j not in range(4):
            assert L[j]==16-sigma*M[j]**2/4
            assert 4096*a==531+z*d
        R[j]=0
        for i,c in coeff.items():
            f=c*(age[j]-age[i])*a*z/sigma
            R[i]+=f
            R[j]-=f
    for i,b in enumerate(('-5/4',0,1,2,3)):
        put(i,b,*([i-1] if i else []))
    for a in 'AB':
        for i in range(1,10):put(a+str(i),3+i,4 if i==1 else a+str(i-1))
    for j,(a,b) in enumerate(chains):
        put('e'+str(j),13,'A'+str(10-a),'B'+str(10-b))
        put('f'+str(j),13+x,'e'+str(j))
        put('g'+str(j),13+Y[a,b],'f'+str(j))
    assert len(R)==77
    targets=set(k+str(i) for i in range(6) for k in 'efg')
    fixed={j:R[j] for j in R if j not in targets}
    base=sum(L.values())
    for i in range(3):
        put('h'+str(i),13+t,'g'+str(2*i),'g'+str(2*i+1))
        for j in (2*i,2*i+1):
            put('k'+str(j),13+v,'h'+str(i))
            put('l'+str(j),13+w,'k'+str(0 if j==1 and wrong else j))
        put('q'+str(i),F('14.7'),'l'+str(2*i),'l'+str(2*i+1))
        put('r'+str(i),F('14.8'),'q'+str(i))
    es=['e'+str(j) for j in range(6)]
    put('p',13+u,*es)
    copies=[]
    for i in range(count):
        j='X'+str(i)
        copies.append(j)
        if extra=='p':put(j,13+u,*es)
        if extra=='k0':put(j,13+v,'h0')
        if extra=='q0':put(j,F('14.7'),'l0','l1')
        if extra=='r0':put(j,F('14.8'),'q0')
    ps=['r0','r1','r2','p']+(copies if join else [])
    put('s',13+F(end),*ps)
    if extra=='s':
        for j in copies:put(j,13+F(end),*ps)
    assert len(fixed)==59 and all(R[i]==a for i,a in fixed.items())
    assert sum(R.values())==0 and len(age)==100+count
    assert all(M[j]==M[extra] and geom[j]==geom[extra] for j in copies)
    assert all(abs(a)<F(1,10**28) or abs(a)>F(1,100) for i,a in R.items() if i in targets)
    zeros=sum(abs(R[i])<F(1,10**28) for i in targets)
    assert bad==(['s'] if wrong and end=='5.5' else [])
    if tag=='100':
        print('Bezug 77. S',fmt(base),'S100',fmt(sum(L.values())))
        print('Ort M w L 1-Summe(c) R')
        for j in ['h0','k0','l0','q0','r0','p','s']:
            print(j,fmt(M[j]),fmt(z*M[j]/4096),fmt(L[j]),geom[j],fmt(R[j]))
        assert geom['p']==-5 and geom['k0']==2
        assert L['p']<0 and L['k0']<0 and L['q0']>0
        print('Fall, Orte, Zielnullen, M_s, S-S77, 1. e f g, R_s')
    print(tag,len(R),zeros,fmt(M['s']),fmt(sum(L.values())-base),
          *(fmt(R[i]) for i in ('e0','f0','g0','s')),'verworfen' if bad else 'zulässig')
    return sum(L.values()),M,L,R,zeros

S0,M,L,R,_=model('100')
for j in ('p','k0','q0','r0','s'):
    for n in (1,2,5):
        a,b,c,d,h=model(j+'+'+str(n),j,n)
        assert a==S0+n*L[j] and b['s']==M['s']
        assert h=={'p':12,'k0':12}.get(j,18)
        if j=='p':assert d['s']==R['s']
        if n==1:
            print('ΔR',j,*(i+'='+fmt(d[i]-R.get(i,0)) for i in d if d[i]!=R.get(i,0)))
for n in (1,2,5):
    a,b,c,d,h=model('p→s+'+str(n),'p',n,True)
    gap=F('5.5')-u
    assert b['s']==M['s']+n*gap**2 and h==12
    assert a==S0+n*L['p']-sigma*(2*n*M['s']*gap**2+n*n*gap**4)/4
assert model('beide ℓ an k0',wrong=True)[4]==18
assert model('beide ℓ an k0, s früher',wrong=True,end='5.49')[4]==18

class Box:
    def __init__(self,a,b=None):self.lo,self.hi=F(a),F(a if b is None else b)
    def __add__(a,b):
        b=box(b)
        return Box(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):return Box(-a.hi,-a.lo)
    def __sub__(a,b):return a+(-box(b))
    def __rsub__(a,b):return box(b)+(-a)
    def __mul__(a,b):
        b=box(b)
        p=[i*j for i in (a.lo,a.hi) for j in (b.lo,b.hi)]
        return Box(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(a,b):
        assert b.lo>0
        return a*Box(1/b.hi,1/b.lo)
def box(a):return a if isinstance(a,Box) else Box(a)
def near(a,eps=F(1,10**24)):return Box(a-eps,a+eps)
def sq(a):return a*a
y,v,w,u=map(near,(y,v,w,u))
H=F(137,2)+2*(sq(t-y)-9*sq(t-x)+16*t*t)
K=F(137,2)+sq(v-t)+2*(-9*sq(v-y)+16*sq(v-x)-8*sq(v))
L=F(137,2)+sq(w-v)-9*sq(w-t)+2*(16*sq(w-y)-8*sq(w-x))
P=F(137,2)+6*sq(u)
A,B,C,E=16*(v-x)*K,-8*(w-x)*L,-9*(v-y)*K,16*(w-y)*L
J,N=9*(t-x)*H,-(t-y)*H
det=A*E-B*C
alpha=(J*E-B*N)/det
beta=(A*N-J*C)/det
gamma=(8*v*K*alpha-16*t*H)/(u*P)
for key,reg in [('det',det),('alpha',alpha),('beta',beta),('gamma',gamma)]:
    print(key,fmt(reg.lo),fmt(reg.hi))
assert F(-192,1000)<gamma.lo<gamma.hi<F(-190,1000)
a,b,d=F('1.7'),F('1.8'),F('5.5')
S=F(137,2)+sq(d-u)+3*((d-b)**2-9*(d-a)**2+32*sq(d-w)-16*sq(d-v))
assert S.lo<=M['s']<=S.hi
for n in (471,472):
    val=S+n*sq(d-u)
    assert (n==471 and val.hi<limit) or (n==472 and val.lo>limit)
    print('Zusatz p vor s',n,'M_s',fmt(val.lo),fmt(val.hi))
print('PASS N223')

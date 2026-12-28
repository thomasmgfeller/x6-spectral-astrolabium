# SPDX-License-Identifier: Apache-2.0
"""N212–215. Alle Reaktionen in Differenzeinheiten der Vorserie."""
from fractions import Fraction as Q
from itertools import combinations
if not __debug__: raise SystemExit('Ohne Optimierung ausführen.')
x,t,c=Q(1,64),Q(1,4),Q(137,2)
def equations(y,v,w,q,u):
    V=c-50-12*x-x*x
    W=c-32+(y-x)**2-9*y*y+16*(2+y)**2
    H=c+2*((t-y)**2-9*(t-x)**2+16*t*t)
    K=c+(v-t)**2+2*(-9*(v-y)**2+16*(v-x)**2-8*v*v)
    L=c+(w-v)**2-9*(w-t)**2+2*(16*(w-y)**2-8*(w-x)**2)
    M=c+3*((q-w)**2-9*(q-v)**2+16*(q-t)**2-16*(q-y)**2)
    return (45+x*V-9*y*W,
        V*(6+x)+W*(y-x)-9*(t-x)*H+16*(v-x)*K-8*(w-x)*L,
        -W*(32-x+8*y)+(t-y)*H-9*(v-y)*K+16*(w-y)*L-8*(q-y)*M,
        M-1,16*t*H-8*v*K+u*(c+6*u*u))

def certify():
    a=list(map(Q,('0.04855757580528035160566838538883929771655',
                  '2.39977545814409618692040062559125122709619',
                  '2.54056146077735263658669039415608125537996',
                  '3.06483443785582964524940773320572886237184',
                  '4.68542136374784232227804628375040396474059')))
    f=equations(*a)
    assert max(map(abs,f))<Q(1,10**33)
    J=[]
    for j in range(5):
        vals=[equations(*(z+d*(i==j) for i,z in enumerate(a))) for d in (-2,-1,1,2)]
        J.append([(p-8*r+8*s-b)/12 for p,r,s,b in zip(*vals)])
    aug=[list(col)+[Q(j==k) for k in range(5)] for j,col in enumerate(zip(*J))]
    for j in range(5):
        b=aug[j]=[u/aug[j][j] for u in aug[j]]
        for i,row in enumerate(aug):
            if i!=j: aug[i]=[v-row[j]*u for u,v in zip(b,row)]
    assert max(sum(map(abs,row[5:])) for row in aug)<1
    print('Zentrum',*(format(float(z),'.13f') for z in a))
    print('Inversennorm < 1, Residuum < 1e-33, Radius 1e-24')
    return a

y,v,w,q,u=certify()
D=10**41
def unit(a):
    assert (a*D)%1==0
    return int(a*D)
def old(a,b):
    U=Q(69,2)-2*(a+b)
    V=Q(73,2)-a*a-b*b-2*(a+b)*x-x*x
    def poly(i):
        z=Q(i,D)
        W=Q(73,2)+(z-x)**2-9*z*z+8*((a+z-1)**2+(b+z-1)**2)
        return 2*U+x*V-9*z*W
    i,j=unit(x),unit(t)
    assert poly(i)>0>poly(j)
    while j-i>1:
        m=(i+j)//2
        if poly(m)>0:i=m
        else:j=m
    return Q(i,D)

def base():
    keys=[]
    def put(k,z,*ps):
        keys.append((k,z,ps))
    put('0',Q(-5,4))
    for j in range(1,5):put(str(j),j-1,str(j-1))
    for h in 'AB':
        for j in range(1,10):put(h+str(j),j+3,'4' if j==1 else h+str(j-1))
    rows=('00020','02002','00600','20020','02000')
    chains=[(a,b) for a,row in enumerate(rows,5) for b,n in enumerate(row,5) for _ in range(int(n))]
    chains.sort(key=lambda ab:ab!=(7,7))
    for i,(a,b) in enumerate(chains):
        z=old(10-a,10-b)
        if i<6: assert z==y
        put('e'+str(i),13,'A'+str(a),'B'+str(b))
        put('f'+str(i),13+x,'e'+str(i))
        put('g'+str(i),13+z,'f'+str(i))
    return keys
start=base()
targets={a+str(i) for a in 'efg' for i in range(6)}
unchanged=set(k for k,_,_ in start)-targets
assert len(unchanged)==59
def order(data):
    T={};P={};R={};M={};supp={}
    for j,z,pars in data:
        assert j not in P and all(T[i]<unit(z) for i in pars)
        T[j]=unit(z)
        P[j]=set(pars).union(*(P[i] for i in pars))
        R[j]=0
        if len(T)<=4:continue
        cnt={i:0 for i in P[j]}
        for k in P[j]:
            for i in P[k]:cnt[i]+=1
        weights={i:(1,-9,16,-8)[n] for i,n in cnt.items() if n<4}
        supp[j]=set(weights)
        M[j]=unit(c)*D+sum(a*(T[j]-T[i])**2 for i,a in weights.items())
        for i,a in weights.items():
            h=a*(T[j]-T[i])*M[j]
            R[i]+=h
            R[j]-=h
    assert sum(R.values())==0
    return M,R,supp,P
m0,r0,_,_=order(start)
def form(n,den): return '%.8f'%(n/den)
def lines(keys,M,R):
    out={}
    for k in keys:
        p=(M.get(k),R[k])
        out.setdefault(p,[]).append(k)
    for (m,r),names in out.items():
        print(','.join(names),'-' if m is None else form(m,D**2),form(r,D**3))
print('Ab 77 unberührt. Ort M R')
lines(sorted(unchanged),m0,r0)
oldtime=tuple(map(Q,['2.37966544514616503087228240359023041218047',
          '2.53053996185858416173439005621643500763883',
          '4.66711585100034623110390583160917889935312']))
def attempt(name,stages='333',mode='joint',delay=0,late=0,oldp=False):
    # Stufen je Gruppe 0,1,2,3. Die vierte Gruppe verdoppelt die erste.
    a,b,d=oldtime if oldp else (v,w,u)
    data=start.copy()
    def add(tag,z,*pars): data.append((tag,13+z,pars))
    for i,level in enumerate(stages):
        j=i%3
        for z,tag,ts,ps in [(1,'h',t,('g'+str(2*j),'g'+str(2*j+1))),
                           (2,'k',a,('h'+str(i),)),(3,'l',b+(delay if i==2 else 0),('k'+str(i),))]:
            if z<=int(level): add(tag+str(i),ts,*ps)
    add('p',d,*sorted(k for k in targets if k.startswith('e')))
    ends=['l'+str(i) for i in range(3)]
    if mode=='chain':
        for i,h in enumerate(ends):
            add('q'+str(i),Q(26,10),h)
            add('r'+str(i),Q(27,10),'q'+str(i))
        add('s',Q(28,10),'r0','r1','r2')
    # Lokale Prüfung vorgelegter Angebote. Die Namen tragen nur die Rollen.
    P=order(data)[3]
    def accept(parents):
        views=[{j for j in P[i] if j.startswith('g')} for i in parents]
        return all(len(a)==2 for a in views) and len(set.union(*views))==6
    offers=[g for g in combinations((k for k in P if k.startswith('l')),3) if accept(g)]
    assert len(offers)==(2 if len(stages)==4 else int(stages=='333'))
    if mode in ('joint','twice','failed','all') and offers:
        add('q',q+late if not oldp else Q(26,10),*ends)
        if mode=='all':add('q2',q,*offers[1])
        if mode=='twice':add('q2',q,*ends)
        if mode=='failed':add('r',Q(27,10),'q')
    M,R,S,P=order(data)
    assert P['p']==set('01234')|{a+str(i) for a in 'AB' for i in range(1,8)}|{f'e{i}' for i in range(6)}
    if "q" in P:
        assert len(P["q"])==46 and "p" not in P["q"] and "q" not in P["p"]
    for j in m0:assert M[j]==m0[j]
    for j in unchanged:assert R[j]==r0[j]
    for j in list(R)[77:]:assert not S[j]&unchanged
    assert sum(R[k]-r0.get(k,0) for k in R)==0
    good={i for i,m in M.items() if not Q(1,10**7)<Q(m,D**2)<Q(4096*137,1062)-Q(1,10**7)}
    assert good==({'r'} if mode=='failed' else set())
    if good: assert M['r']<-D**2
    zeros=set()
    for i in targets:
        if abs(R[i])*10**20<D**3: zeros.add(i)
        else:assert abs(R[i])*10**6>D**3
    print(name,len(data),'unzulässig' if good else 'zulässig',len(zeros),'Zielnullen am Zentrum, Ort M R')
    lines(sorted(targets)+list(R)[77:],M,R)
    return zeros,M,R

assert attempt('Referenz',mode='none',oldp=True)[0]==targets
attempt('Späte Folge',mode='failed',oldp=True)
z0,m,r=attempt('Einzelmeldungen',mode='chain',oldp=True)
assert z0=={i for i in targets if i[0]!='g'}
assert attempt('Neu')[0]==targets
attempt('Gruppe fehlt','330')
attempt('Nur h','331')
attempt('Nur h und k','332')
attempt('Doppelte Gruppe','3333')
attempt('Doppelte Gruppe mit zwei Angeboten','3333',mode='all')
attempt('Verspätetes Ende',delay=Q(1,100))
attempt('Verspätete Meldung',late=Q(1,100))
attempt('Meldung fehlt',mode='none')
attempt('Doppelte Meldung',mode='twice')
print('PASS N212–215')

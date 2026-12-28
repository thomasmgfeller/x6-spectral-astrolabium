# SPDX-License-Identifier: Apache-2.0
"""N218. Matrixquadrat der strikten Ordnung und imaginäre Schritte."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")
D=10**40
def grid(x):
    t=F(x)*D
    assert t.denominator==1
    return t.numerator

def fmt(a):
    return '%.8f' % (a/D**3)

def mfmt(a):
    return '%.8f' % (a/D**2)

# Zentren aus dem Zertifikat N208, auf dem Gitter gekürzt.
v=grid("2.3796654451461650308722824035902304121804")
w=grid("2.5305399618585841617343900562164350076388")
u=grid("4.6671158510003462311039058316091788993531")
t={}
pa={}
def put(j,time,*parents):
    assert j not in pa and all(x in pa for x in parents)
    pa[j]=parents
    t[j]=time

def layer(n):
    return (1,-9,16,-8)[n] if n<4 else 0

def closure():
    # Warshall. R[i] ist Zeile i der strikten Erreichbarkeitsmatrix.
    R={i:{j for j in pa if i in pa[j]} for i in pa}
    for k in pa:
        for i in pa:
            if k in R[i]:
                R[i].update(R[k])
    L={}
    for j in pa:
        assert j not in R[j]
        if j in range(4):
            continue
        L[j]={}
        for i in pa:
            if j in R[i]:
                n=sum(j in R[k] for k in R[i])
                if layer(n):
                    L[j][i]=layer(n)
    return R,L

def mass(j):
    return 137*D**2//2+sum(c*(t[j]-t[i])**2 for i,c in L[j].items())

def valid(M):
    assert abs(M)>10**65 and abs(4096*137*D**2-1062*M)>1062*10**65
    return 0 < 1062*M < 4096*137*D**2

def derivative(i,terms):
    # Auswertung von -M²/4 bei imaginärer Verschiebung eines Ortes.
    def im(b):
        a=0
        for j in terms:
            if i!=j and i not in L[j]:
                continue
            X=137*D**2//2
            Y=0
            for k,c in L[j].items():
                x=t[j]-t[k]
                y=b*((j==i)-(k==i))
                X+=c*(x*x-y*y)
                Y+=c*2*x*y
            a-=2*X*Y
        return a
    val,rem=divmod(8*im(D)-im(2*D),24*D)
    assert not rem
    return val

for i,x0 in enumerate(('-5/4',0,1,2,3)):
    put(i,grid(x0),*([i-1] if i else []))
for a in 'AB':
    for b in range(4,13):
        put(a+str(b),grid(b),4 if b==4 else a+str(b-1))

# Index nach den absoluten Zeiten der direkten Eltern.
for i,(a,b) in enumerate([(10,10)]*6+[(8,11),(9,9),(9,12),(11,8),(11,11),(12,9)]*2):
    put('e'+str(i),13*D,'A'+str(a),'B'+str(b))
    put('f'+str(i),grid('833/64'),'e'+str(i))
    put('g'+str(i),13*D,'f'+str(i))
R,L=closure()
assert len(pa)==77
old=set(pa)
for i in range(18):
    e,g='e'+str(i),'g'+str(i)
    lo,hi=grid('833/64'),grid('53/4')
    def test(a):
        t[g]=a
        return derivative(e,L)
    assert test(lo)>0>test(hi)
    while hi-lo>1:
        mid=(lo+hi)//2
        if test(mid)>0:
            lo=mid
        else:
            hi=mid
    assert test(lo)>0>=test(hi)
    t[g]=lo

def names(tag):
    return [tag+str(i) for i in range(6 if tag in 'efg' else 3)]

for i in range(3):
    put('h'+str(i),grid('53/4'),*names('g')[2*i:2*i+2])
    put('k'+str(i),13*D+v,'h'+str(i))
    put('l'+str(i),13*D+w,'k'+str(i))
R,L=closure()
assert len(pa)==86
# Enumeriere die Ideale durch Filtern aller Teilmengen eines Paars.
def choices(i):
    block={tag+str(b) for b in (2*i,2*i+1) for tag in 'efg'}|{tag+str(i) for tag in 'hkl'}
    B=sorted(block)
    ideals=[]
    for mask in range(512):
        S={b for j,b in enumerate(B) if mask>>j&1}
        if not any(R[a]&S for a in block-S):
            ideals.append(S)
    return ideals

E=set(names('e'))
targets=E|set(names('f')+names('g'))
arms={j for j in old if E<=R[j]}
assert len(arms)==19
counts=Counter()
for A,B,C in product(*(choices(i) for i in range(3))):
    past=A|B|C
    if not past:
        continue
    past|=arms
    L['p']={a:layer(sum(1 for b in R[a] if b in past)) for a in past}
    t['p']=16*D
    counts['total']+=1
    M=mass('p')
    if all(L['p'].get(e,0)>0 for e in E):
        counts['six']+=1
    if valid(M):
        counts['positive']+=1
        if not any(L['p'][a] for a in arms):
            counts['protected']+=1
    else:
        assert M<0
print('Ideale',dict(counts))
assert counts==dict(total=6858,six=64,positive=5255,protected=5234)
del L['p'],t['p']

def save():
    return t.copy(),pa.copy()
def restore(state):
    global t,pa
    t,pa=(a.copy() for a in state)
base=save()
def loads(title,check=True):
    global R,L
    R,L=closure()
    assert all(0<t[j]-t[i]<21*D for i in R for j in R[i])
    ok=all(valid(mass(j)) for j in L)
    if check:
        assert ok
    res={i:derivative(i,L) for i in pa}
    assert sum(res.values())==0
    print(title,len(pa),'zulässig',ok)
    for j in ['e0','f0','g0','h0','k0','l0','p','q','q0','r0','s']:
        if j in L:
            print(' ',j,mfmt(mass(j)),fmt(res[j]))
    return res

for tag in 'efghkl':
    restore(base)
    put('p',grid('27/2') if tag in 'efgh' else 16*D,*names(tag))
    R,L=closure()
    c=L['p'].get('e0',0)
    assert c==layer('efghkl'.index(tag))
    print('Stufe',tag,'c',c,'M',mfmt(mass('p')),'R+',fmt(derivative('e0',['p'])))

restore(base)
put('p',13*D+u,*names('e'))
ref=loads('N208')
assert all(abs(ref[i])<D**3//10**30 for i in targets)
refstate=save()
put('q',grid('15.6'),*names('l'))
late=loads('Sammelmeldung')
assert all(late[j]==ref[j] for j in old-set(names('g')))
assert all(late[j]<0 for j in names('g'))
put('r',grid('15.7'),'q')
R,L=closure()
print('Fortsetzung M_r',mfmt(mass('r')))
assert mass('r')<0

restore(refstate)
for i in range(3):
    put('q'+str(i),grid('15.6'),'l'+str(i))
    put('r'+str(i),grid('15.7'),'q'+str(i))
put('s',grid('15.8'),*names('r'))
split=loads('Einzelmeldungen')
assert all(split[j]==ref[j] for j in old-set(names('g')))
assert all(split[j]<0 for j in names('g'))

def reconstruct(double):
    global R,L
    restore(refstate)
    if double:
        for i in range(3):
            z=str(i)
            put('K'+z,grid('14.13'),'h'+z)
            put('L'+z,grid('14.65'),'K'+z)
            put('q'+z,grid('14.7'),'l'+z,'L'+z)
            put('r'+z,grid('14.8'),'q'+z)
        put('s',grid('18.5'),'p',*names('r'))
        seed=['1.13','1.65']
    else:
        put('q',grid('16.06'),*names('l'))
        seed=['2.4','2.54','3.06']
    R,L=closure()
    def eq(x):
        if len(x)>len(seed):
            t['p']=13*D+x[-1]
        for j in t:
            if str(j)[0] in 'kK':
                t[j]=13*D+x[0]
            if str(j)[0] in 'lL':
                t[j]=13*D+x[1]
        if not double:
            t['q']=13*D+x[2]
        y=[derivative(i,L) for i in ('f0','g0')]
        if not double:
            y.append((mass('q')-D**2)*D)
        if len(x)>len(seed):
            y.append(derivative('e0',L))
        return y
    x=list(map(grid,seed))
    n=len(x)
    for it in range(6):
        y=eq(x)
        mat=[]
        for j in range(n):
            vals=[eq([a+b*D*(j==i) for i,a in enumerate(x)]) for b in (-2,-1,1,2)]
            mat.append([F(a-8*b+8*c-d,12*D) for a,b,c,d in zip(*vals)])
        aug=[list(row) for row in zip(*mat,y)]
        for j in range(n):
            aug[j]=[a/aug[j][j] for a in aug[j]]
            for k in range(n):
                if k!=j:
                    aug[k]=[a-b*aug[k][j] for a,b in zip(aug[k],aug[j])]
        x=[a-round(row[-1]) for a,row in zip(x,aug)]
    assert max(map(abs,eq(x)))<D**3//10**30
    a,b=17*D,18*D
    while b-a>1:
        t['p']=(a+b)//2
        if derivative('e0',L)<0:
            a=t['p']
        else:
            b=t['p']
    print('Gitter 10^-40',*x,t['p']-13*D)
    res=loads('Doppelweg' if double else 'M_q=1')
    assert all(abs(res[i])<D**3//10**30 for i in targets)
    assert all(res[i]==ref[i] for i in old-targets)
    assert not any(k in old-targets for j in set(pa)-old for k in L[j])
    assert all(abs(res[i])>D**3//1000 for i in set(pa)-old)
    if double:
        assert len(R['g0']-{'s','q0','r0'})==5
        assert all(c not in targets for j in names('q')+names('r')+['s'] for c in L[j])
        assert 's' in R['p']
    center=x+[t['p']-13*D]
    y=eq(center)
    n=len(y)
    cols=[]
    for j in range(n):
        vals=[eq([a+b*D*(j==i) for i,a in enumerate(center)]) for b in (-2,-1,1,2)]
        cols.append([F(a-8*b+8*c-d,12*D**3) for a,b,c,d in zip(*vals)])
    J=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(zip(*cols))]
    for j in range(n):
        J[j]=[a/J[j][j] for a in J[j]]
        for k in range(n):
            if k!=j:
                J[k]=[a-b*J[k][j] for a,b in zip(J[k],J[j])]
    norm=max(sum(map(abs,row[n:])) for row in J)
    radius=F(1,10**24)
    assert norm<1
    assert norm*(F(max(map(abs,y)),D**3)+F(10**14,D))<radius/10
    assert norm*10**15*radius<F(1,10)
    eq(center)
    assert all(2*radius<F(t[j]-t[i],D)<21-2*radius for i in R for j in R[i])
    print('Kontraktion, inverse Zeilennorm < 1, Radius 10^-24')
    print('Maximaler Betrag an 18 Zielen unter 10^-30. 59 gleich.')

reconstruct(False)
reconstruct(True)
print('PASS N218')

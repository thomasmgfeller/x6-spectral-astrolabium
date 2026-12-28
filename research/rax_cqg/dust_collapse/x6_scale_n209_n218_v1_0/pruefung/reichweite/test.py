# SPDX-License-Identifier: Apache-2.0
"""N209–211. Vollständiges Grundgerüst, ganzzahlige Intervallmitten."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
if not __debug__:
    raise SystemExit("Ohne -O ausführen")
D=10**20
def grid(q):
    z=Q(q)*D
    assert z.denominator==1
    return z.numerator

def yroot(a,b):
    x=Q(1,64)
    def B(y):
        V=Q(73,2)-a*a-b*b-2*(a+b)*x-x*x
        W=Q(73,2)+(y-x)**2-9*y*y+8*((a+y-1)**2+(b+y-1)**2)
        return 69-4*(a+b)+x*V-9*y*W
    lo,hi=grid(x),D//4
    while hi-lo>1:
        m=(lo+hi)//2
        if B(Q(m,D))>0:lo=m
        else:hi=m
    assert B(Q(lo,D))>0>=B(Q(hi,D))
    return lo

# Alle Zeiten als Abstand zu 13 auf einem gemeinsamen Gitter.
past={}
time={}
def put(key,t,*parents):
    past[key]=set(parents).union(*(past[i] for i in parents))
    time[key]=t
    return key

last=()
for i,t in enumerate(("-5/4",0,1,2,3)):
    last=(put(i,grid(t)-13*D,*last),)
for tag in 'AB':
    parent=4
    for i in range(1,10):
        parent=put(tag+str(i),(i-10)*D,parent)

chains=sorted([(a,b) for a,line in enumerate(("00020","02002","00600","20020","02000"),5)
               for b,n in enumerate(line,5) for _ in range(int(n))],key=lambda ab:ab!=(7,7))
assert len(chains)==18 and chains[:6]==[(7,7)]*6
for j,(a,b) in enumerate(chains):
    put(('e',j),0,'A'+str(a),'B'+str(b))
    put(('f',j),D//64,('e',j))
    put(('g',j),yroot(10-a,10-b),('f',j))
assert len(past)==77
target={(tag,j) for tag in 'efg' for j in range(6)}
keep=set(past)-target
for j in range(3):
    put(('h',j),D//4,('g',2*j),('g',2*j+1))
    put(('k',j),grid('2.37966544514616503087'),('h',j))
    put(('l',j),grid('2.53053996185858416173'),('k',j))
assert len(past)==86 and len(keep)==59
future={i:{j for j in past if i in past[j]} for i in past}
C=(1,-9,16,-8)
def layer(I):
    return {i:len(future[i]&I) for i in I}

def term(t,n):
    dif={i:(t-time[i]) for i in n}
    assert all(10**4<d<21*D-10**4 for d in dif.values())
    a={i:C[m]*dif[i] for i,m in n.items() if m<4}
    M=137*D**2//2+sum(a[i]*dif[i] for i in a)
    return M,{i:b*M for i,b in a.items()}

def admissible(M):
    assert abs(M)>10**28 and abs(1062*M-4096*137*D**2)>1062*10**28
    return 0<1062*M<4096*137*D**2

R=dict.fromkeys(past,0)
for j in list(past)[4:]:
    M,q=term(time[j],layer(past[j]))
    assert admissible(M)
    for i,v in q.items():
        R[i]+=v
        R[j]-=v
assert sum(R.values())==0
T=-R['e',0]
assert 929*D**3<T<930*D**3
for i in range(6):
    assert R['e',i]==-T
    assert max(abs(R[tag,i]) for tag in 'fg')<10**45
print("N209 86 Orte, Rest vor p je e mal 10^9 abgerundet",-T//10**51)
def symmetric(tag):
    return set().union(*[past[key]|{key} for key in past if isinstance(key,tuple)
                         and key[0]==tag and key[1]<6])

for tag in 'efghkl':
    n=layer(symmetric(tag))
    assert n['e',0]=='efghkl'.index(tag)
    for u in ([D//2,3*D] if tag in 'efgh' else [3*D]):
        M,q=term(u,n)
        ok=admissible(M)
        print("N210",tag,"u",Q(u,D),"M mal 10^6 abgerundet",M//10**34,
              "zulässig",int(ok),"Delta e f g p mal 10^6" if ok else "-",
              *([q.get((x,0),0)//10**54 for x in 'efg']+[-sum(q.values())//10**54] if ok else []))

# Gegenprobe. Ein Abschluss kann einer anderen Kette bekannt werden.
mixed=layer(past['l',0]|{('l',0),('e',2)})
M,q=term(3*D,mixed)
assert admissible(M) and ('e',0) not in q and ('e',1) not in q
assert q['e',2]==3*D*M and not keep.intersection(q)
print("N210 fremder Abschluss bei u=3, M und Delta e2 mal 10^6",
      M//10**34,q['e',2]//10**54)

def ideals(j):
    def prefix(i,r):
        return {(tag,i) for tag in 'efg'[:r]}
    for a,b in product(range(4),repeat=2):
        yield prefix(2*j,a)|prefix(2*j+1,b)
    for tag in 'hkl':
        yield (past[tag,j]-past['e',0])|{(tag,j)}
core=past['e',0]
assert len(core)==19
counts=Counter()
ct=Counter()
unique=set()
for triples in product(*(ideals(j) for j in range(3))):
    I=core.union(*triples)
    if I==core:continue
    assert all(past[i]<=I for i in I)
    n=layer(I)
    unique.add(frozenset(I))
    counts['alle']+=1
    if all(n.get(('e',i)) in (0,2) for i in range(6)):
        counts['Vorzeichen']+=1
        if all(n.get(('e',i))==0 for i in range(6)):
            counts['nur e']+=1
            assert I==symmetric('e')
    M,q=term(3*D,n)
    if not admissible(M):
        counts['M negativ' if M<0 else 'M zu gross']+=1
        continue
    counts['zulässig']+=1
    if not keep.intersection(q):
        counts['davon 59 erhalten']+=1
    new={i:R[i]+q.get(i,0) for i in past}
    new['p']=-sum(q.values())
    assert sum(new.values())==0
    assert all(abs(new['e',i])>10**53 for i in range(6))
    ct[tuple(sorted(n.get(('e',i),-1) for i in range(6)))]+=1
assert counts['zulässig']==5255 and counts['M negativ']==1603
assert counts['davon 59 erhalten']==5234 and len(ct)==191
assert len(unique)==counts['alle']==19**3-1
assert counts['Vorzeichen']==64 and counts['nur e']==1
print("N211",sorted(counts.items()),"Schichtprofile bei u=3",len(ct))
for tag,lo,hi in [('e','4.667115850','4.667115852'),('g','0.6','0.8')]:
    n=layer(symmetric(tag))
    for a,sign in [(lo,-1),(hi,1)]:
        M,q=term(grid(a),n)
        assert admissible(M) and sign*(q['e',0]-T)>10**53
    print("N211",tag,"Klammer für e-Ausgleich",lo,hi)
print("PASS N209–211")

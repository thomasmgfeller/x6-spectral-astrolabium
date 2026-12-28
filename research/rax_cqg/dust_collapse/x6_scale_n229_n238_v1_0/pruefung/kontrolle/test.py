# SPDX-License-Identifier: Apache-2.0
"""N238. Schichten, reelles Vierpunktverfahren, Paarungen und Markov-Rekursion."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import prod

if not __debug__:
    raise SystemExit('Ohne -O starten')
# Alle Zeiten in Einheiten 1/E. Zentren des N218-Würfels.
E=2*10**40
x,t=E//64,E//4
v,w,u=[2*i for i in (11302535815693234925642953702369783303949,
                      16546779384267402702929821055663844881126,
                      46956479011719660864534192950407365185382)]

assert 942*E**3<u*(137*E**2//2+6*u*u)<943*E**3
assert 137*E**2//2+18*u*u<470*E**2

def root(f,lo,hi):
    assert f(lo)<0<f(hi)
    while hi-lo>1:
        k=(lo+hi)//2
        if f(k)<0:lo=k
        else:hi=k
    assert f(lo)<0<=f(hi)
    return lo

@lru_cache(None)
def gap(i,j):
    a,b=(10-i)*E,(10-j)*E
    U=69*E*E//2-2*E*(a+b)
    V=73*E*E//2-a*a-b*b-2*x*(a+b)-x*x
    def poly(y):
        W=73*E*E//2+(y-x)**2-9*y*y+8*((a+y-E)**2+(b+y-E)**2)
        return 9*y*W-2*E*U-x*V
    return root(poly,x,t)

@lru_cache(None)
def side(d):
    return u if d==6 else root(lambda k:k*(137*E*E+2*d*k*k)-u*(137*E*E+12*u*u),3*E,11*E//2)

def matrix(m,blocks,groups,extra=''):
    names=[]; times=[]; links=[]
    def new(label,time,*parents):
        assert label not in names
        names.append(label); times.append(time)
        links.append([names.index(p) for p in parents])
    for i,k in enumerate((-57*E//4,-13*E,-12*E,-11*E,-10*E)):
        new('c'+str(i),k,*(['c'+str(i-1)] if i else []))
    for i in range(1,10):
        for arm in 'AB':new(arm+str(i),(i-10)*E,arm+str(i-1) if i>1 else 'c4')
    for i,(a,b) in enumerate([(7,7)]*m+[(5,8),(6,6),(6,9),(8,5),(8,8),(9,6)]*2):
        new('e'+str(i),0,'A'+str(a),'B'+str(b))
        new('f'+str(i),x,'e'+str(i))
        new('g'+str(i),gap(a,b),'f'+str(i))
    old=len(names)
    assert old==59+3*m
    for j in range(m//2):
        parents=['g'+str(2*j+i) for i in range(2)]
        if j==0 and extra=='a':
            new('a',(gap(7,7)+t)//2,*parents)
            parents=['a']
        new('h'+str(j),t,*parents)
        for i in range(2*j,2*j+2):
            new('k'+str(i),v,'h'+str(j))
            new('l'+str(i),w,'k'+str(i))
        new('q'+str(j),17*E//10,'l'+str(2*j),'l'+str(2*j+1))
        new('r'+str(j),18*E//10,'q'+str(j))
    assert sorted(i for block in blocks for i in block)==list(range(m))
    for i,block in enumerate(blocks):
        new('p'+str(i),side(len(block)),*('e'+str(j) for j in block))
    assert sorted(i for group in groups for i in group)==list(range(len(blocks)))
    for k,group in enumerate(groups):
        arms=sorted(j for i in group for j in blocks[i])
        assert all((a^1) in arms for a in arms)
        new('s'+str(k),11*E//2,*['r'+str(i//2) for i in arms[::2]],*['p'+str(i) for i in group])
    if extra in ('p','s'):
        i=names.index(extra+'0')
        new(extra+'X',times[i],*(names[j] for j in links[i]))
    # Rückwärtiger Breitensuchlauf nach jedem Ort, freie Beschriftung.
    closure=[]; cols=[]
    for j,parents in enumerate(links):
        path=set(); todo=list(parents)
        while todo:
            i=todo.pop()
            if i in path:continue
            path.add(i)
            assert 0<times[j]-times[i]<21*E
            todo.extend(links[i])
        closure.append(path)
        sub={i:0 for i in path}
        for k in path:
            for i in closure[k]:sub[i]+=1
        cols.append({i:(1,-9,16,-8)[n] for i,n in sub.items() if n<4})
    return names,times,cols,old

# Freie Spalten nach Gewichtsminimierung. Vier feste Spalten direkt.
F=4096*137*E**2
def calc(stamp,m,blocks,groups,extra='',full=False):
    names,age,cols,old=matrix(m,blocks,groups,extra)
    n=len(names)
    def column(j):
        D=sum(c*(age[j]-age[i])**2 for i,c in cols[j].items())
        M=137*E**2//2+D
        W=1062*M if j>=4 else F//8
        L=(W-F//8)**2-2*W*(19*137*E**2+1062*D)
        if j>=4:assert L==(F//8)**2-W*W
        return M,W,L
    data=list(map(column,range(n)))
    assert all(abs(M)<600*E**2 for M,W,L in data[4:])
    bad=[names[j] for j,(_,W,_) in enumerate(data) if not 0<W<F]
    assert all(min(abs(W),abs(F-W))*10**12>F for _,W,_ in data)
    def grad(i,stop):
        active=[j for j in range(stop) if i==j or i in cols[j]]
        def value(step):
            age[i]+=step*E
            z=sum(column(j)[2] for j in active)
            age[i]-=step*E
            return z
        return Q(value(-2)-8*value(-1)+8*value(1)-value(2),48*1062**2*E**4)
    orig=[grad(i,old) for i in range(old)]
    R=[grad(i,n) for i in range(n)]
    assert sum(R)==sum(orig)==0
    held=list(range(23))+list(range(23+3*m,old))
    assert len(held)==59 and all(orig[j]==R[j] for j in held)
    targets=range(23,23+3*m)
    small=Q(1,10**28)
    assert all(abs(R[i])<small or abs(R[i])>Q(1,1000) for i in targets)
    count=sum(abs(R[i])<small for i in targets)
    assert count==3*m-(6 if extra in ('p','a') else 0)
    if extra=='a':
        assert all(R[i]>800 for i in (23,26))
        assert cols[names.index('a')][23]==16 and cols[names.index('h0')][23]==-8
        assert all(23 not in cols[j] for j in range(old,n) if names[j] not in ('a','h0','p0'))
    assert bad==(['s0'] if stamp=='18-verbunden' else [])
    def values(j):
        M,W,L=data[j]
        return Q(M,E**2),Q(W,F),Q(1024*L,F**2),R[j]
    def dec(*q):return ' '.join('%.8f'%a for a in q)
    S=sum(values(j)[2] for j in range(n))
    print(stamp,'N',n,'S',dec(S),'Ziele',count,'unverändert 59','verworfen '+str(bad) if bad else 'zulässig')
    print('Ort M Gewicht Einzelwirkung R')
    for j in range(n):
        if full or j>=old or j in targets and abs(R[j])>small:print(names[j],dec(*values(j)))
    return S,{key:values(i) for i,key in enumerate(names)}

base,row=calc('Basis',6,[range(6)],[[0]],full=True)
for role in 'ps':
    s,new=calc('Kopie-'+role,6,[range(6)],[[0]],role)
    assert s-base==row[role+'0'][2]
    assert new['s0']==row['s0']
s,new=calc('Abstimmung',6,[range(6)],[[0]],'a')
print('Abstimmung ΔS %.8f'%(s-base))
s8,_=calc('8-gemeinsam',8,[range(8)],[[0]])
blocks=[range(4),range(4,8)]
s44,_=calc('8-geteilt',8,blocks,[[0,1]])
s4,_=calc('8-lokal',8,blocks,[[0],[1]])
print('8-lokal ΔS gegen 8-gemeinsam, 8-geteilt %.8f %.8f'%(s4-s8,s4-s44))
blocks=[range(6*i,6*i+6) for i in range(3)]
_,rec=calc('18-lokal',18,blocks,[[0],[1],[2]])
assert all(rec['s'+str(i)]==row['s0'] for i in range(3))
cross=[list(L) for L in blocks]
cross[0][0],cross[1][0]=cross[1][0],cross[0][0]
calc('18-zwei',18,cross,[[0,1],[2]])
cross[1][2],cross[2][0]=cross[2][0],cross[1][2]
calc('18-verbunden',18,cross,[[0,1,2]])

# Zweiter Weg zu den Rundengesetzen im Hilfsmodell U.
@lru_cache(None)
def round_law(edges):
    degree={i:sum(i in e for e in edges) for a in edges for i in a}
    # Für eine verlangte Teilmenge wechselseitiger Wahlen gilt ein Produkt.
    p={frozenset():Q(1)}
    for edge in edges:
        i,j=edge
        for pairs,mass in list(p.items()):
            if not any(i in e or j in e for e in pairs):
                p[pairs|{edge}]=mass/(degree[i]*degree[j])
    # Inversion der Teilmengensummen liefert exakte Wahrscheinlichkeiten.
    for edge in edges:
        for pairs in p:
            if edge in pairs:p[pairs-{edge}]-=p[pairs]
    assert sum(p.values())==1 and min(p.values())>=0
    return p

@lru_cache(None)
def absorption(edges):
    if not edges:return Q(0),Q(0)
    success=mean=Q(0)
    laws=round_law(edges)
    for pairs,prob in laws.items():
        if not pairs or not prob:continue
        used={i for e in pairs for i in e}
        left={i for e in edges for i in e}-used
        next_edges=tuple(e for e in edges if set(e)<=left)
        p,r=absorption(next_edges)
        if not left:success+=prob
        elif left=={i for e in next_edges for i in e}:success+=p*prob
        mean+=r*prob
    jump=1-laws[frozenset()]
    return success/jump,(1+mean)/jump

K6=tuple(combinations(range(6),2))
hist=[sum(prob for match,prob in round_law(K6).items() if len(match)==size)*5**6 for size in range(4)]
assert hist==[7360,7170,1080,15]
print('K6 U, erste Runde',*[int(a) for a in hist])
assert absorption(K6)==(1,Q(118459,28101))
print('K6 U, Erfolg und erwartete Rundenzahl',*absorption(K6))
for n in range(4,11):
    result=absorption(tuple((i,i+1) for i in range(n-1)))
    assert result[0]=={4:Q(3,4),6:Q(17,32),8:Q(381,1024),10:Q(34125,131072)}.get(n,0)
    print('Pfad',n,'U, Erfolg und erwartete Rundenzahl',*result)

# Alle 18 Zweige. Drei feste Sechsergruppen. Zähle ohne Inklusion-Exklusion
# durch rekursive Paarung mit der ersten noch freien Position.
@lru_cache(None)
def count(sizes,cut):
    if sum(sizes)==0:return (int(cut==0),int(cut.bit_count()==2),int(cut.bit_count()==3))
    i=next(k for k,a in enumerate(sizes) if a)
    left=list(sizes);left[i]-=1
    ans=[0,0,0]
    for j,n in enumerate(left):
        if n:
            left[j]-=1
            newcut=cut if i==j else cut | (1<<i) | (1<<j)
            for k,v0 in enumerate(count(tuple(left),newcut)):ans[k]+=n*v0
            left[j]+=1
    return tuple(ans)
# 0, 2 oder 3 beteiligte Gruppen. Zwei beteiligte Gruppen können Maske 3, 5, 6 haben.
A,B,C=count((6,6,6),0)
assert A+B+C==prod(range(1,18,2)) and A==15**3 and A+B==3*15*prod(range(1,12,2))-2*A
print('18, Komponenten 3,2,1',A,B,C,'Gewichte zulässig',Q(A+B,A+B+C))
print('PASS N238')

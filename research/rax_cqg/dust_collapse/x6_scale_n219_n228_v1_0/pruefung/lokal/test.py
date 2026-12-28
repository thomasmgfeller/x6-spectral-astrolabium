# SPDX-License-Identifier: Apache-2.0
"""N219–221, Referenzordnung N216. Standardbibliothek, keine Zufallszahlen."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb
from collections import Counter
if not __debug__: raise SystemExit("Ohne -O starten.")

# Einzelangebot. A und B sind Erfolge bei d beziehungsweise d+1 Angeboten.
for d in (1,2):
    n=d+1
    cut=Q(n,2*n-1)
    law={}
    for word in product((0,1),repeat=n):
        # Mittel über alle d-Teillisten
        A=Q(sum(sum(word)-b==d for b in word),n)
        B=int(sum(word)==d)
        assert A+Q(d,n)*B<=1
        law[word]=cut/n if B else (1-cut if all(word) else 0)
    assert sum(law.values())==1
    for k in (d,n):
        for I in combinations(range(n),k):
            assert sum(p for w,p in law.items() if sum(w[i] for i in I)==d)==cut
        a=Q(d,n)
        assert comb(k,d)*a**d*(1-a)**(k-d)==a**d
    print('d',d,'i.i.d.',a**d,'austauschbar bis d+1',cut)

# Prüfe erreichbare Restkapazitäten und unterscheidende Fortsetzungen.
for caps in ((1,),(2,),(1,2,2,2)):
    def step(x,i):
        y=list(x)
        y[i]=max(0,x[i]-1)
        return tuple(y)
    states={caps}
    for _ in range(sum(caps)):
        states.update({step(x,i) for x in states for i in range(len(x))})
    assert states==set(product(*(range(a+1) for a in caps)))
    for x,y in combinations(states,2):
        i=next(i for i in range(len(caps)) if x[i]!=y[i])
        for _ in range(min(x[i],y[i])): x,y=step(x,i),step(y,i)
        assert bool(x[i])!=bool(y[i])
    print('Kapazitäten',caps,'Zustände',len(states),'Bits',(len(states)-1).bit_length())

# Topologietest. Die Namen dienen nur dem Aufbau und Ergebnisvergleich.
def graph(m,extra=0):
    P={}
    def put(j,*parents):
        assert j not in P
        P[j]=set(parents).union(*(P[i] for i in parents))
    for i in range(5):put(i,*([i-1] if i else []))
    for z in 'AB':
        for i in range(1,10):put(z+str(i),z+str(i-1) if i>1 else 4)
    pairs=[(7,7)]*m+[(a,b) for a,row in enumerate(('00020','02002','00600','20020','02000'),5)
                    for b,n in enumerate(row,5) if (a,b)!=(7,7) for _ in range(int(n))]
    for i,(a,b) in enumerate(pairs):
        put(('e',i),'A'+str(a),'B'+str(b))
        put(('f',i),('e',i))
        put(('g',i),('f',i))
    old=set(P)
    for i in range(m//2):
        put(('h',i),('g',2*i),('g',2*i+1))
        for j in (0,1):
            put(('k',i,j),('h',i))
            put(('l',i,j),('k',i,j))
        put(('q',i),('l',i,0),('l',i,1))
        put(('r',i),('q',i))
    for i in range(1+extra):put(('p',i),*(('e',j) for j in range(m)))
    put('s',('p',0),*(('r',i) for i in range(m//2)))
    return P,old

def maxima(P,S):
    return S-set().union(*(P[i] for i in S))

def quota(P,j):
    def a(y):
        parents=maxima(P,P[y])
        if len(parents)<2:return 1
        common=set.intersection(*(P[i] for i in parents))
        return max(1,len(maxima(P,common)))
    return min((a(y) for y in maxima(P,P[j])),default=1)

for m in range(4,19,2):
    P,old=graph(m)
    counts=Counter(frozenset(P[j]) for j in set(P)-old)
    assert all(quota(P,j)==counts[frozenset(P[j])] for j in set(P)-old)
    assert sum(P[j]==P['e',0] for j in P)==m and quota(P,('e',0))==1
    perm=dict(zip(P,range(len(P),0,-1)))
    relabel={perm[j]:{perm[i] for i in anc} for j,anc in P.items()}
    assert all(quota(P,j)==quota(relabel,perm[j]) for j in P)
    print('m',m,'Anbauten',sum(counts.values()),'Elternlisten',len(counts),'e erwartet',m,'Regel',1)
P,_=graph(6)
U,_=graph(6,1)
assert len(P)==100 and len(U)==101 and all(P[i]==U[i] for i in P)
assert U['p',1]==U['p',0] and len(U['s'])==59 and ('p',1) not in U['s']
assert U['k',0,0]==U['k',0,1]
assert len(U['p',0])==25 and len(U['k',0,0])==26
assert len(maxima(U,U['p',0]))==6 and len(maxima(U,U['k',0,0]))==1
print('Vergangenheit p k s',25,26,59,'direkte Eltern p k',6,1)
# Rationale Repräsentanten ab 13, Zeiten aus N218.
times=dict(e=0,f=Q(1,64),g=Q('0.04855757580528035'),h=Q(1,4),
           k=Q('1.13025358156932349'),p=Q('4.69564790117196609'))
def view(j):
    coeff={}
    for i in U[j]:
        n=sum(i in U[z] for z in U[j])
        if n<4:
            assert isinstance(i,tuple)
            coeff[i]=((1,-9,16,-8)[n],times[j[0]]-times[i[0]])
    M=Q(137,2)+sum(c*d*d for c,d in coeff.values())
    return M,Q(1062,137*4096)*M,-M*M/4,{i:c*d*M for i,(c,d) in coeff.items()}
for first,last in [(('p',0),('p',1)),(('k',0,0),('k',0,1))]:
    M,w,A,R=view(first)
    assert (M,w,A,R)==view(last) and 0<w<1
    print(first[0],'M, w, -M²/4, Delta e0 am Gitter',*(format(float(x),'.8f') for x in (M,w,A,R['e',0])))
print('PASS N219–221')

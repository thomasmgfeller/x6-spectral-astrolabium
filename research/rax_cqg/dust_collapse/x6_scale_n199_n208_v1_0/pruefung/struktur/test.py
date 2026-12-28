# SPDX-License-Identifier: Apache-2.0
"""N205–207. Induzierte Muster und statische Ableitungen. Keine Eingabedateien."""
from collections import Counter
from itertools import combinations
from math import comb
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Ohne -O starten.")

def match(seq):
    if not seq:
        yield ()
        return
    for j in range(1,len(seq)):
        for tail in match(seq[1:j]+seq[j+1:]):
            yield ((seq[0],seq[j]),)+tail

def members(bits):
    while bits:
        low=bits & -bits
        yield low.bit_length()-1
        bits-=low

scale=10**12
x=scale//64
t=scale//4
def poset(m,H,P,corner):
    # Rationale Proben an zwei Ecken der N194-Zeitbox.
    y,v,u,w=[i+corner for i in (48557575805,2379665445146,2496238120767,2530539961858)]
    past=[]
    times=[]
    def add(time,*parents):
        anc=0
        for i in parents:
            anc |= (1<<i) | past[i]
        past.append(anc)
        times.append(time)
        return len(past)-1
    root=add(-57*scale//4)
    for k in range(-13,-9):
        root=add(k*scale,root)
    arms=[]
    for _ in range(2):
        chain=[root]
        for i in range(1,10):
            chain.append(add((i-10)*scale,chain[-1]))
        arms.append(chain)
    e,g=[],[]
    for i,row in enumerate(('00020','02002','00'+str(m)+'00','20020','02000'),5):
        for j,n in enumerate(row,5):
            for _ in range(int(n)):
                a=add(0,arms[0][i],arms[1][j])
                b=add(x,a)
                # Unbeteiligte g werden ausschliesslich für Ordnungszahlen benutzt.
                c=add(y if i==j==7 else None,b)
                if i==j==7:
                    e.append(a)
                    g.append(c)
    for i,j in H:
        add(w,add(v,add(t,g[i],g[j])))
    for i,j in P:
        add(u,e[i],e[j])
    n=len(past)
    assert len(e)==m and n==59+5*m
    future=[0]*n
    for b,anc in enumerate(past):
        for a in members(anc):
            future[a] |= 1<<b
    # Unmarkierte Erkennung des Testunterraums in diesen Ordnungen.
    found=[i for i in range(n) if past[i].bit_count()==19 and future[i].bit_count()==6]
    assert e==found
    # Ohne Zeitwerte: Anzahl gemeinsamer strikter Nachfolger rekonstruiert
    # die beiden Paarungen auf den durch ihre Anzahlen erkannten Orten.
    for i,j in combinations(range(m),2):
        common=(future[found[i]] & future[found[j]]).bit_count()
        assert common in (0,1,3,4)
        assert (common>=3)==((i,j) in H)
        assert (common in (1,4))==((i,j) in P)
    return past,future,e,times,v,u

def component_sizes(past,future,e):
    subset=0
    for i in e:
        subset |= future[i] | (1<<i)
    sizes=[]
    while subset:
        group=subset & -subset
        while True:
            more=group
            for j in members(group):
                more |= (past[j] | future[j]) & subset
            if group==more:
                break
            group=more
        sizes.append(group.bit_count())
        subset-=group
    return tuple(sorted(sizes))

def counting(past,future):
    n=len(past)
    hist=Counter((past[j]&future[i]).bit_count() for j in range(n) for i in members(past[j]))
    # Für i<j<k in der Geburtsfolge sind nur drei Vorwärtsrelationen möglich.
    masks=[0]*8
    for i,j in combinations(range(n),2):
        bit=(past[j]>>i)&1
        later=(1<<n)-(1<<(j+1))
        left=future[i]&later
        right=future[j]&later
        masks[bit]   += (later ^ (left|right)).bit_count()
        masks[bit+2] += (left & ~right).bit_count()
        masks[bit+4] += (right & ~left).bit_count()
        masks[bit+6] += (left & right).bit_count()
    assert masks[5]==0
    triples=(masks[0],masks[1]+masks[2]+masks[4],masks[3],masks[6],masks[7])
    assert sum(triples)==comb(n,3)
    # Zähle obere Antiketten in der gemeinsamen Zukunft jedes unteren Paars.
    def quad(domain):
        total=0
        for i,j in combinations(members(domain),2):
            if past[j] & (1<<i):
                continue
            c=future[i]&future[j]&domain
            total += comb(c.bit_count(),2)-sum((c&future[k]).bit_count() for k in members(c))
        return total
    return tuple(sorted(hist.items())),triples,quad((1<<n)-1)

def curvature(past,future,e,times):
    # -Summe M², in Einheiten 1/scale⁴. Nur veränderliche Terme.
    effect=0
    for i in e:
        effect |= (1<<i) | future[i]
    terms=[]
    for j in members(effect):
        terms_j=[]
        for i in members(past[j]):
            n=(past[j]&future[i]).bit_count()
            if n<4:
                delta=times[j]-times[i]
                assert delta>0
                terms_j.append(((1,-9,16,-8)[n],delta,i))
        terms.append((j,terms_j))
    def action(shifts):
        result=0
        for j,rel in terms:
            d=shifts.get(j,0)
            M=137*scale**2//2
            for c,gap,i in rel:
                M+=c*(gap+d-shifts.get(i,0))**2
            result-=M*M
        return result
    # Fünfpunktregel für die Diagonale und Polarisation für Kreuzterme.
    # Das Ergebnis ist exakt C mal scale² am angegebenen rationalen Punkt.
    center=action({})
    def second(keys):
        def f(r):
            return action(dict.fromkeys(keys,r))
        num=16*(f(1)+f(-1))-f(2)-f(-2)-30*center
        assert num%48==0
        return num//48
    m=len(e)
    C=[[0]*m for _ in range(m)]
    for i in range(m):
        C[i][i]=second([e[i]])
        for j in range(i):
            num=second([e[i],e[j]])-C[i][i]-C[j][j]
            assert num%2==0
            C[i][j]=C[j][i]=num//2
    return C

def recover(C,a,b):
    # Aus Z=(C-dI)²-(a²+b²)I folgen Spuren der Permutationspotenzen.
    m=len(C)
    d=C[0][0]
    X=[[x-d*(i==j) for j,x in enumerate(row)] for i,row in enumerate(C)]
    def multiply(A,B):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
    def trace(A):
        return sum(row[i] for i,row in enumerate(A))
    X2=multiply(X,X)
    Z=[[x-(a*a+b*b)*(i==j) for j,x in enumerate(row)] for i,row in enumerate(X2)]
    power=[[int(i==j) for i in range(m)] for j in range(m)]
    fixed={0:m}
    cycles={}
    for j in range(1,m//2+1):
        power=multiply(power,Z)
        moment,rem=divmod(trace(power),(a*b)**j)
        assert rem==0
        mid=sum(comb(j,k)*fixed[abs(j-2*k)] for k in range(1,j))
        fixed[j],rem=divmod(moment-mid,2)
        assert rem==0
        left=fixed[j]-sum(2*k*num for k,num in cycles.items() if j%k==0)
        cycles[j],rem=divmod(left,2*j)
        assert rem==0 and cycles[j]>=0
    shape=tuple(10*k for k,num in cycles.items() for _ in range(num))
    return shape,trace(X2)+m*d*d,trace(multiply(X2,X2))

def run(m):
    H=tuple((i,i+1) for i in range(0,m,2))
    cases=Counter()
    hist0=triples0=base=None
    ref={}
    d0={}
    for P in match(tuple(range(m))):
        q=len(set(P)&set(H))
        for corner in (0,1):
            past,future,e,times,v,u=poset(m,H,P,corner)
            if corner==0:
                shape=component_sizes(past,future,e)
                hist,triples,quad=counting(past,future)
                if base is None:
                    base,hist0,triples0=quad-3*q,hist,triples
                assert (hist,triples,quad)==(hist0,triples0,base+3*q)
                cases[shape,q,quad]+=1
            a=-512*t*t-128*v*v
            b=-2*u*u
            C=curvature(past,future,e,times)
            d=d0.setdefault(corner,C[0][0])
            for i in range(m):
                for j in range(i+1):
                    edge=(j,i)
                    assert C[i][j]==d*(i==j)+a*(edge in H)+b*(edge in P)
            found,second,fourth=recover(C,a,b)
            assert found==shape
            assert second==m*(d*d+a*a+b*b)+4*q*a*b
            assert ref.setdefault((corner,shape),(second,fourth))==(second,fourth)
    if m==6:
        assert triples0==(44128,15417,39429,3282,11308) and base==82284
        assert cases=={((10,10,10),3,82293):1, ((10,20),1,82287):6, ((30,),0,82284):8}
    if m==8:
        assert sum(cases.values())==105 and len(cases)==5
        assert cases[(20,20),0,112108]==12 and cases[(40,),0,112108]==48
        for corner in (0,1):
            v,u=2379665445146+corner,2496238120767+corner
            a,b=-512*t*t-128*v*v,-2*u*u
            s1,f1=ref[corner,(20,20)]
            s2,f2=ref[corner,(40,)]
            assert s1==s2 and f1-f2==16*a*a*b*b
    print("Orte",len(past),"Fälle",sum(cases.values()),"Dreier",triples0)
    print("Intervalle",hist0)
    for (shape,q,quad),count in sorted(cases.items()):
        tr=Q(ref[0,shape][0],scale**4)
        print("Komponenten",shape,"q",q,"Fälle",count,"K22",quad,"Spur(C²) untere Zeitecke x1000 abgerundet",int(1000*tr))
    print("Rekonstruktionen aus Momenten",2*sum(cases.values()))
run(6)
run(8)
print("PASS N205–N207")

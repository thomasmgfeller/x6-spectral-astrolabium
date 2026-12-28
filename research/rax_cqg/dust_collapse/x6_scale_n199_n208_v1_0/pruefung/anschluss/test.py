#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""X6-SCALE N199–201 mit Vor- und Strukturkontrollen.
Ausführen: python3 -IBS test.py (Python >=3.10, offline).
Grunddaten: github.com/thomasmgfeller/x6-spectral-astrolabium
N169–188 @ 5428f08fa50eff052308de6a4fbd88ded4eef495
N189–198 @ d319a3a19affafc011df8632141c55d3a6e710c6 (Merge #657)
Alle Entscheidungen beruhen auf ganzen Zahlen bzw. Brüchen. Dezimalzahlen
in Ausgaben sind gerundet. Existenzargumente stehen im Begleitbericht.
Sternchen in Ausgaben markieren Tests an rationalen Repräsentanten.
Keine Änderung am Repository. Keine Datenübertragung. Keine Messdaten.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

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

def old_clocks():
    roots, critical, errors, costs = {}, set(), [], []
    low, high = Q("0.020736704256"), Q("0.020736704257")
    for a,b in product(range(1,6), repeat=2):
        if branch(a,b,0,0)[1] <= 0:
            continue
        assert branch(a,b,low,low)[3] > 0
        if branch(a,b,high,high)[3] < 0:
            critical.add((a,b))
        assert branch(a,b,high,0)[1] > 0
        lo, hi = x,t
        assert branch(a,b,x,lo)[3] > 0 > branch(a,b,x,hi)[3]
        for _ in range(100):
            m = (lo+hi)/2
            if branch(a,b,x,m)[3] > 0:
                lo = m
            else:
                hi = m
        y = roots[a,b] = Box(lo,hi)
        U,V,W,_ = branch(a,b,x,y)
        assert all(map(admissible,(U,V,W)))
        for speed in (Q(99,100), Q(101,100)):
            delta = Q(1,512)
            assert lo-x-delta/2 > speed*delta/2
            s = (y-delta/2)*(1/speed)+delta/2
            err = branch(a,b,x/speed,s)[3] * (1 if speed>1 else -1)
            assert Q(".352582") < err.l <= err.r < Q(".622161")
            errors.append(err)
        costs.append([16-1024*(a0*(z/4096))**2 for a0 in (V,W)])
    assert len(roots)==22 and critical=={(3,5),(5,3)}
    assert set(product(range(1,6),repeat=2))-roots.keys()=={(4,5),(5,4),(5,5)}
    assert all(Q("11.650442") < f0 < Q("15.981437") for f0,_ in costs)
    for values,expected in (([g for _,g in costs],18),([f+g for f,g in costs],14)):
        assert all(q.l*q.r>0 for q in values) and sum(q.r<0 for q in values)==expected
    print("N169–173: 22/25, x* in",low,high,"; 44/44 Restfehler ungleich null.")
    print("y für (3,3),(2,4),(1,5):", *(roots[p] for p in [(3,3),(2,4),(1,5)]))
    print("Minimaxfehler aus U,x bei s=6:",(roots[3,3]-roots[1,5])*Q(1,2))
    print("Unter 1:1-Potentialannahme: f min %.12f, 18 negative g, 14 negative Summen."
          % min(f for f,g in costs))
    # Für 0<x<1/40 und x<y<1/4 liegt jeder Zweigbeitrag zu H
    # zwischen 7/16 und 10/16. Zähle unterscheidbare Exemplare.
    for name,matrix,expected in zip("I II III".split(),matrices,(260330,259829,260074)):
        pairs = cells(matrix)
        assert len(pairs)==18 and set(pairs)<=roots.keys()
        good = bad = 0
        for n in range(1,19):
            for group in combinations(pairs,n):
                const16 = 1096
                for axis in zip(*group):
                    m = min(axis)
                    if axis.count(m)==1:
                        const16 -= 8*(4*m+1)**2
                if const16+7*n>0:
                    assert const16+10*n < 16*528
                    good += 1
                else:
                    assert const16+10*n < 0
                    bad += 1
        assert good==expected and good+bad==2**18-1
        print("N175",name,"zulässig / negativ",good,bad)
    return roots

Y = old_clocks()
y = Y[3,3]
V,W = branch(3,3,x,y)[1:3]
H = Q(137,2)+2*((t-y)**2-9*(t-x)**2+16*t*t)
E0, F0, G0 = 16*t*H, V*(6+x)+W*(y-x)-9*(t-x)*H, -W*(32-x+8*y)+(t-y)*H
D = 3*E0+2*F0+G0
assert D.r < -2571 and (-t+9*y-32*x).r<0 and (x-y).r<0
print("N187: D =",D)
v = near("2.3796654451461650308722824","1e-19")
w = near("2.5305399618585841617343901","5e-19")
U = {2:near("2.496238120767771913902962","1e-17"),
     4:near("5.22791641760252","1e-13"),
     6:near("4.66711585100035","1e-13")}
def K(v):
    return Q(137,2)+(v-t)**2+2*(-9*(v-y)**2+16*(v-x)**2-8*v*v)
def L(v,w):
    return Q(137,2)+(w-v)**2-9*(w-t)**2+2*(16*(w-y)**2-8*(w-x)**2)
def P(r,u):
    return Q(201,2)+64*u+18*u**2 if r==2 else Q(137,2)+r*u**2
def S(v,w):  # 2F+G, nach symbolischer Zusammenfassung
    return 2*F0+G0+(23*v-32*x+9*y)*K(v)-16*(y-x)*L(v,w)
def G(v,w):
    return G0-9*(v-y)*K(v)+16*(w-y)*L(v,w)
def crosses(tag,A,B0):
    assert A.r < 0 < B0.l, (tag,str(A),str(B0))
    print(tag,"Randvorzeichen",A,B0)

assert all(map(admissible,(H,K(v),L(v,w))))
assert t<v.l<v.r<w.l
# G_w>0: L>0 und L_w>0. Eindeutige stetige w(v)-Wurzel.
assert (2*(w-v)-18*(w-t)+64*(w-y)-32*(w-x)).l>0
crosses("G auf w-Flächen",G(v,w.l),G(v,w.r))
crosses("2F+G auf v-Flächen",S(v.l,w),S(v.r,w))
T = 8*v*K(v)-E0
assert 929<T.l<T.r<930
print("Benötigter Seitenbeitrag T =",T)
for r,u in U.items():
    assert admissible(P(r,u))
    if r>=4:
        assert w.r<u.l
    crosses("E bei r="+str(r),u.l*P(r,u.l)-T,u.r*P(r,u.r)-T)
    print("r",r,"u",u,"M",P(r,u),"w_stationaer",P(r,u)*(z/4096))
    if r>=4:
        print("R_p =",-r*T)
        shifted=u+Q(1,1000)
        change=shifted*P(r,shifted)-u*P(r,u)
        assert admissible(P(r,shifted)) and change.l>0
        print("Zeitfehler +0.001 bei p, Delta E je beteiligtem e",change)

# Direkte zweite Rechnung auf der gesamten Ordnung. Die lokalen Schichten
# werden aus den offenen Intervallen der transitiven Hülle gebildet.
# NUR Repräsentanten auf den Mittelpunkten. Der Existenzbeweis oben
# benutzt die Flächenvorzeichen, niemals eine numerische Nulltoleranz.
fixed = ((0,1),(2,3),(4,5))
def pairing(items):
    if not items:
        yield ()
        return
    i,*rest = items
    for j in rest:
        for tail in pairing([k for k in rest if k!=j]):
            yield ((i,j),)+tail

def build(hpairs,pgroups):
    age, past = {}, {}
    def add(key,tm,*direct):
        assert key not in age and all(age[a]<tm for a in direct)
        assert all(a not in past[b] for a,b in combinations(direct,2))
        assert all(b not in past[a] for a,b in combinations(direct,2))
        age[key] = tm
        past[key] = set(direct).union(*(past[a] for a in direct))
    for i,tm in enumerate((Q(-5,4),0,1,2,3)):
        add("r"+str(i),tm,*(["r"+str(i-1)] if i else []))
    for side in "AB":
        for i in range(1,10):
            add(side+str(i),3+i,side+str(i-1) if i>1 else "r4")
    pairs = sorted(cells(matrices[1]),key=lambda ab: ab!=(3,3))
    assert pairs[:6]==[(3,3)]*6
    for i,(a,b) in enumerate(pairs):
        key = str(i)
        add("e"+key,13,"A"+str(10-a),"B"+str(10-b))
        add("f"+key,13+x,"e"+key)
        add("g"+key,13+Y[a,b].mid(),"f"+key)
    assert len(past)==77
    for tag,tm in (("h",t),("k",v.mid()),("l",w.mid())):
        for i,(a,b) in enumerate(hpairs):
            parents = {"h":("g"+str(a),"g"+str(b)),"k":("h"+str(i),),
                       "l":("k"+str(i),)}[tag]
            add(tag+str(i),13+tm,*parents)
    for i,members in enumerate(pgroups):
        add("p"+str(i),13+U[len(members)].mid(),*("e"+str(j) for j in members))
    return age,past

def evaluate(hpairs,pgroups):
    age,past = build(hpairs,pgroups)
    deriv = dict.fromkeys(age,0)
    targets = ["e"+str(i) for i in range(6)]
    C = [[0]*6 for _ in range(6)]
    fcurv = [0,0]
    hist = Counter()
    changes = Counter()
    coeff = (1,-9,16,-8)
    for j,anc in past.items():
        if j in ("r0","r1","r2","r3"):
            # Vier fest vorgegebene Stammgewichte. Für die Differenzen
            # und Zielableitungen sind diese vier Terme irrelevant.
            for i in anc:
                hist[sum(i in past[k] for k in anc)]+=1
            continue
        M = Q(137,2)
        entries = []
        for i in anc:
            d = sum(i in past[k] for k in anc)
            hist[d] += 1
            if d>=4:
                continue
            gap = age[j]-age[i]
            M += coeff[d]*gap**2
            entries.append((i,coeff[d],gap))
        assert admissible(M), (j,M)
        if j.startswith("p") and len(pgroups[0])>=4:
            assert {i for i,c,gap in entries}=={"e"+str(k) for k in pgroups[int(j[1:])]}
            assert M==P(len(pgroups[0]),age[j]-13)
        # Gradient aller freien Terme, inklusive Eigenanteil.
        for i,c,gap in entries:
            deriv[i]+=c*gap*M
            deriv[j]-=c*gap*M
            if j[0] in "hklp":
                changes[i]+=c*gap*M
                changes[j]-=c*gap*M
        # Die zweite Ableitung entlang einer Richtung ergibt sich aus M',
        # M'' und dem festen Polynom -M²/4. Für e-Mischterme: Polarisation.
        if not (j in targets or j in ("f0","f1") or
                any(i in targets or i in ("f0","f1") for i,c,gap in entries)):
            continue
        def curvature(direction):
            a,b = 0,0
            for i,c,gap in entries:
                step = direction.get(j,0)-direction.get(i,0)
                a+=c*gap*step
                b+=c*step**2
            return -2*a*a-M*b
        for d0,sgn in enumerate((1,-1)):
            fcurv[d0]+=curvature({"f0":1,"f1":sgn})
        diag = [curvature({i:1}) for i in targets]
        for a in range(6):
            C[a][a]+=diag[a]
            for b in range(a):
                cross=(curvature({targets[a]:1,targets[b]:1})-diag[a]-diag[b])*Q(1,2)
                C[a][b]+=cross
                C[b][a]+=cross
    assert sum(changes.values())==0
    hit = {i for pair in hpairs for i in pair}
    seen = {i for g in pgroups for i in g}
    for i in hit:
        for label in "efg":
            assert abs(deriv[label+str(i)])<Q(1,10**8)
    for i in seen-hit:
        assert abs(deriv["e"+str(i)]-T.mid())<Q(1,10**8)
    if len(pgroups[0])>=4:
        untouched = list(age)[:77]
        for i in untouched:
            if i[0] not in "efg" or int(i[1:]) not in seen:
                assert changes[i]==0
        assert abs(deriv["p0"]+len(seen)*T.mid())<Q(1,10**8)
    if (0,1) in hpairs:
        assert -13931<fcurv[0]<-13930 and 789<fcurv[1]<790
    return past, hist, C, deriv, changes

for count,r in ((1,4),(2,4),(3,6)):
    past,hist,C,deriv,changes=evaluate(fixed[:count],[tuple(range(r))])
    assert len(past)==77+3*count+1
    print("* Orte",len(past),"Ziele",6*count,"zusätzliche e",r-2*count,
          "R(h,k,l,p)",*[round(float(deriv[a+"0"]),6) for a in "hklp"])
    assert all(changes[a]==0 for a in ("A6","A7","B6","B7"))
allpairs = list(pairing(list(range(6))))
assert len(allpairs)==15
for pairs in allpairs:
    evaluate(pairs,[tuple(range(6))])
print("* 87 Orte: alle 15 Paarungen ab 77, davon 3 mit erstem h=(0,1) ab 78.")

# N193 unabhängig als endliche Prüfung der trennenden linearen Formen.
# Jeder Index ist der letzte berührte alte Kettenort aus e,f,g,h.
# -1 bedeutet kein Beitrag. Die 40 Projektionen enthalten alle Varianten.
def lower_bound():
    functionals = [(1,0,0),(0,-1,0),(0,0,-1),(-3,-2,-1),(-1,-9,0),
                   (1,0,-10),(-1,0,-1)]
    times = [0,x,y,t]
    def dot(fs,rs):
        return sum(f*q for f,q in zip(fs,rs))
    def nonnegative(fs,k,earlier,minimum):
        if k<0:
            return True
        c = [(1,-9,16,-8,0)[k-i+int(i<=earlier)] if i<=k else 0
             for i in range(3)]
        return dot(fs,c)>=0 and B(dot(fs,[a*(minimum-times[i]) for i,a in enumerate(c)])).l>=0
    matched=0
    for linked,i,j in product((False,True),range(-1,4),range(-1,4)):
        if linked and i>j:
            continue
        lo1,lo2=times[i],times[j]
        if linked and i==j==2:
            # Bei erster Zeit <= t kann der positive erste G-Beitrag
            # den Fehlbetrag nie decken. Der zweite Beitrag ist negativ.
            assert G0.r+t*limit<0
            lo1=lo2=t
        assert any(dot(fs,(E0,F0,G0)).l>0 and
                   nonnegative(fs,i,-1,lo1) and
                   nonnegative(fs,j,i if linked else -1,lo2) for fs in functionals)
        matched+=1
    assert matched==40
    print("N193: alle 40 Muster mit höchstens zwei Geburten ausgeschlossen.")
lower_bound()

def interval_certificate(count,r):
    """Direkte Intervallrechnung auf allen Orten. LDLᵀ in Intervallen.

    Für jede Operation im Schur-Komplement nach aussen runden. Die
    Pivotvorzeichen zählen negative und positive Richtungen. Kein
    numerischer Schwellwert für die Trägheit. Hier sind nur die
    6*count Zielzeiten veränderlich, alle freien Gewichte folgen nach.
    """
    age,past=build(fixed[:count],[tuple(range(r))])
    pairs=sorted(cells(matrices[1]),key=lambda ab: ab!=(3,3))
    for i,ab in enumerate(pairs):
        age["g"+str(i)]=13+Y[ab]
    for j in range(count):
        age["k"+str(j)]=13+v
        age["l"+str(j)]=13+w
    age["p0"]=13+U[r]
    clocks={j:B(a0) for j,a0 in age.items()}
    labels=[key+str(i) for i in range(2*count) for key in "efg"]
    pos={key:i for i,key in enumerate(labels)}
    n=len(labels)
    A=[[Box(0) for _ in labels] for _ in labels]
    R={key:Box(0) for key in age}
    support=set()
    for j in list(age)[4:]:
        M=Box(Q(137,2))
        bvec={}
        terms=[]
        for i in sorted(past[j]):
            gap=clocks[j]-clocks[i]
            assert gap.l>0
            layer=sum(i in past[a] for a in past[j])
            if layer>=4:
                continue
            c=(1,-9,16,-8)[layer]
            if j[0] in "hklp":
                support.add(i)
            M+=c*gap**2
            dd={pos[s]:sign for s,sign in [(i,-1),(j,1)] if s in pos}
            terms.append((i,c,gap,dd))
            for p,sign in dd.items():
                bvec[p]=bvec.get(p,0)+c*gap*sign
        assert admissible(M)
        for i,c,gap,dd in terms:
            R[i]+=M*c*gap
            R[j]-=M*c*gap
            for p,s0 in dd.items():
                for q,s1 in dd.items():
                    A[p][q]-=M*c*s0*s1
        for p,b0 in bvec.items():
            for q,b1 in bvec.items():
                A[p][q]-=2*b0*b1
    untouched=set(list(age)[:77])-set(labels)-{"e"+str(i) for i in range(2*count,r)}
    assert not (support & untouched)
    assert all(R[i].l<=0<=R[i].r and R[i].r-R[i].l<Q(1,10**8) for i in labels)
    assert all(R[i].l>10000 for i in ("A6","A7","B6","B7"))
    assert (R["p0"]+r*T).l<=0<=(R["p0"]+r*T).r
    # Nach aussen gerundete Grenzen für den Vergleich mit N208.
    for key in ("A6","B6","A7","B7","h0","k0","l0","p0"):
        a0=R[key]
        print("Last",len(age),key,a0.l*10**9//1,-((-a0.r)*10**9//1))
    for k in range(2*count,r):
        extra=R["e"+str(k)]
        assert 929<extra.l<extra.r<930
    for key,reg in [("v",v),("w",w),("u",U[r])]:
        print("Box",len(age),key,reg.l,reg.r)
    plus=A[1][1]+A[4][4]+2*A[1][4]
    minus=A[1][1]+A[4][4]-2*A[1][4]
    assert -13931<plus.l<plus.r<-13930 and 789<minus.l<minus.r<790
    def outward(val):
        scale=10**28
        return Box(Q((val.l*scale)//1,scale),-Q((-val.r*scale)//1,scale))
    signs=[]
    for p in range(n):
        h=A[p][p]
        assert h.l*h.r>0
        signs.append(1 if h.l>0 else -1)
        inv=Box(1/h.r,1/h.l)
        for i in range(p+1,n):
            ratio=A[i][p]*inv
            for j in range(i,n):
                A[i][j]=A[j][i]=outward(A[i][j]-ratio*A[p][j])
    assert (signs.count(-1),signs.count(1))==(4*count,2*count)
    print("Zertifikat",len(age),"Orte: Trägheit (-,+)",signs.count(-1),signs.count(1),
          "alte Orte ausserhalb des Trägers",len(untouched))
    if r==6:
        print("Arme A6, A7",R['A6'],R['A7'],"; f+, f-",plus,minus)

for count,r in ((1,4),(2,4),(3,6)):
    interval_certificate(count,r)


def statistics(past):
    """Induzierte Dreier und K_2,2, ohne Zeiten, Markierungen oder Schichten."""
    n = len(past)
    future = {i:{j for j in past if i in past[j]} for i in past}
    R = sum(map(len,past.values()))
    chains = sum(len(past[a])*len(future[a]) for a in past)
    vee = sum(comb(len(a),2) for a in future.values())-chains
    inv = sum(comb(len(a),2) for a in past.values())-chains
    one = (n-2)*R-3*chains-2*vee-2*inv
    anti = comb(n,3)-one-vee-inv-chains
    def k22(direction):
        s = 0
        for i,j in combinations(past,2):
            if i in past[j] or j in past[i]:
                continue
            common=direction[i]&direction[j]
            s+=comb(len(common),2)-sum(len(past[a]&common) for a in common)
        return s
    total = k22(past)
    assert total==k22(future)
    return (anti,one,vee,inv,chains),total

def components(past):
    left = set(list(past)[77:]) | {a+str(i) for a in "efg" for i in range(6)}
    sizes=[]
    while left:
        s={left.pop()}
        while True:
            extra = {i for i in left if any(i in past[j] or j in past[i] for j in s)}
            if not extra:
                break
            left-=extra
            s|=extra
        sizes.append(len(s))
    return tuple(sorted(sizes))

a = -512*t*t-128*v**2
b = -2*U[2]**2
d = -8-V-2*x*x+9*W-162*y**2-16*H+8*K(v)-P(2,U[2])+a+b
assert (d-a-b).r<0 and (4*a*b).l>37728
baseline = None
counts = Counter()
for pairs in allpairs:
    past,hist,C,_,_ = evaluate(fixed,pairs)
    common = len(set(pairs)&set(fixed))
    shape = components(past)
    assert len(past)==89 and sum(hist.values())==1549
    if baseline is None:
        baseline = hist
    assert baseline==hist
    triples,quad=statistics(past)
    assert triples==(44128,15417,39429,3282,11308)
    assert quad==82284+3*common
    tr = sum(k*k for row in C for k in row)
    # Numerische Repräsentanten gegen die symbolische Matrix prüfen.
    for i,j in product(range(6),repeat=2):
        edge=tuple(sorted((i,j)))
        entry=d if i==j else a*int(edge in fixed)+b*int(edge in pairs)
        assert entry.l<=C[i][j]<=entry.r
    prediction = 6*(d*d+a*a+b*b)+4*common*a*b
    assert prediction.l<tr<prediction.r
    assert {3:(10,10,10),1:(10,20),0:(30,)}[common]==shape
    counts[common,shape,quad,round(tr,3)] += 1
assert sorted(counts.values())==[1,6,8]
print("N197: Dreier",triples)
for key,n in sorted(counts.items()):
    print("r, Komponenten, K22, Spur(C²), Häufigkeit:",*key[:3],float(key[3]),n)
print("Zuwachs pro gemeinsamer Kante:",4*a*b)
print("PASS N199–201 und Vergleichsfälle")

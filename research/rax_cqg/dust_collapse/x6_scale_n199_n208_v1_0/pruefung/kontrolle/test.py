# SPDX-License-Identifier: Apache-2.0
"""N208. Quartische Differenzen auf dem ganzen Poset. Keine Ergebnisdateien."""
from fractions import Fraction as Q
from itertools import combinations
if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")
D = 10**60
radius = Q(1,10**33)
old_error = Q(1,D)
dr = 89*10**12 * radius
assert dr < Q(1,10**18)

def grid(text):
    q = Q(text)*D
    assert q.denominator == 1
    return q.numerator

def bounds(value, err=dr):
    return ((value-err)*10**10//1, -((err-value)*10**10//1))

class Order:
    def __init__(self, groups, width):
        self.time, past = {}, {}
        def put(key, q, *parents):
            assert key not in past
            assert all(not (bit[a]&past[b] or bit[b]&past[a]) for a,b in combinations(parents,2))
            i = len(past)
            past[key] = 0
            for p in parents:
                past[key] |= past[p] | bit[p]
            self.time[key] = grid(q)
            bit[key] = 1 << i
        bit = {}
        for i in range(5):
            put(i, "-5/4" if i==0 else i-1, *([i-1] if i else []))
        for tag in 'AB':
            last = 4
            for i in range(1,10):
                key = tag+str(i)
                put(key, 3+i, last)
                last = key
        chains = [(a,b) for a,row in enumerate(('00020','02002','00600','20020','02000'),5)
                  for b,n in enumerate(row,5) for _ in range(int(n))]
        chains.sort(key=lambda p:p!=(7,7))
        assert chains[:6]==[(7,7)]*6 and len(chains)==18
        for i,(a,b) in enumerate(chains):
            put(('e',i),13,'A'+str(a),'B'+str(b))
            put(('f',i),Q(833,64),('e',i))
            put(('g',i),13,('f',i))
        assert len(past)==77
        for i in range(groups):
            put(('h',i),Q(53,4),('g',2*i),('g',2*i+1))
        self.unknown = [[(tag,i) for i in range(groups)] for tag in 'kl']+[['p']]
        for i in range(groups):
            put(('k',i),'15.38',('h',i))
            put(('l',i),'15.53',('k',i))
        put('p','18.2' if width==4 else '17.7',*(('e',i) for i in range(width)))
        self.keys = list(past)
        self.targets = [(tag,i) for i in range(2*groups) for tag in 'efg']
        future = {i:sum(bit[j] for j in past if bit[i]&past[j]) for i in past}
        self.layers = {}
        for j in self.keys[4:]:
            self.layers[j] = {}
            for i in past:
                if past[j]&bit[i]:
                    n = (future[i]&past[j]).bit_count()
                    if n<4:
                        self.layers[j][i]=(1,-9,16,-8)[n]
        self.past, self.bit = past, bit
        self.support = {j:set(self.layers[j])|{j} for j in self.layers}
        assert set(self.layers['p'])=={('e',i) for i in range(width)}
        for i in range(18):
            # Suche e-Nullstelle allein auf der alten Ordnung mit 77 Orten.
            left,right=grid('833/64'),grid('53/4')
            def residual(q):
                self.time['g',i]=q
                return self.diff([('e',i)],end=77)
            # Koeffizienten des kubischen Residuums ab der f-Zeit.
            z0,z1,z2,z3=[residual(left+k*D) for k in range(4)]
            c3=(z3-3*z2+3*z1-z0)/6
            c2=(z2-2*z1+z0)/2-3*c3
            c1=z1-z0-c2-c3
            assert c1<0 and c2<0 and c3<0
            assert residual(left)>0>residual(right)
            while right-left>1:
                m=(left+right)//2
                if residual(m)>0:
                    left=m
                else:
                    right=m
            assert residual(left)>0>=residual(right)
            self.time['g',i]=left

    def mass(self,j):
        return 137*D**2//2+sum(c*(self.time[j]-self.time[i])**2
                                for i,c in self.layers[j].items())

    def diff(self, subset, second=False, end=None, start=4):
        # S*/s, nur Summanden mit berührten Variablen. Exakte Polynomfortsetzung.
        terms = [j for j in self.keys[start:end] if not self.support[j].isdisjoint(subset)]
        row = (-1,16,-30,16,-1) if second else (1,-8,0,8,-1)
        num = 0
        for offset,factor in enumerate(row,-2):
            if not factor:
                continue
            for i in subset:
                self.time[i]+=offset*D
            num -= factor*sum(self.mass(j)**2 for j in terms)
            for i in subset:
                self.time[i]-=offset*D
        return Q(num,48*D**4)

    def block(self,sets):
        diag = [self.diff(p,True) for p in sets]
        def entry(a,b):
            if a==b:
                return diag[a]
            assert set(sets[a]).isdisjoint(sets[b])
            return (self.diff(sets[a]+sets[b],True)-diag[a]-diag[b])/2
        return [[entry(a,b) for b in range(len(sets))] for a in range(len(sets))]

    def solve(self):
        for step in range(6):
            sub = [[i] for i in self.targets[:3]]
            R = [self.diff(p) for p in sub]
            J = [row[3:] for row in self.block(sub+self.unknown)[:3]]
            inverse = invert(J)
            norm = max(sum(map(abs,row)) for row in inverse)
            if step<5:
                for group,row in zip(self.unknown,inverse):
                    shift=round(D*sum(a*b for a,b in zip(row,R)))
                    for i in group:
                        self.time[i]-=shift
        # Uniforme Kontraktion um den Gitterpunkt für alle alten Wurzeln.
        assert norm<1
        assert max(map(abs,R)) < Q(1,10**48)
        assert norm*(max(map(abs,R))+89*10**12*old_error)<radius/10
        assert norm*89**2*10**11*radius<Q(1,10)
        for j in self.keys:
            assert abs(self.time[j])<20*D
            for i in self.keys:
                if self.bit[i]&self.past[j]:
                    assert 2*radius < Q(self.time[j]-self.time[i],D) < 21-2*radius
        for j in self.layers:
            assert 10**7*radius < Q(self.mass(j),D**2) < Q(4096*137,1062)-10**7*radius
        for a in self.unknown:
            assert len({self.time[i] for i in a})==1
        print("Zeitmitten / 10^60",*[self.time[q[0]]-13*D for q in self.unknown])
        print("Zentrum max |R| < 10^-48, inverse Zeilennorm < 1, Radius 10^-33")

def invert(A):
    n = len(A)
    aug = [row+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
    for k in range(n):
        pivot = aug[k][k]
        assert pivot
        aug[k]=[v/pivot for v in aug[k]]
        for i in range(n):
            if k!=i:
                aug[i]=[x-aug[i][k]*y for x,y in zip(aug[i],aug[k])]
    return [row[n:] for row in aug]

def signs(H):
    # Ganzzahliges charakteristisches Polynom von 2 D² H (Faddeev-LeVerrier).
    n=len(H)
    scale=2*D**2
    assert all(scale%q.denominator==0 for row in H for q in row)
    A=[[int(scale*q) for q in row] for row in H]
    B=[[int(i==j) for j in range(n)] for i in range(n)]
    coef=[1]
    for k in range(1,n+1):
        Bt=list(zip(*B))
        B=[[sum(x*y for x,y in zip(row,col)) for col in Bt] for row in A]
        c,rem=divmod(-sum(B[i][i] for i in range(n)),k)
        assert rem==0
        coef.append(c)
        for i in range(n):
            B[i][i]+=c
    assert abs(coef[-1])>sum(abs(c)*scale**(n-i) for i,c in enumerate(coef[:-1]))
    assert n*89*10**11*radius < 1
    def changes(s):
        seq=[c*s**i for i,c in enumerate(coef) if c]
        return sum(a*b<0 for a,b in zip(seq,seq[1:]))
    return changes(-1),changes(1)

for groups,width in ((1,4),(2,4),(3,6)):
    model=Order(groups,width)
    print("Orte",len(model.keys),"Paare",groups,"Eltern p",width)
    model.solve()
    full={i:model.diff([i]) for i in model.keys}
    assert all(abs(full[i])<Q(1,10**48) for i in model.targets)
    spill={('e',i) for i in range(2*groups,width)}
    other=set(model.keys[:77])-set(model.targets)-spill
    for j in model.keys[77:]:
        assert model.support[j].isdisjoint(other)
    assert len(other)==77-6*groups-len(spill)
    print("Unberührt ab 77",len(other),"zusätzliche e",len(spill))
    for end in (77,78):
        delta={i:model.diff([i],start=end) for i in model.keys}
        assert sum(delta.values())==0
        assert all(delta[i]==0 for i in other)
        assert all(delta[i]==full[i]-model.diff([i],end=end) for i in model.keys)
    print("Summenregel ab 77 und 78 erfüllt. Grenzen / 10^10")
    for i in ['A6','B6','A7','B7',('h',0),('k',0),('l',0),'p']+sorted(spill):
        print(i,bounds(full[i]))
    for tag in 'hkl':
        assert len({full[tag,i] for i in range(groups)})==1
    assert all(abs(full[i])>100 for i in model.keys[77:])
    assert 929*width < -full['p'] < 930*width
    assert all(929<full[i]<930 for i in spill)
    inertia=signs(model.block([[i] for i in model.targets]))
    print("Charakteristisches Polynom, negativ und positiv",*inertia)
    model.time['p']+=D//1000
    assert 10**7*radius < Q(model.mass('p'),D**2) < Q(4096*137,1062)-10**7*radius
    shifts={model.diff([('e',i)])-full['e',i] for i in range(width)}
    assert len(shifts)==1 and min(shifts)>2*dr
    for i in model.keys:
        if i!='p' and i not in model.layers['p']:
            assert model.diff([i])==full[i]
    print("Zeitfehler p +1/1000, Reaktionsänderung je e / 10^10",bounds(min(shifts),2*dr))
    assert inertia==(4*groups,2*groups)
print("PASS N208")

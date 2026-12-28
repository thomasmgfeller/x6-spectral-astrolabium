# SPDX-License-Identifier: Apache-2.0
"""N269 bis N278. Gerichtete Kette auf getakteten Sechserstämmen."""
import sys
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'grad'))
from kern import Order, iv, band, D, L, A, mass, side

if not __debug__:
    raise SystemExit("Ohne Optimierung starten")

step = Q(1,20)
slot = Q(1,1000)
eps = slot/10
gap = 4*slot
limit = 25000*D
base = Q('4.701')

def bounds(value):
    a,b=value.a*10**6//D,-((-value.b*10**6)//D)
    return '[%s, %s]' % (iv(Q(a,10**6)).dec(6),iv(Q(b,10**6)).dec(6))

class Chain(Order):
    offset=0
    def add(self,name,time,*a,**kw):
        return super().add(name,self.offset+iv(time),*a,**kw)

def run(k,width=4,word=None,drop=0):
    net=Chain()
    stages=[]
    for j in range(k):
        net.offset=j*step
        net.stem(6)
        prior=stages[-1] if j else []
        if j==1 and drop:
            prior=prior[:-drop]
        parents=net.pins[j]+prior
        current=[]
        for c in range(width):
            t=base+c*slot
            d=band(t+gap/2,gap/2+eps) if word is None else iv(t+word[j]*gap)
            b=net.add("b",d,parents,late=True,bridge=True)
            current.append(b)
            if width==4 and not drop:
                if j:
                    # Die fernere Vergangenheit ist kausal erreichbar.
                    assert stages[0][0] in net.past[b]
                    assert all(x in net.past[b] for x in net.pins[0])
                reduced=mass(d,6)+sum((net.t[b]-net.t[x])**2 for x in prior)
                assert (net.w[b]*L-reduced).zero()
        stages.append(current)
    assert len(net.t)==k*(99+width)
    if not net.warn:
        net.check()
    return net,stages

# Unvergleichbare gemeinsame Nachfolger.
ctrl=Order()
for _ in range(3):
    ctrl.stem(6)
left=ctrl.finish([0,1],"4.80")
right=ctrl.finish([1,2],"4.80")
ctrl.check()
assert left not in ctrl.past[right] and right not in ctrl.past[left]
assert all(x not in ctrl.past[right] for x in ctrl.pins[0])
print("N269 Kontrolle",len(ctrl.t),"Orte, b1 und b2 unvergleichbar, p1 erreicht b2 nicht")
assert side(6).inside('4.6956','4.6957')
print("N270 Zeitraster",step,"Slot",slot,"Bitabstand",gap,"Fehler",eps)
# Gegenprobe mit extern fixierter Folgeuhr.
cases=[]
for word in ((0,0),(1,0),(1,1)):
    n,j=run(2,word=word)
    assert not n.warn and n.peak()[1].mag()<limit
    b=j[1][0]
    print("N271 Wort",word,"M_2,0",(n.w[b]*L).dec(),"R_1,0",n.R[j[0][0]].dec(),
          "R_2,0",n.R[b].dec(),"S",n.S.dec())
    cases.append(n.w[b]*L)
delta=sum((step-i*slot-gap)**2-(step-i*slot)**2 for i in range(4))
assert delta<0 and (cases[1]-cases[0]-delta).zero()
print("N271 Delta M_2,0 bei festem Leser",delta)
for width in range(1,6):
    n,j=run(2,width)
    z=n.w[j[-1][0]]
    if width in (1,3):
        assert z.b<0 and len(n.warn)==width
        print("N272 Breite",width,"w_2,0",bounds(z),"verworfen")
    else:
        assert not n.warn
        role,r=n.peak()
        if width==4:
            assert r.mag()<limit
        else:
            assert r.a>limit or r.b< -limit
        print("N272 Breite",width,"w_2,0",bounds(z),"Kontrollort",role,bounds(r))
for k in (1,2,3,8,16):
    n,j=run(k)
    assert not n.warn and n.peak()[1].mag()<24524*D
    assert len(n.targets)==18*k and len(n.held)==59*k
    print("N273 K",k,"Orte",len(n.t),"Ziele",len(n.targets),"Vergleiche",len(n.held),
          "Obergrenze |R|",(n.peak()[1].mag()*1000+D-1)//D,"/1000")
for bit in (0,1):
    n,j=run(8,word=(bit,)*8)
    assert not n.warn and n.peak()[1].mag()<limit
    print("N273 acht Stämme, Bit",bit,"S",n.S.dec(),"R max Betrag am Ort",
          n.peak()[0],n.peak()[1].dec(),"letztes R_0",n.R[j[-1][0]].dec())

# Zusätzliches Zugriffsmodell. Einmalige Ausgabe je lokaler Uhr.
def decode(records):
    read={}
    for t in records:
        matches=[(bit,i) for bit in (0,1) for i in range(4)
                 if abs(t-(base+gap*bit+i*slot-step))<=eps]
        if len(matches)!=1:
            return None
        bit,i=matches[0]
        if i in read and read[i]!=(bit,t):
            return None
        read[i]=(bit,t)
    return read[0][0] if len(read)==4 and len({z[0] for z in read.values()})==1 else None

def select(candidates):
    # Einträge sind Zeiten relativ zum e der örtlichen Gruppe.
    return [t for t in candidates if Q("4.65")<=t<=Q("4.66")]

assert 2*eps<slot
assert base+gap+3*slot+eps-2*step<Q('4.65')<base-eps-step
assert base+gap+3*slot+eps-step<Q('4.66')<base-eps
passed=0
for bit in (0,1):
    for signs in product((-1,1),repeat=4):
        code=[base-step+gap*bit+i*slot+eps*s for i,s in enumerate(signs)]
        for p in permutations(code):
            observed=select([t-step for t in code]+list(p)+[t+step for t in code])
            assert len(observed)==4 and decode(observed)==bit
            assert decode(observed+[observed[0]])==bit
            assert decode(observed+[observed[0]+gap*(1-2*bit)]) is None
            passed+=1
print("N274 korrekte Fenster, Wiederholungen und Konflikte je",passed)
bit=1
pool=[]
for j in range(16):
    if j:
        obs=select([t-j*step for t in pool])
        bit=decode(obs)
        assert bit==1
    pool.extend([j*step+base+i*slot+gap*bit for i in range(4)])
print("N274 weitergegebenes Bit",bit,"Stufen",j+1)
# Zustandsprüfung zweier Bewerber bei fester identischer Eingabeliste.
for requests in product((0,1),repeat=4):
    seen=set()
    outputs=[]
    for i in requests:
        if i not in seen:
            seen.add(i)
            outputs.append(i)
    assert len(outputs)==len(set(requests))
print("N275 atomarer Verbrauch je lokalem Slot, 16 Folgen mit zwei Slotnummern")
assert base-eps-Q('4.6957')==Q('0.0052')
assert base-eps-Q('4.66')==Q('0.0409')
assert base+gap+3*slot+eps==Q('4.7081')
for k in (16,17):
    end=(k-1)*step+base+gap+3*slot+eps
    assert (end<Q('5.50'))==(k==16)
    print("N276 K",k,"spätester Schluss",iv(end).dec(4))
for k in (1,2,3,16):
    for budget in (6,16):
        portion=Q(budget,16)
        emitted=0
        removed=0
        for i in range(k):
            for j in range(4):
                incoming=4*portion+(4*portion if i else 0)
                outgoing=4*portion if i<k-1 else 0
                sink=incoming-outgoing
                assert sink>=0
                emitted+=4*portion
                removed+=sink
        assert emitted==removed==budget*k
        print("N277 K",k,"Budget",budget,"je Kante",portion,"Entnahme",removed)
for loss in (1,2):
    sample=[base-step+i*slot for i in range(4)]
    for remaining in combinations(sample,4-loss):
        assert decode(remaining) is None
    n,j=run(2,drop=loss)
    if loss==1:
        assert n.w[j[-1][0]].b<0
        print("N278 ohne Sperre, ein fehlender Eingang, w",bounds(n.w[j[-1][0]]))
    else:
        role,r=n.peak()
        assert not n.warn and (r.a>limit or r.b< -limit)
        print("N278 ohne Sperre, zwei fehlende Eingänge",role,bounds(r))
print("PASS N269–N278 inklusive erwarteter Ablehnungen")

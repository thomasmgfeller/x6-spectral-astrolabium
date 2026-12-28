# SPDX-License-Identifier: Apache-2.0
"""N319–328. The offer of two packets and access to their past are inputs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kern import I, Order, D, side, band, mass, L, A, ell

x=Q(1,64)
tau=x/4
err=Q(1,10000)
slots=(1,2,3,4)

def latest(times):
    return I(max(t.a for t in times),max(t.b for t in times))

def window(g,pins):
    # Only past information. p is the latest of the four offered inputs.
    p,=[i for i in pins if all(i==j or g.t[i].a>g.t[j].b for j in pins)]
    past=g.past[p]
    es=past.difference(*(g.past[i] for i in past))
    assert len(es)==6
    arms=set().union(*(g.past[i] for i in pins if i!=p))
    steps=[]
    for e in es:
        f,=[j for j in arms if e in g.past[j]
            and not any(e in g.past[k] for k in g.past[j])]
        steps.append(g.t[f]-g.t[e])
    assert all(z.a==z.b and z.a==steps[0].a for z in steps)
    return Q(steps[0].a,D)

def valid(g,group):
    if len(group)!=4 or len(set(group))!=4:
        return False
    past=g.past[group[0]]
    if not all(g.past[i]==past for i in group):
        return False
    ref=latest([g.t[i] for i in past])
    # Independent reads of the same underlying reference are correlated.
    for j,i in enumerate(sorted(group,key=lambda i:g.t[i].a),1):
        residual=g.t[i]-ref-j*tau
        if residual.mag()>=tau*D/2:
            return False
    return True

def run(k,E=0,first=slots,chain=False,reverse=False):
    g=Order()
    for _ in range(k):
        g.stem(6)
    assert all(window(g,p)==x for p in g.pins)
    before=g.S
    fund={i:4 for p in g.pins for i in p}
    charges=[]
    def issue(parents,rule,link=False):
        group=[]
        latest_input=latest([g.t[i] for i in parents])
        for j in rule:
            source=group[-1:] if link and group else parents
            t=latest_input+band(j*tau,E)
            b=g.add('T',t,source,late=True,bridge=True)
            group.append(b)
            if not broken:
                share=[]
                for i in source:
                    a,rem=divmod(fund[i],len(rule))
                    assert rem==0 and a>=1
                    share.append(a)
                charges.append((b,source.copy(),share))
                fund[b]=sum(share)
        return group
    broken=chain or sorted(first)!=list(slots)
    packets=[issue(p,first if i==0 else slots,chain and i==0)
             for i,p in enumerate(g.pins)]
    ok=valid(g,packets[0])
    if not broken:
        assert ok
    while len(packets)>1:
        width=len(packets)
        merged=[]
        for a,b in zip(packets[::2],packets[1::2]):
            if not broken:
                assert valid(g,a) and valid(g,b) and g.past[a[0]].isdisjoint(g.past[b[0]])
            merged.append(issue((b+a if reverse else a+b),slots if width>2 else [4]))
        packets=merged
    end,=packets[0]
    if broken:
        print('Kontrolle',first,'Kette',chain,'Leser',ok,'N',len(g.t),'S_formal',g.S.dec(6),
              'w_min',min(g.w,key=lambda z:z.a).dec(6),'w_max',max(g.w,key=lambda z:z.b).dec(6),
              'Warnungen',len(g.warn),'R_formal',g.peak()[1].dec(6))
        assert not ok
        if not g.warn:
            g.check()
        return len(g.warn),g.peak()[1].mag()<25000*D
    g.check()
    paid=Counter()
    for b,src,flows in charges:
        assert sum(flows)==fund[b]
        for i,a in zip(src,flows):
            paid[i]+=a
    assert all(paid[i]==n for i,n in fund.items() if i!=end)
    assert fund[end]==16*k and paid[end]==0
    assert len(g.t)==107*k-7 and len(g.held)==59*k and len(g.targets)==18*k
    assert g.target_ids<=g.past[end]
    assert g.peak()[1].mag()<25000*D
    h=k.bit_length()-1
    assert 2*h*E<tau
    assert (g.t[end]-side(6)-(h+1)*x).mag()<D*((h+1)*E+Q(1,10**15))
    assert g.t[end].b<Q('5.50')*D
    return g,before

def bounds(z):
    return (z.a//(10**46),-(-z.b//(10**46)))

def fingerprint(g):
    return (bounds(g.S), sorted((bounds(t),bounds(w),bounds(r)) for t,w,r in zip(g.t,g.w,g.R)))

print('Sollwerte K N R_Ort R S dS w_min w_max t_Ende Bestand')
for h in range(1,8):
    k=2**h
    g,base=run(k)
    role,z=g.peak()
    print(k,len(g.t),role,z.dec(8),g.S.dec(8),(g.S-base).dec(8),
          min(g.w,key=lambda z:z.a).dec(8),max(g.w,key=lambda z:z.b).dec(8),
          g.t[-1].dec(8),16*k)
    # Additional reduced-column check at nominal times.
    u=side(6)
    ds=[u+j*tau for j in slots]
    masses=[mass(t,6) for t in ds]
    local=sum(16-1024*(m*(1/L))**2 for m in masses)
    def col(j):
        M=A+2*sum(((4+j-i)*tau)**2 for i in slots)
        return 16-1024*(M/L)**2
    delta=k*local+(k-2)*sum(col(j) for j in slots)+col(4)
    assert (g.S-base-delta).zero()
    lone=Order()
    lone.stem(6)
    predicted=lone.R[lone.names.index('l')]+16*sum((t-ell)*m for t,m in zip(ds,masses))
    assert role=='l' and (predicted-z).zero()
    if k==2:
        for i in range(198,202):
            print('Träger',i-197,g.t[i].dec(),g.w[i].dec(),g.R[i].dec())
        print('Schluss',g.w[-1].dec(),g.R[-1].dec())
        for perm in permutations(slots):
            assert fingerprint(run(2,first=perm,reverse=True)[0])==fingerprint(g)
        print('24 Permutationen inkl. getauschter Pakete')
    g,_=run(k,err)
    print('Band',k,'ceil |R|',(g.peak()[1].mag()+D-1)//D,
          't_end x 1e6',*bounds(g.t[-1]),'S x 1e6',*bounds(g.S))
for args,result in [(dict(first=(1,2,3)),(1,True)),(dict(first=(1,2,3,4,4)),(0,False)),
                    (dict(first=(1,2,3,3)),(0,True)),(dict(chain=True),(2,True))]:
    assert run(2,**args)==result
for E in [0,err]:
    def endtime(h): return side(6)+(h+1)*(x+E)
    hmax=max(h for h in range(100) if endtime(h).b<Q('5.50')*D)
    assert endtime(hmax+1).a>Q('5.50')*D
    print('Frist',E,hmax,endtime(hmax).dec(),endtime(hmax+1).dec())
assert 38*err < tau < 40*err
# Number of perfect matchings granted by the offer.
def pairing(k):
    if k==0:
        return 1
    return (k-1)*pairing(k-2)
assert pairing(4)==3 and pairing(8)==105
print('Erste Paarung K=4,8',pairing(4),pairing(8))
print('Ohne Bezug letzte disjunkte Ebene',19)

# SPDX-License-Identifier: Apache-2.0
"""Exact child clock obstruction and necessary tests with movable arms."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

def moments(edges, mask):
    # Signed vertices ±(a+1). Positive strict cycles are impossible.
    V={i for i in range(-6,7) if i}
    arcs=[]
    for j,(a,b) in enumerate(edges):
        a+=1
        b+=1
        selected=(mask>>j)&1
        arcs.extend([(-a,b,selected),(-b,a,selected)])
        if not selected:
            arcs.extend([(a,-b,0),(b,-a,0)])
    # Difference constraints. A strict feasible pattern scales to gap >=1.
    t=dict.fromkeys(V,0)
    for _ in range(len(V)):
        old=t.copy()
        for i,j,d in arcs:
            t[j]=max(t[j],old[i]+d)
        if t==old:
            q=[t[i]-t[-i] for i in range(1,7)]
            for j,(a,b) in enumerate(edges):
                assert (q[a]+q[b]>0 if mask>>j&1 else q[a]+q[b]==0)
            return q
    return None

C=(-8,16,-9,1)
arm=(17,32,48,56)
h2=F(19,3528)
assert [sum(c*u**r for c,u in zip(C,arm)) for r in range(3)]==[0,0,-3528]
w=F(1,8)+(19+2*h2*(-3528))/4096
assert w==F(493,4096)
# Equality-only check for the prism triangle at u=64:
f=19+h2*3*(16*8**2-8*16**2)
wz=F(1,8)+f/4096
assert 0<wz<1 and 3*(16*8-8*16)==0
print("child weight",w,"prism triangle equal-time z weight",wz)
rows=Path(__file__).with_name("Arme.txt").read_text().splitlines()
all_counts=Counter()
print("class | tested | Q possible | Q and z sign not excluded | same for triples")
for nr,row in enumerate(rows,1):
    E=[tuple(map(int,p)) for p in row.split()]
    assert len(E)==9 and Counter(a for p in E for a in p)==Counter({i:3 for i in range(6)})
    if nr==8:
        assert {(0,1),(0,2),(1,2)}<=set(E)
    inv=[(5-a,5-b) for a,b in E]
    count=Counter()
    for mask in range(1,512):
        chosen=[e for i,e in enumerate(E) if mask>>i&1]
        d=Counter(a for e in chosen for a in e)
        count['tested']+=1
        # At fixed arms every child has vanishing own clock term.
        # A positive strictly later z leaves a nonzero reaction.
        assert chosen and all(2*sum(c*(v-t) for c,t in zip(C,arm))==0 for v in (63,64))
        feasible=moments(E,mask) is not None
        assert feasible==(moments(inv,mask) is not None)
        if not feasible:
            continue
        count['Q']+=1
        if set(d.values())=={3}:
            assert len(chosen)*2==3*len(d)
            continue
        count['left']+=1
        if len(chosen)==3:
            count['triples']+=1
    all_counts.update(count)
    print(nr, *(count[k] for k in ('tested','Q','left','triples')))
assert all_counts['tested']==4599
print('totals',sorted(all_counts.items()))
print('PASS necessary filters only')

# Exploratory follow-up. Representatives in the archived K3,3 use
# parts {0,4,5} and {1,2,3}; pick stars 0 and 4.
def values(e,d):
    s=56-e
    v=80+2*e-F(3,4)*d
    x=v-d
    wc=w+h2*e*(2*x-112+e)/4096
    wz=F(1,8)+(19+h2*(6*d*d-16*(v-s)**2+48*(v-56)**2-24*(v-48)**2))/4096
    return s,v,x,wc,wz,d*wz-e*wc

assert F(1,8)+(19-h2*(16*27**2+24*34**2))/4096>F(7,100)
assert F(1,8)+(19+h2*(24+48*26**2))/4096<F(18,100)
assert 0<w<w+h2*53/4096<F(13,100)
parts={0,4,5}
assert all((a in parts)!=(b in parts) for a,b in E)
chosen={25+j for j,pair in enumerate(E) if {0,4}.intersection(pair)}
assert len(chosen)==6
past=[set()]
for a in range(6):
    for j in range(4):
        past.append({0}|set(range(1+4*a,1+4*a+j)))
for pair in E:
    past.append({0}|{1+4*a+j for a in pair for j in range(4)})
past.append(chosen.union(*(past[j] for j in chosen)))
def full(e,d):
    s,v,x,wc,wnew,R=values(e,d)
    t=[0]+[t for a in range(6) for t in (17,32,48,s if a in (0,4) else 56)]
    t.extend(x if j in chosen else 64 for j in range(25,34))
    t.append(v)
    J=[F(0)]*35
    H=[]
    for j,S in enumerate(past):
        c={i:(1,-9,16,-8,0)[min(4,sum(i in past[k] for k in S))] for i in S}
        f=19+h2*sum(c[i]*(t[j]-t[i])**2 for i in S)
        weight=F(1,8) if j<25 else wc if j in chosen else wnew if j==34 else w
        H.append(-F(f,2)+(2048*(weight-F(1,8)) if j>=25 else 0))
        for i in S:
            a=weight*c[i]*(t[j]-t[i])
            J[j]-=a
            J[i]+=a
    assert all(h==0 for h in H[25:])
    assert all(J[j]==(R if j in chosen else 0) for j in range(25,35))
    assert sum(J[:25])==-6*R
    return J[:25],H[:25]
# Polynomials of degree at most 3 in each variable
for eps in (F(0),F(1,4),F(1,2),F(1)):
    for gap in (F(0),F(1,4),F(1,2),F(1)):
        full(eps,gap)
lo,hi=F(0),F(2)
assert values(1,lo)[-1]<0<values(1,hi)[-1]
for _ in range(48):
    mid=(lo+hi)/2
    if values(1,mid)[-1]<0:
        lo=mid
    else:
        hi=mid
assert values(1,lo)[-1]<0<values(1,hi)[-1]
print("gap bracket",lo,hi)
print("boundary gradients at lower bracket endpoint (not the exact root)")
J,H=full(1,lo)
for name,vec in [('J/h',J),('weight',H)]:
    print(name,'root',vec[0])
    for a in range(6):
        print(a,*vec[1+4*a:5+4*a])
print("PASS altered boundary | 16 polynomial checks | strict root bracket")

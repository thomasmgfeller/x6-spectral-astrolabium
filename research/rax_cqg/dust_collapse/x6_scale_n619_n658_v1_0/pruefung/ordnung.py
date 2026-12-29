# SPDX-License-Identifier: Apache-2.0
"""N629–638. Directly reading the first contact. No random inputs."""
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0, str(Path(__file__).resolve().parent))
from kern import A, B, C, D, L, Order, ell, iv, q, r, root, v

if not __debug__:
    raise SystemExit('Remove -O and -OO')

star = (r-9*q+32*ell-16*v)*F(1, 8)
M = A+2*B(star)
assert M.inside(43,44)

def poly(j,i):
    a = 8*j+15*i-17
    b = -18*(star-r)+32*(ell-q)+i*((star-q)-18*(star-ell)+32*(star-v))
    c = A-18*(star-r)**2+32*(star-q)**2-32*(star-ell)**2+j*B(star)
    c += i*((star-q)**2-18*(star-ell)**2+32*(star-v)**2)
    return a,b,c

def base():
    g = Order()
    g.stem(6)
    g.stem(6)
    g.check()
    assert g.pins == [[98,83,90,97],[197,182,189,196]]
    assert len(g.held)==118 and len(g.targets)==36
    return g

# Check every parent set by directly counting all intermediate events.
g = base()
g.add('X',star,[83,182],bridge=True)
g.check()
assert g.R[198].zero()
modes = Counter()
for choices in product(('','r','q'),repeat=4):
    parents = {198}|{p-(s=='q') for s,p in zip(choices,[90,97,189,196]) if s}
    past = set.union(parents,*(g.past[p] for p in parents))
    k = Counter(z for p in past for z in g.past[p])
    weights = {z:C[k[z]] for z in past if k[z]<4}
    assert not set(weights).intersection(g.held+g.targets+[98,197])
    j,i = choices.count('r'),choices.count('q')
    modes[j,i]+=1
    a,b,c=poly(j,i)
    assert sum(weights.values())==a
    for e,res in [(1,b),(2,c-A)]:
        terms = [w*(star-g.t[z]) for z,w in weights.items()] if e==1 else [
            w*(star-g.t[z])**2 for z,w in weights.items()]
        assert (sum(terms)-res).zero()
assert sum(modes.values())==81
cases=[]
for (j,i),n in sorted(modes.items()):
    a,b,c=poly(j,i)
    row = dict(r=j,q=i,n=n,a=a,b=b.dec(),c=c.dec())
    if i==0:
        assert c.inside(1,53) and b.b<0
        if j>=3:
            minimum = c-b**2*F(1,a)
            assert a>1 and minimum.b<0
            row['min_at_star']=minimum.dec()
        else:
            assert a<0
    elif (j,i)==(0,1):
        assert a==-2 and b.inside(14,15)
    else:
        assert b.a>0 and a>1
    cases.append(row)

a,b,c=poly(0,1)

def gap(h):
    return (b-3*h)*F(1,2)

def balance(h):
    d=gap(h)
    m=c+2*b*h-3*h**2+2*d**2
    return m*d-16*(M+16*h**2)*h

sol = root(lambda h:-balance(h),1,2,17)
assert sol.inside('1.14404','1.14406')

def run(kind,h,dt):
    g=base()
    old=g.R.copy()
    X=star+h
    g.add('X',X,[83,182],bridge=True)
    g.check()
    assert (g.R[198]+16*h*(M+16*h**2)).zero()
    assert g.peak()[1].mag()<25000*D
    prefix=g.R[198]
    if kind=='disjoint':
        parents=[90,189]
    elif kind=='same':
        parents=[83,182]
    elif kind=='q':
        parents=[198,89]
    else:
        parents=[198,90,97,189,196]
    Y=X+dt
    g.add('Y',Y,parents,bridge=True)
    g.check()
    assert all(g.R[k] is old[k] for k in g.held+g.targets+[98,197])
    changes=[[k,g.names[k],old[k].dec(),g.R[k].dec()] for k in range(198)
             if old[k] is not g.R[k]]
    mx,my = (z*L for z in g.w[-2:])
    rx,ry = g.R[-2:]
    if 198 in parents:
        a,b,c=poly(0,1) if kind=='q' else poly(4,0)
        assert (my-c-2*b*(Y-star)-(a-1)*(Y-star)**2-dt**2).zero()
        assert (rx-prefix-my*dt).zero()
        assert (ry+my*(b+(a-1)*h+a*dt)).zero()
        assert (my*dt).a>0
        if kind=='q':
            assert ry.zero() and ry.mag()<D//10**10
            assert (rx.zero() and rx.mag()<D//10**10) if h.a else rx.a>0
            assert g.peak()[1].a>25000*D and len(changes)==17
        else:
            assert g.peak()[1].mag()<25000*D and rx.a>0 and ry.a>0
    else:
        assert 198 not in g.past[199] and rx.zero() and ry.zero()
        assert g.peak()[1].mag()<25000*D
        assert len(changes)==(12 if kind=='same' else 24)
    return dict(parents=parents,x=X.dec(),y=Y.dec(),mx=mx.dec(),my=my.dec(),
                prefix_Rx=prefix.dec(),Rx=rx.dec(),Ry=ry.dec(),peak=g.peak()[1].dec(),
                peak_name=g.peak()[0],changes=changes)

if __name__=='__main__':
    zero=iv(0)
    reports={k:run(k,zero,zero) for k in ['same','disjoint']}
    reports['q_fixed']=run('q',zero,gap(zero))
    reports['q_joint']=run('q',sol,gap(sol))
    for d in ['0.009','0.010','0.011']:
        reports['held_'+d]=run('read',zero,iv(d))
    print(json.dumps(dict(cases=cases,checks=reports),sort_keys=True,indent=2))

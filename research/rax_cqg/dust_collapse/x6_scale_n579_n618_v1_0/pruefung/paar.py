# SPDX-License-Identifier: Apache-2.0
"""Interval checks of the two-event obstruction and a partial solution."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from kern import A, C, D, I, L, Order, Q, iv, root, side

roots = json.loads((here/'gegenprobe.json').read_text())['roots']
P = side(6)

class Base(Order):
    def add(self,name,t,*args,**kw):
        return super().add(name,Q(5,2) if name=='r' else t,*args,**kw)
    def __init__(self,j,i,b,omit):
        super().__init__()
        for _ in range(2):
            self.stem(6)
        self.ps = {98,197}
        self.rs = [r for x in self.pins for r in x[1:]]
        assert self.pins == [[98,83,90,97],[197,182,189,196]]
        def val(key):
            l,h = map(Q,roots[f'2,{j},0'][key])
            return I(iv(l).a,iv(h).b)
        X = self.add('X',val('x'),[self.rs[i],self.rs[b]])
        Y = self.add('Y',val('y'),[X]+[r for a,r in enumerate(self.rs) if a not in (i,b,omit)])
        self.check()
        assert (X,Y)==(198,199) and self.peak()[1].mag()<25000*D
        assert all(self.R[t].zero() and self.R[t].mag()<D//10**10 for t in (X,Y))
        assert all(self.R[t].inside(-5658,-5657) for t in self.ps)
        assert all(t.b<P.a for k,t in enumerate(self.t) if k not in self.ps)
        self.pool = sorted(self.ps | set(self.rs) | {X,Y})
        self.future = [sum(1<<k for k,u in enumerate(self.past) if i in u) for i in range(200)]
        assert all(not self.future[p] for p in self.ps)
    def active(self,U):
        H = set(U).union(*(self.past[k] for k in U))
        mask = sum(1<<k for k in H)
        return H,{i:C[n] for i in H if (n:=(self.future[i]&mask).bit_count())<4}

@lru_cache(None)
def coeff(data):
    c,b,a = iv(A),iv(0),0
    for z,l,h in data:
        s = P-I(l,h)
        c,b,a = c+z*s**2,b+z*s,a+z
    return c,b,a

def polynomial(g,active):
    return coeff(tuple(sorted((z,g.t[i].a,g.t[i].b) for i,z in active.items())))

def census():
    types,extensions = Counter(),Counter()
    for i,b in product(range(3),range(3,6)):
        for omit in [None]+[k for k in range(6) if k not in (i,b)]:
            j = 4 if omit is None else 3
            g = Base(j,i,b,omit)
            sets = [set(u) for k in range(11) for u in combinations(g.pool,k)
                    if not any(g.past[t].intersection(u) for t in u)]
            for U in sets:
                if not U & g.ps:
                    continue
                H,active = g.active(U)
                assert not set(g.held).intersection(active)
                E = g.target_ids.intersection(active)
                if E:
                    assert all(g.names[k]=='e' and g.t[k].a==g.t[k].b==0 and active[k]==-9 for k in E)
                    label = 'target'
                else:
                    c,s,a = polynomial(g,active)
                    if c.b<0 and s.b<0 and a<0:
                        label = 'mass'
                    elif s.b<0 and a==0:
                        label = 'slope'
                    else:
                        assert s.a>0 and a>=8
                        label = 'rising'
                types[label]+=1
                extensions[label]+=sum(H.isdisjoint(V) for V in sets)
    assert types==dict(target=9702,mass=171,slope=90,rising=1080)
    return dict(first=types,both=extensions,total=sum(extensions.values()))

def witness():
    g=Base(3,0,3,2)
    before=list(g.R)
    U=[98,197,198,90,97,189,196]
    H,one=g.active(U)
    c,b,a=polynomial(g,one)
    # For z2, count z1 as intermediate for every member of H.
    T=H | g.past[199] | {199}
    two={i:C[k] for i in T if (k:=sum(i in g.past[l] for l in T)+int(i in H))<4}
    h,k,n=polynomial(g,two)
    assert (a,n)==(17,-2)
    def m1(d): return c+2*b*d+a*d**2
    def m2(d): return h+d**2+(k-d)**2
    def f(d): return m1(d)*(b+a*d)-m2(d)*(k-2*d)
    d=root(f,0,'0.1',13)
    e=k-d
    z=g.add('z1',P+d,U)
    w=g.add('z2',P+e,[z,199])
    g.check()
    assert all(g.R[t] is before[t] for t in g.targets+g.held)
    assert g.peak()[1].mag()<25000*D
    assert all(g.R[t].zero() and g.R[t].mag()<D//10**6 for t in (z,w))
    assert (g.w[z]*L-m1(d)).zero() and (g.w[w]*L-m2(d)).zero()
    for p in g.ps:
        assert (g.R[p]-before[p]-m1(d)*d+9*m2(d)*e).zero()
        assert g.R[p].b<before[p].a
    rows=[]
    for i,u in enumerate(before):
        if g.R[i] is not u:
            assert not (g.R[i]-u).zero()
            rows.append([i,g.names[i],u.dec(6),g.R[i].dec(6)])
    return dict(changed=rows,first=[c.dec(),b.dec(),a],second=[h.dec(),k.dec(),n],
                offsets=[d.dec(),e.dec()],times=[g.t[t].dec() for t in (z,w)],
                endpoint_F=[f(iv(0)).dec(),f(iv('0.1')).dec()],
                masses=[(g.w[t]*L).dec() for t in (z,w)],peak=g.peak()[1].dec(),
                Rp=g.R[98].dec(6),Rx=g.R[198].dec(6),Ry=g.R[199].dec(6))

if __name__=='__main__':
    print(json.dumps(dict(witness=witness(),census=census()),sort_keys=True,indent=2))

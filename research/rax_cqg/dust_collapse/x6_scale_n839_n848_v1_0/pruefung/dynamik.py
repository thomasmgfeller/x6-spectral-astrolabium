#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""N846–847. Auswahlsymmetrien und bedingte Hilfsmechanik nach dem Anbau."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import copy
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dreier as d
import kern as k


def stabilizers(m):
    for row, col, transpose in product(range(2), repeat=3):
        def move(cell):
            i,j=cell
            i=1-i if row and i<2 else i
            j=7-j if col and j<5 else j
            return (j-3,i+3) if transpose else (i,j)
        g={e:move(e) for e in set(m)}
        if sorted(g[e] for e in m)==list(m):
            yield transpose,g


def selection():
    counts=Counter()
    audit={}
    for m in sorted(d.tables()):
        key=''.join(str(m.count(e)) for e in d.pairs)
        groups=list(stabilizers(m))
        n=[0]*4
        for sel in combinations(range(9),3):
            edges=[m[i] for i in sel]
            if any(i in e for i in d.extra for e in edges):
                continue
            # Invariant unter allen Permutationen in jeder einzelnen Zelle.
            if any(edges.count(e)!=m.count(e) for e in edges):
                continue
            n[0]+=1
            if len(set(edges))==1:
                continue
            n[1]+=1
            if any(sorted(g[e] for e in edges)!=edges for swap,g in groups if not swap):
                continue
            n[2]+=1
            if all(sorted(g[e] for e in edges)==edges for _,g in groups):
                n[3]+=1
        audit[key]=n
        for i,v in enumerate(n):
            counts[i]+=int(v>0)
    assert len(audit)==55 and audit["300030003"]==[2,0,0,0]
    return dict(fields=["whole_applicable","whole_solved","also_branch_invariant",
                         "also_side_invariant"], matrices=audit,
                nonempty=[counts[i] for i in range(4)])


def build(m,sel,h,D=None,weight_bound=None):
    o=copy.copy(d.template)
    for name in ("t","past","R","names","w","warn"):
        setattr(o,name,getattr(d.template,name).copy())
    p=[j for stem in o.pins for j in stem[1:]]
    for i,(l,r) in enumerate(m):
        o.add("X",d.T+h if i in sel else d.T,[p[l],p[r]],late=True,bridge=True)
    parents=[198+i for i in sel]+[p[i] for i in d.extra]
    if weight_bound is not None:
        # Für die gesamte Bahn nur die Z-Kräfte mit enger Gewichtsschranke
        # ergänzen. Die ungekürzte Spaltensumme wäre zu breit.
        assert weight_bound.inside(0,1)
        tz=d.T+D
        assert all(o.t[i].b<tz.a for i in parents)
        anc=set(parents).union(*(o.past[i] for i in parents))
        cnt=Counter(i for j in anc for i in o.past[j])
        o.R.append(k.iv(0))
        o.names.append("Z")
        for i in anc:
            if cnt[i]<4:
                assert i not in o.old_ids and i not in o.target_ids
                flow=k.L*weight_bound*k.C[cnt[i]]*(tz-o.t[i])
                o.R[i]+=flow
                o.R[-1]-=flow
    elif D is not None:
        o.add("Z",d.T+D,parents,late=True,bridge=True)
    o.check()
    assert all(o.R[i] is d.template.R[i] for i in [98,197])
    assert o.peak()[1].mag()<25000*k.D
    return o


def mechanical(ns):
    a,b,c=d.polynomial(ns)
    D0=-b*Q(1,a)
    m0=c-b*b*Q(1,a)
    _,(h,tz,wz)=d.solve(ns)
    # K >= 0, h >= 0, 24 M h² <= 3 m0 D0 h.
    H=Q(1,25) if a==17 else Q(7,100)
    radius=Q(1,12) if a==17 else Q(1,5)
    assert (8*d.M*H-m0*D0).a>0
    assert (a*radius**2-6*D0*H).a>0
    W=k.I(0,k.iv(H).b)
    U=D0+3*W*Q(1,a)+k.band(0,radius)
    assert (U-W).a>0 and (m0-6*D0*H).a>0
    bound=k.I((m0-6*D0*H).a,m0.b)*(1/k.L)
    return D0,m0,h,tz-d.T,wz,W,U,bound


def run():
    result={"selection":selection(),"mechanics":{}}
    for shared,ns in enumerate(((1,1,2,2,0,0),(1,2,3,0,0))):
        D0,m0,h,D,wz,W,U,bound=mechanical(ns)
        # N844 ohne Messfehler entlang der eingeschlossenen Hilfsbahn.
        if shared==0:
            assert (d.T+U).inside(2,"3.3") and bound.inside("0.055",1)
        else:
            assert (d.T+U).inside("3.3",4) and bound.inside(0,"0.055")
        rx=m0*D0
        assert rx.a>0
        # S_208 - S_207 and work of the normalized reaction field.
        ds0=16-1024*(m0*(1/k.L))**2
        ds=16-1024*wz**2-3072*((d.M+16*h*h)**2-d.M**2)*(1/k.L**2)
        gain=(ds-ds0)*(k.L**2/4096)
        assert gain.a>0
        n=peak=0
        for m in d.tables():
            base=build(m,(),k.iv(0))
            assert all(r.zero() for r in base.R[198:])
            for sel in combinations(range(9),3):
                mult=Counter(i for j in sel for i in m[j])
                if any(mult[i] for i in d.extra) or tuple(sorted(mult.values()))!=ns[:-2]:
                    continue
                start=build(m,sel,k.iv(0),D0)
                end=build(m,sel,h,D)
                box=build(m,sel,W,U,bound)
                peak=max(peak,box.peak()[1].mag())
                assert (start.S-base.S-ds0).zero() and (end.S-base.S-ds).zero()
                for i in range(9):
                    assert (start.R[198+i]-(rx if i in sel else 0)).zero()
                assert start.R[-1].zero() and all(r.zero() for r in end.R[198:])
                assert (sum(start.R[:198])+3*rx).zero() and sum(end.R[:198]).zero()
                n+=1
        assert n==[232,48][shared]
        result["mechanics"][str(shared)]=dict(cases=n,delta_S_start=ds0.dec(9),
            delta_S_rest=ds.dec(9),energy_to_remove=gain.dec(9),
            delta_potential_add=(-ds0*(k.L**2/4096)).dec(9),
            R_X_start=rx.dec(9),t_Z_start=(d.T+D0).dec(9),
            support_sum_start=(3*rx).dec(9),load_upper=(peak+k.D-1)//k.D,
            h_upper=str(Q(W.b,k.D)),D_enclosure_1e52=[U.a,U.b])
    return result


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))

# SPDX-License-Identifier: Apache-2.0
"""N876. Two coupled stages. Rational whole-box bounds, no time samples."""
import json
from itertools import product, combinations, permutations
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gegen import I, Q, graph, A, L, T, C, out_bounds


def whole(edges):
    parents,cones,start,cols=graph(edges)
    for j in range(212,216):
        p=(211,) if j!=215 else (212,213,214)
        parents.append(p)
        start.append(T+Q('.58' if j!=215 else '.60'))
        ancestors=set().union(*(cones[k] for k in p))
        cones.append(ancestors|{j})
        counts={i:sum(i in cones[k] for k in ancestors)-1 for i in ancestors}
        cols.append([(i,C[n]) for i,n in counts.items() if n<4])
        assert counts[207]>=4
    assert sorted(cols[211])==[(207,-8),(208,1),(209,1),(210,1)]
    for k in range(212,215):
        assert sorted(cols[k])==[(208,-9),(209,-9),(210,-9),(211,1)]
    assert sorted(cols[215])==[(211,-8),(212,1),(213,1),(214,1)]
    radii=([0]*198+[Q('.025')]*9+[Q('.015')]+[Q('.007')]*3+
           [Q('.004')]+[Q('.0002')]*3+[Q('.002')])
    splits=(208,209,210,212,213,214)
    dr=Q('.0001')
    dx=[I(-r,r) for r in radii]
    t=[a+b for a,b in zip(start,dx)]
    loads=[I(0) for _ in t]
    slides={}
    weights=[]
    def mag(x): return max(abs(x.l),abs(x.u))
    for j,col in enumerate(cols):
        assert all(t[i].u<t[j].l for i in parents[j])
        if j>=198:
            assert all(i>=198 or 77<=i%99<98 for i,_ in col)
        def column(d):
            b=start[j]+d
            raw=sum((c*(start[j]-start[i]) for i,c in col),I(0))
            m=A+sum(c*(start[j]-start[i])**2 for i,c in col)
            a=sum(c for i,c in col)
            m+=2*raw*d+a*d**2
            slope=raw+a*d
            for i,c in col:
                if i>=198:
                    m+=c*(dx[i]**2-2*(b-start[i])*dx[i])
                    slope-=c*dx[i]
            if j<198 and j%99<4:
                m=I(L/8)
            assert 0<m.l and m.u<L
            weights.append(m*(1/L))
            if j>=211:
                assert 68<m.l and m.u<69 and mag(slope)<2
                assert all(mag(b-t[i])<Q('.1') for i,c in col)
            return b,m,slope
        b,m,s=column(dx[j])
        if j in splits:
            assert dr<=radii[j]
            b,m,s=column(I(-dr,dr))
            slides[j]=-m*s
        else:
            loads[j]+=-m*s
        for i,c in col:
            loads[i]+=m*c*(b-t[i])
        if j==197:
            held=loads.copy()
    for i in range(198):
        if i%99<77 or i%99==98:
            assert loads[i] is held[i]
        if 59<=i%99<77:
            loads[i].near0()
    h=Q('.01')
    for j in range(198,216):
        assert mag(loads[j])*h*h/2<radii[j],(j,float(mag(loads[j])))
    for j,s in slides.items():
        assert mag(s)*h*h/2000<dr
        assert mag(s)+mag(loads[j])<25000
    peak=max(map(mag,loads+list(slides.values())))
    assert peak<25000
    result={}
    for key in ('C','0','-50','50','100'):
        az=loads[207] if key=='C' else I(2*int(key))
        if key!='C':
            assert mag(az-loads[207])<25000
            assert mag(az)*h*h/2<radii[207]
        if key=='0':
            result[key]={'W':[0,0],'Y':[0,0]}
            continue
        assert az.l>0 or az.u<0
        a=min(abs(az.l),abs(az.u))
        assert a*Q('.005')**2/2>Q('.0005')
        result[key]=compare(a,mag(az),az.l>0)
    return dict(signals=result,peak=out_bounds(I(peak))[1],
                weight=out_bounds(I(min(w.l for w in weights),max(w.u for w in weights))),
                loads={str(i):out_bounds(loads[i]) for i in (207,208,211,212,215)},
                sliders={str(i):out_bounds(slides[i]) for i in (208,212)})


def compare(a,b,positive):
    # The complete response vector is O(t^4); the terminal pair is O(t^6).
    H,h=Q('.01'),Q('.005')
    D=4500
    assert 28*2*69+12*2<D and 28*(2*69+12*Q('.1'))<D
    assert 11*2*69+12*2+11*(2*69+12*Q('.1'))<D
    assert 4*Q('.1')*28<12
    n,N=540,560
    assert n<8*68-16*Q('.1')*2 and 8*69+16*Q('.1')*2<N
    q=D*H**2/2
    assert q<1
    wh=N*b/24/(1-q)
    wl=n*a/24-D*wh*H**2/30
    yh=N*wh/30/(1-q)
    yl=n*wl/30-D*yh*H**2/56
    assert wl*h**4>Q('4e-7') and 0<yl<yh and yh*H**6<Q('2e-7')
    w=I(wl*h**4,wh*H**4)
    y=I(yl*h**6,yh*H**6)
    return dict(W=out_bounds(-w if positive else w),
                Y=out_bounds(y if positive else -y))


def run():
    if not __debug__: raise SystemExit('Run without -O')
    cells=list(product(range(3),range(3,6)))
    mats={tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
          for rounds in product(permutations(range(3)),repeat=3)}
    results,profiles,counts={},{},Counter()
    for m in sorted(mats):
        edges=[e for e,n in zip(cells,m) for _ in range(n)]
        for ids in combinations(range(9),3):
            selected=[edges[i] for i in ids]
            degree=Counter(i for e in selected for i in e)
            if degree[2] or degree[5]: continue
            key=tuple(degree[i] for i in range(6))
            if key not in results:
                results[key]=whole(selected+[e for i,e in enumerate(edges) if i not in ids])
            s=str(len(set.intersection(*map(set,selected))))
            counts[s]+=1
            row=results[key]
            assert profiles.setdefault(s,row)==row
            y=row['signals']['C']['Y']
            assert y[1]<0 if s=='0' else y[0]>0
    assert len(mats)==55 and len(results)==16
    assert counts=={'0':232,'1':48,'2':16}
    return dict(matrices=len(mats),signatures=len(results),counts=dict(counts),
                unit='1e-10',profiles=profiles)


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))

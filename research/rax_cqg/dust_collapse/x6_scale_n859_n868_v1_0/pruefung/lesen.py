# SPDX-License-Identifier: Apache-2.0
"""N864–865. The reader accepts a W increment and a common time only.
The stress test adapts the full graph box in gegen.solve.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gegen import Q, I, A, L, graph, out_bounds, combinations, Counter
from referenz import reference
import json


def read(increment, time):
    e=Q(increment)-reference(time)
    if abs(e)<=Q("2e-7"):
        return None
    return e<0


def stress(edges):
    parents,cones,t0,cols=graph(edges)
    assert sum(len(c)-1 for c in cones[:207])==4282
    assert sorted(i for i,c in cols[207] if i>=198)==[198,199,200]
    assert set(i for i,c in cols[207] if c==1)==set(parents[207])
    assert sorted(cols[211])==[(207,-8),(208,1),(209,1),(210,1)]
    assert cols[208]==cols[209]==cols[210]
    # Independent displacements. The three U clocks are fixed.
    sizes=[Q(0)]*198+[Q(1,40)]*9+[Q(3,200)]+[Q('1e-7')]*3+[Q(1,500)]
    shift=[I(-r,r) for r in sizes]
    times=[t+v for t,v in zip(t0,shift)]
    incoming=[I(0) for _ in times]
    outgoing=[I(0) for _ in times]
    for j,col in enumerate(cols):
        assert all(times[i].u<times[j].l for i in parents[j])
        if j>=198:
            assert all(i>=198 or 77<=i%99<98 for i,_ in col)
        start=A+sum(c*(t0[j]-t0[i])**2 for i,c in col)
        slope=sum((c*(t0[j]-t0[i]) for i,c in col),I(0))
        m=start
        if j<198 and j%99<4:
            m=I(L/8)
        if j>=198:
            # Exact expansion of one column in its own displacement.
            a=sum(c for _,c in col)
            m+=2*slope*shift[j]+a*shift[j]**2
            slope+=a*shift[j]
            for i,c in col:
                if i>=198:
                    # Corrections for moving parents.
                    m+=c*(shift[i]**2-2*(times[j]-t0[i])*shift[i])
                    slope-=c*shift[i]
            exact_mass=m
            m+=L*I('-1e-6','1e-6')
        assert 0<m.l and m.u<L
        incoming[j]=-m*slope
        for i,c in col:
            outgoing[i]+=m*c*(times[j]-times[i])
        if j==197:
            held=outgoing.copy()
    force=[x+y for x,y in zip(incoming,outgoing)]
    for j in range(198):
        if j%99<77 or j%99==98:
            assert outgoing[j] is held[j]
        if 59<=j%99<77:
            force[j].near0()
    assert sum(force).l<=0<=sum(force).u
    peak=max(max(abs(v.l),abs(v.u)) for v in force)
    assert peak<25000
    # First-exit inequalities for C with independent preparation errors.
    l,h=Q(1,200),Q(1,100)
    def mag(v): return max(-v.l,v.u)
    for j in list(range(198,208))+[211]:
        drift=Q("1e-7")+Q("1e-6")*h if j==211 else Q("1e-6")+Q("1e-5")*h
        assert drift+mag(force[j])*h**2/2 < sizes[j], (j,float(mag(force[j])))
    assert mag(force[-1])*h < Q(1,2)
    # W has no successors. m and slope are from its last column.
    gap=times[-1]-times[207]
    m=exact_mass
    P=5*m-2*slope**2
    N=8*m+16*gap*slope  # negative of partial R_W / partial t_Z
    assert P.l>0 and N.l>0 and P.u*h*h<2
    for u in range(208,211):
        assert mag(m+2*(times[-1]-times[u])*slope)<70
    extra=(P.u*Q('1e-7')+N.u*(Q('1e-6')+Q('1e-5')*h)
           +3*70*Q('1e-7')+L*Q('1e-6')*mag(slope))
    error=(Q('1e-6')*h+extra*h*h/2)/(1-P.u*h*h/2)
    assert error<Q('7e-8')
    z=force[207]
    assert z.l>0 or z.u<0
    amin=min(abs(z.l),abs(z.u))
    low=amin*N.l*l**4/24-error
    assert low>Q('4e-7')
    assert amin*l*l/2-Q('1e-6')-Q('1e-5')*h>Q('0.0005')
    return dict(yes=z.l>0,abs_signal_lower=out_bounds(I(low))[0],
                nuisance_upper=out_bounds(I(error))[1],
                peak_upper=out_bounds(I(peak))[1],RZ=out_bounds(z))


def run(a):
    if not __debug__: raise SystemExit('Run without -O')
    limit=Q('2e-7')
    end=Q('0.01')
    for v in (-limit,limit,0):
        assert read(reference(end)+v,end) is None
    for k,p in enumerate(a['profiles']):
        for mode in ('C','0','50','100','-50'):
            expected=(k>0) if mode=='C' else (None if mode=='0' else int(mode)>0)
            for bound in p[mode]['window'][-1]:
                for error in (-limit,limit):
                    assert read(reference(end)+Q(bound)+error,end) is expected
    signatures={}
    counts=Counter()
    for key,row in sorted(a['matrices'].items()):
        edges=[(j//3,3+j%3) for j,n in enumerate(key) for _ in range(int(n))]
        for triple,label in zip(combinations(range(9),3),row,strict=True):
            if label=='-': continue
            parts=[edges[i] for i in triple]
            d=Counter(u for e in parts for u in e)
            sig=''.join(str(d[i]) for i in range(6))
            if sig not in signatures:
                signatures[sig]=stress(parts+[e for j,e in enumerate(edges) if j not in triple])
            assert signatures[sig]['yes']==(int(label)>0)
            counts[label]+=1
    assert len(signatures)==16 and counts==a['counts']
    return dict(bound_unit='1e-10',stress=signatures,counts=dict(counts))


if __name__=='__main__':
    print(json.dumps(run(json.loads(Path(__file__).with_name('kanal.json').read_bytes())),
                     indent=2,sort_keys=True))

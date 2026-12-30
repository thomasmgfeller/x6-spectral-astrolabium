# SPDX-License-Identifier: Apache-2.0
"""N892 independent integral bounds. Rational arithmetic from kontrolle.py."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kontrolle import (Q,I,H,h,mag,band,A,L,graph,C,T,propagate,clean,lower,strict)
from itertools import combinations, permutations, product
from collections import Counter
import json


eps,eta=Q("1e-6"),Q("1e-5")
E=eps+H*eta
D=Q("0.00000122")
rad=[Q(v) for v in (".002",".007",".0001",".012",".00025")]
PW,PY,CC,OM=Q(29),Q(340),Q(".003"),Q(1)
a0=CC+eta
a=a0+PW*H
b=a0+PY*H
om=10+OM


def pair(x):
    return [x.l*10**13//1,-((-x.u)*10**13//1)]


def terminal(z,dx):
    # Each I bounds all members of its triple, without assuming equality.
    w,u,s,y,r=dx
    W=Q('.02')+w-u
    Z=Q('.05')+w-z
    S=Q('.03')+s-w
    U=Q('.05')+s-u
    Y=Q('.02')+y-r
    R=Q('.05')+y-w
    mw=A+3*W**2-8*Z**2
    ms=A+S**2-27*U**2
    my=A+3*Y**2-8*R**2
    fw=3*W-8*Z
    fs=S-27*U
    fy=3*Y-8*R
    reactions=[-mw*fw+3*ms*S-8*my*R,mw*W-27*ms*U,
               -ms*fs*Q(1,1000),-my*fy,my*Y,-8*mw*Z]
    return reactions,[mw,ms,my],(W,Z,S,U,Y,R,fw,fs,fy)


def nominal_check():
    # Nominal auxiliary path with prescribed acceleration |z''|≤210.
    z=Q(210)*H**2/2
    assert z<Q(".015")
    f,_,_=terminal(band(0,z),[band(0,x) for x in rad])
    assert strict(I(-105,-77),f[1]) and mag(f[2])<1 and mag(f[4])<Q("2.5")
    alpha=PW+H*27
    beta=310+H*27
    assert mag(f[0])+H*alpha/2<PW
    assert mag(f[3])+H*160*alpha*Q("10.55")/2<310
    assert alpha*(1+160*Q("10.55"))/2000<27
    assert 160*alpha*beta/3<550000
    assert (PW*H**2/2)<rad[0]
    assert mag(f[3])*H**2/2+160*alpha*Q("10.55")*H**3/6<rad[3]
    assert all(mag(f[i])*H**2/2<rad[i] for i in [1,2,4])


def proof_box():
    t=H
    loads,weights,_=terminal(band(0,D),[band(0,x) for x in rad])
    net=loads[-1]-loads[-1]
    assert E+mag(net)*t*t/2000<D
    assert all(0<m.l<m.u<L for m in weights)
    assert D+rad[1]<Q('.03') and rad[1]+rad[0]<Q('.02')
    assert rad[0]+rad[2]<Q('.03') and rad[0]+rad[4]<Q('.03') and rad[4]+rad[3]<Q('.02')
    # One common cap for both arms, including the signal graph.
    maxw,maxy=terminal_caps()
    for i,v in enumerate(loads[:5]):
        disp=E+mag(v)*t*t/2
        if i==0:
            assert mag(v)<=maxw
            disp+=t*t*(a0/2+PW*t/6)
        if i==3:
            assert mag(v)<=maxy
            disp+=160*om*t*t*(a0/2+PW*t/6)
        assert disp<rad[i],(i,disp)
    half=a0+PW*t/2
    assert maxw+half<PW and maxy+160*om*half<PY
    assert eta+t*(1+160*om)*half/1000<CC
    assert eta+160*t*(a0*a0+a0*(PW+PY)*t/2+PW*PY*t*t/3)<OM
    assert eps+t*a*a<1
    extra=max(a*(1+160*om),160*a*b,maxw+a,maxy+160*a*om)
    peak=max(extra,1000*mag(loads[2]),mag(net),*map(mag,loads))
    assert peak<25000
    return dict(drive_peak=pair(I(peak)),centre_force=pair(net),
                arm_force=pair(loads[-1]),weights=[pair(m*(1/L)) for m in weights])


def terminal_caps():
    return Q('28.6'),Q(50)



N=64

def deviations(ref=False,witness=False):
    # Perturbed minus initially nominal arm with matched applied acceleration.
    z=band(0,D if ref else Q(".015"))
    _,m,(W,Z,S,U,Y,R,fw,fs,fy)=terminal(z,[band(0,x) for x in rad])
    mw,ms,my=m
    if witness:
        init=[I(0)]*5
        state=[I(0)]*5+list(map(I,[eta,0,0,0,0,-eta,0]))
        dz=I(0)
    else:
        init=[band(0,eps)]*5
        state=[I(0)]*5+[band(0,eta)]*7
        dz=band(0,D if ref else E)
    def image(box,t,step):
        w,u,s,y,r=[v+i for v,i in zip(box,init)]
        p,q,c,o=box[5],box[8],box[10],box[11]
        dW,dZ,dS,dU,dY,dR=w-u,w-dz,s-w,s-u,y-r,y-w
        dmw=6*W*dW-16*Z*dZ
        dms=2*S*dS-54*U*dU
        dmy=6*Y*dY-16*R*dR
        da=p-c
        db=q-c
        # Difference products, incl. flux signs and the opposing mass.
        aa=band(0,a0+PW*t)
        bb=band(0,a0+PY*t)
        torque=160*(da*bb+aa*db)
        load=160*(band(10,eta+160*t*(a0*a0+a0*(PW+PY)*t/2+PW*PY*t*t/3))*da+aa*o)
        aw=-(dmw*fw+mw*(3*dW-8*dZ))+3*(dms*S+ms*dS)-8*(dmy*R+my*dR)-da
        au=dmw*W+mw*dW-27*(dms*U+ms*dU)
        av=-(dms*fs+ms*(dS-27*dU))*Q(1,1000)
        ay=-(dmy*fy+my*(3*dY-8*dR))-load
        ar=dmy*Y+my*dY
        acc=[aw,au,av,ay,ar]

        vels=[state[5+i]*step+x*(step**2*Q(1,2)) for i,x in enumerate(acc)]
        vals=vels+[v*step for v in acc+[(load+da)*Q(1,1000),torque]]
        return [clean(z+v) for z,v in zip(state,vals)]
    dt=H/N
    result=[]
    for n in range(N):
        t=dt*(n+1)
        box=[v+band(0,r) for v,r in zip(state,["1e-6"]*5+["5e-5"]*3+[".001","1e-5","5e-6",".001"])]
        for i in range(4):
            im=image(box,t,I(0,dt))
            if not i:
                for j,(v,q) in enumerate(zip(im,box)):
                    assert q.l<v.l<=v.u<q.u,(n,j,float(v.l),float(v.u))
            box=im
        state=image(box,t,I(dt))
        result.append(tuple(box[i] for i in (0,3,5,8)))
        if n+1==N//2: midpoint=tuple(state[i] for i in (0,3,5,8))
    return midpoint,result


# Perturbed graph boxes and signature reduction adapted from kontrolle.py.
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
           [Q('.002')]+[Q('.00025')]*3+[Q('.012')])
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
    maxw,maxy=terminal_caps()
    assert mag(loads[211])<maxw and mag(loads[215])<maxy
    for j in range(198,216):
        val=E+mag(loads[j])*H**2/2
        if j==211: val+=H**2*(a0/2+PW*H/6)
        if j==215: val+=160*om*H**2*(a0/2+PW*H/6)
        assert val<radii[j], (j,val,loads[j])
    for j,s in slides.items():
        assert E+mag(s)*H**2/2000<dr
        assert mag(s)+mag(loads[j])<25000
    peak=max(map(mag,loads+list(slides.values())))
    assert peak<25000 and mag(loads[207])+200<25000
    assert Q(100)*H**2<radii[207]
    # Refine the Z acceleration from the X and Z motion tubes.
    def zforce(x,z,w,v):
        def column(j,d,offsets):
            f=sum((c*(start[j]-start[i]) for i,c in cols[j]),I(0))
            m=A+sum(c*(start[j]-start[i])**2 for i,c in cols[j])
            a=sum(c for _,c in cols[j])
            m+=2*f*d+a*d**2
            f+=a*d
            for i,c in cols[j]:
                if i>=198:
                    off=offsets[i]
                    m+=c*(off**2-2*(start[j]-start[i]+d)*off)
                    f-=c*off
            return m,f
        offsets={198:x,199:x,200:x,207:z}
        m,raw=column(207,z,offsets)
        mv,_=column(208,v,offsets)
        uz=Q('.03')+v-z
        wz=Q('.05')+w-z
        mw=A+3*(Q('.02')+w-dx[208])**2-8*wz**2
        return -m*raw+3*mv*uz-8*mw*wz
    assert all(strict(I(-105,-77),loads[i]) for i in range(208,211))
    assert all(mag(slides[i])<1000 and mag(loads[i])<Q("2.5") for i in range(212,215))

    assert all(sorted(cols[k])==sorted(cols[208]) for k in (209,210))
    x=band(0,E)+I(0,H**2/2)*I(min(loads[i].l for i in range(198,201)),max(loads[i].u for i in range(198,201)))
    w=band(0,E+maxw*H*H/2+H**2*(a0/2+PW*H/6))
    v=band(0,E)+I(0,H**2/2000)*slides[208]
    z=loads[207]
    for _ in range(5):
        z=clean(zforce(x,band(0,E)+I(0,H**2/2)*z,w,v))
    return z,peak


def classes():
    cells=list(product(range(3),range(3,6)))
    mats={tuple(sum(p[i]+3==j for p in rounds) for i,j in cells)
          for rounds in product(permutations(range(3)), repeat=3)}
    assert len(mats)==55
    signatures,forces,counts,peak={},{},Counter(),Q(0)
    for m in sorted(mats):
        edges=[p for p,n in zip(cells,m) for _ in range(n)]
        for idx in combinations(range(9),3):
            triple=tuple(edges[i] for i in idx)
            degree=Counter(u for pair in triple for u in pair)
            if degree[2] or degree[5]:
                continue
            key=tuple(degree[i] for i in range(6))
            if key not in signatures:
                ordered=list(triple)+[e for j,e in enumerate(edges) if j not in idx]
                signatures[key],mpeak=whole(ordered)
                peak=max(mpeak,peak)
            shared=len(set.intersection(*map(set,triple)))
            counts[shared]+=1
            z=signatures[key]
            assert (z.l>0)==(shared>0)
            assert lower(z)*h*h/2-eta*H>Q(".0005")
            assert pair(forces.setdefault("C"+str(shared),z))==pair(z)
    assert counts=={0:232,1:48,2:16} and len(signatures)==16
    return forces,peak


def run():
    if not __debug__: raise SystemExit("Run without -O")
    nominal_check()
    body=proof_box()
    witness=deviations(True,True)[0]
    assert witness[1].u<-Q("2e-7")
    nominal,peak=classes()
    nominal.update({str(x):I(2*x) for x in [-50,50,100]})
    _,r=deviations(True)
    _,s=deviations(False)
    speed=[Q(".022")+max(mag(v[2]) for v in r),Q(".241")+max(mag(v[3]) for v in r)]
    errors=[Q("2.3e-7")+x*Q("3e-7") for x in speed]
    intervals={}
    for tag,B in nominal.items():
        assert mag(B)<210
        result=propagate(B)
        norm=[I(Q(l,10**10),Q(u,10**10)) for l,u in result['normalized']]
        series=[]
        for i in range(N//2,N):
            lo,hi=i*H/N,(i+1)*H/N
            entry=[]
            for j,k in enumerate([4,5,3,4]):
                entry.append(norm[j]*I(lo**k,hi**k)+s[i][j]-r[i][j])
            for j,val in enumerate(entry):
                assert (val.l>0)==(B.l*(-1 if j%2==0 else 1)>0)
            series.append(entry)
        minimum=[min(lower(v[j]) for v in series) for j in range(4)]
        assert all(minimum[j]>max(Q("4e-7"),Q("2e-7")+errors[j]) for j in (0,1))
        assert min(minimum[2:])>Q("2e-5")
        intervals[tag]=dict(accel=pair(B),abs_min=[pair(I(v))[0] for v in minimum])
    return dict(read_error_max=[pair(I(v))[1] for v in errors],unit="1e-13",N=N,graph_peak=pair(I(peak)),mechanics=body,
                witness=[pair(v) for v in witness],signals=intervals)

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))

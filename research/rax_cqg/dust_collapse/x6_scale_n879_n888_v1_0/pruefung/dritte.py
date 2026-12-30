# SPDX-License-Identifier: Apache-2.0
"""N886. Three simultaneous receivers, two identical N881 converters.
Taylor enclosure and replay extended from motor.py after the N883 decision.
"""
import sys
import copy
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kern as k
from motor import (starts as first, tables, transport, limits, hull, M, T, W,
                   polynomial, pairs, extra, cases, template, U, col, I, zero)

# x,z,v,u,w,s,r,y,g,f,l then their velocities, then c,Omega,heat twice
starts=first+[I('.63'),I('.63'),I('.65')]
N=16
dt=Q(1,100*N)
span=k.I(0,I(dt).b)
rad=list(map(Q,('.005','.003','.0003','.002','.001','.0003','.002','.001',
                '.0003','.0003','.004',
                '.40','.25','.003','.15','.06','.001','.15','.30',
                '.001','.005','1.5',
                '.001','.02','.001','.002','.30','.001')))

def series(init,ns,drive,degree):
    rows=[[item] for item in init]
    (x,z,v,u,w,s,r,y,g,f,l,px,pz,pv,pu,pw,ps,pr,py,pg,pf,pl,
     c,om,heat,c2,om2,heat2)=rows
    mg,ml,fg,fl,gy,gr,lf,ly,h2,j2,motor2=([] for _ in range(11))
    mx,mz,mv,mw,ms,my=([] for _ in range(6))
    fz,fv,fw,fs,fy=([] for _ in range(5))
    zx,vz,vx,wu,wz,sw,su,yr,yw=([] for _ in range(9))
    a,b,d=polynomial(ns)
    aa,bb,dd=polynomial([i+1 for i in ns])
    aa-=3
    h,j,motor=([] for _ in range(3))
    for n in range(degree):
        unit=int(n==0)
        def prod(l,t):return col(l,t,n)
        def sq(l):return prod(l,l)
        for gap,left,t in ((zx,z,x),(vz,v,z),(vx,v,x),(wu,w,u),(wz,w,z),(sw,s,w),
                      (su,s,u),(yr,y,r),(yw,y,w),(gy,g,y),(gr,g,r),(lf,l,f),(ly,l,y)):
            gap.append(left[n]-t[n])
        mx.append(M*unit+16*sq(x))
        mz.append(d*unit+2*b*z[n]+a*sq(z)-6*prod(z,x)+3*sq(x))
        fz.append(b*unit+a*z[n]-3*x[n])
        mv.append(dd*unit+2*bb*v[n]+aa*sq(v)+sq(vz)-27*sq(vx))
        fv.append(bb*unit+aa*v[n]+vz[n]-27*vx[n])
        mw.append(I(k.A)*unit+3*sq(wu)-8*sq(wz))
        fw.append(3*wu[n]-8*wz[n])
        ms.append(I(k.A)*unit+sq(sw)-27*sq(su))
        fs.append(sw[n]-27*su[n])
        my.append(I(k.A)*unit+3*sq(yr)-8*sq(yw))
        fy.append(3*yr[n]-8*yw[n])
        mg.append(I(k.A)*unit+sq(gy)-27*sq(gr))
        fg.append(gy[n]-27*gr[n])
        ml.append(I(k.A)*unit+3*sq(lf)-8*sq(ly))
        fl.append(3*lf[n]-8*ly[n])
        h2.append(py[n]-c2[n])
        j2.append(pl[n]-c2[n])
        motor2.append(-160*prod(h2,om2))
        h.append(pw[n]-c[n])
        j.append(py[n]-c[n])
        motor.append(-160*prod(h,om))
        rz=-prod(mz,fz)+3*prod(mv,vz)-8*prod(mw,wz)
        aZ=rz if drive is None else I(2*drive*unit)
        acc=[-16*prod(mx,x)+prod(mz,zx)-27*prod(mv,vx),aZ,
             -prod(mv,fv)*Q(1,1000),prod(mw,wu)-27*prod(ms,su),
             -prod(mw,fw)+3*prod(ms,sw)-8*prod(my,yw)-h[n],
             -prod(ms,fs)*Q(1,1000),prod(my,yr)-27*prod(mg,gr),
             -prod(my,fy)+motor[n]+3*prod(mg,gy)-8*prod(ml,ly)-h2[n],
             -prod(mg,fg)*Q(1,1000),prod(ml,lf),-prod(ml,fl)+motor2[n],
             (h[n]-motor[n])*Q(1,1000),160*prod(h,j),sq(h),
             (h2[n]-motor2[n])*Q(1,1000),160*prod(h2,j2),sq(h2)]
        if n==0:
            loads=[rz,zero if drive is None else aZ-rz,-h[0],motor[0],1000*acc[11],acc[12],
                   -h2[0],motor2[0],1000*acc[14],acc[15],acc[4],acc[7],acc[10]]
        for row,value in zip(rows,[l[n] for l in rows[11:22]]+acc,strict=True):
            row.append(value*Q(1,n+1))
    return rows,loads

def ev(row,t=span):
    a=row[-1]
    for b in row[-2::-1]:
        a=b+t*a
    return a

def add(a,b,sign=1):
    return [x+sign*y for x,y in zip(a,b,strict=True)]

def solve(ns,drive,init=None):
    state=starts+[zero]*11+[zero,I(10),zero]*2 if init is None else init
    tubes=[]
    limits_all=None
    for step in range(N):
        box=[x+k.band(0,r) for x,r in zip(state,rad)]
        deriv,_=series(box,ns,drive,1)
        for i,(d,r) in enumerate(zip(deriv,rad)):
            assert d[1].mag()*dt<k.D*r,(step,i,d[1].mag()*dt/k.D,r)
        wide,_=series(box,ns,drive,8)
        exact,_=series(state,ns,drive,7)
        rows=[a+[b[8]] for a,b in zip(exact,wide)]
        tube=[ev(a) for a in rows]
        _,loads=series(tube,ns,drive,1)
        assert all(x.mag()<25000*k.D for x in loads)
        for i in (23,26):
            assert tube[i].inside(0,12) and tube[i+1].mag()<k.D
        values=tube+loads
        limits_all=list(map(hull,values,limits_all)) if step else values
        tubes.append(rows)
        state=[ev(a,I(dt)) for a in rows]
    return tubes,limits_all,state


def compare(run,ref):
    diffs=[]
    for row,base in zip(run[N//2:],ref[N//2:]):
        d,w,y,l,p,t,q=[add(row[i],base[i],-1) for i in (1,4,7,10,15,18,21)]
        vals=[ev(a) for a in (d,w,y,l,p,t,q,add(w,y),add(y,l),add(p,t),add(t,q))]
        diffs=list(map(hull,diffs,vals)) if diffs else vals
    return diffs


def reference(ref,tube):
    # The actual sampling time lies in the closed window.
    # Midpoints of the enclosed coefficients define one common reference.
    shift=Q('3e-7')
    errors=[]
    data={}
    for idx,key in [(4,'W'),(7,'Y'),(10,'L')]:
        rem=max(sum(Q(v.b-v.a,2*k.D)*dt**j for j,v in enumerate(row[idx])) for row in ref)
        # Extend the final midpoint polynomial if its argument exceeds H.
        tail=sum(Q(v.mag(),k.D)*j*(dt+shift)**(j-1)
                 for j,v in enumerate(ref[-1][idx]) if j)
        speed=max(Q(tube[idx+11].mag(),k.D),tail)
        error=rem+speed*shift+Q('1.1e-7')
        errors.append(error)
        data[key]=dict(midpoint_error=limits(I(rem),16),speed_bound=limits(I(speed),12),
                       error_bound=limits(I(error),16))
    assert max(errors[:2])<Q('2e-7') and errors[2]<Q('4e-7')
    # Same reported H-shift, two true sampling times H and H-2*shift.
    end=ref[-1][10]
    gap=ev(end,I(dt))-ev(end,I(dt-2*shift))
    assert gap.a>k.D*Q('5.56e-7')
    data['null_gap']=limits(gap,16)
    return data,errors


def group(ns):
    data={}
    for drive in cases:
        rows,all_t,end=solve(ns,drive)
        if drive==0:
            ref=rows
            audit,errors=reference(ref,all_t)
        if drive==50:
            small=rows
        if drive==100:
            gaps=compare(rows,small)[1:4]
            for gap,err in zip(gaps,errors):
                assert gap.a>2*err*k.D or gap.b< -2*err*k.D
            audit['B_gap']=[limits(gap,13) for gap in gaps]
        full=list(map(hull,full,all_t)) if drive!=0 else all_t
        sig=compare(rows,ref) if drive!=0 else [zero]*11
        if drive!=0:
            sign=1 if sig[0].a>0 else -1
            if drive is not None:
                assert drive*sign>0
            for i,(bound,v) in enumerate(zip(['0.0005']+['4e-7']*3+['2e-5']*3+['0']*4,sig)):
                assert (v*(sign if i not in (1,3,4,6,8,10) else -sign)).a>Q(bound)*k.D,(drive,i,limits(v,13))
            for gap,err in zip(sig[1:4],errors):
                margin=(err+Q('2e-7'))*k.D
                assert gap.a>margin or gap.b< -margin
        data['C' if drive is None else str(drive)]=dict(
            signal=[limits(x,13) for x in sig],tube=[limits(x,12) for x in all_t],
            end=[limits(x,13) for x in end])
    return data,(full,sig),audit

def replay(m,sel,tube):
    o=copy.copy(template)
    for name in ('t','past','R','names','w','warn'):
        setattr(o,name,getattr(template,name).copy())
    assert len(o.held)==118 and len(o.targets)==36
    pins=[i for side in o.pins for i in side[1:]]
    H,D,J,B,Y,S,R,A,G,F,L=[x-y for x,y in zip(tube[0],starts)]
    for j,(l,r) in enumerate(m):
        o.add('X',T+H if j in sel else T,[pins[l],pins[r]],late=True,bridge=True)
    assert sum(map(len,o.past))==4282
    parents=[198+j for j in sel]+[pins[i] for i in extra]
    assert all(i not in o.past[j] for i,j in permutations(parents,2))
    z=o.add('Z',T+Q(1,2)+D,parents,late=True,bridge=True)
    assert z==207
    sliders=[]
    def split(parent,v,b,label):
        shadow=copy.copy(o)
        for name in ('t','past','R','names','w','warn'):
            setattr(shadow,name,getattr(o,name).copy())
        for _ in range(3):
            shadow.add(label,T+b,[parent],late=True,bridge=True)
        assert not shadow.warn
        us=[o.add(label,T+v,[parent],late=True,bridge=True) for _ in range(3)]
        assert max((o.R[i]-shadow.R[i]).mag() for i in range(us[0])) < 25000*k.D
        for i in us:
            sliders.append(o.R[i])
            o.t[i]=T+b
            o.R[i]=zero
        return us
    us=split(z,U+J,U+B,'U')
    w=o.add('W',T+W+Y,us,late=True,bridge=True)
    rs=split(w,Q('.58')+S,Q('.58')+R,'R')
    y=o.add('Y',T+Q('.60')+A,rs,late=True,bridge=True)
    fs=split(y,Q('.63')+G,Q('.63')+F,'F')
    l=o.add('L',T+Q('.65')+L,fs,late=True,bridge=True)
    assert y==215 and l==219 and (Q('.02')+L-G).a>0
    assert (W+Y-U-J).a>0 and (Q('.02')+A-S).a>0
    for i,d in [(z,tube[0][29]),(w,tube[0][30]),(y,tube[0][31]+tube[0][34]),(l,tube[0][35])]:
        assert (o.R[i]+d).mag()<25000*k.D
    o.R.extend(sliders)
    o.names.extend(['slider']*9)
    o.check()
    assert all(o.R[i] is template.R[i] for i in (98,197))
    assert all(o.R[i].zero() for i in range(198,207) if i-198 not in sel)
    name,peak=o.peak()
    assert peak.mag()<25000*k.D
    return name,peak.dec(6),min(w.a for w in o.w),max(w.b for w in o.w)


def run():
    ms=set(tables())
    assert len(ms)==55
    data,tubes,rows={},{},{}
    counts=Counter()
    low,high=k.D,0
    peaks=set()
    for m in sorted(ms):
        key=''.join(str(m.count(e)) for e in pairs)
        row=[]
        for sel in combinations(range(9),3):
            edges=[m[j] for j in sel]
            mult=Counter(i for e in edges for i in e)
            if any(mult[i] for i in extra):
                row.append('-')
                continue
            ns=tuple(sorted(mult.values()))+(0,0)
            if ns not in tubes:
                data[ns],tubes[ns],audit=group(ns)
                if len(tubes)>1:
                    assert audit==common
                common=audit
            name,peak,lo,hi=replay(m,sel,tubes[ns])
            peaks.add((name,peak))
            low,high=min(low,lo),max(high,hi)
            # Compare with the target only after the evolution and graph check.
            shared=len(set.intersection(*map(set,edges)))
            assert (tubes[ns][1][0].a>0)==(tubes[ns][1][1].b<0)==(shared>0)
            counts[str(shared)]+=1
            row.append(str(shared))
        rows[key]=''.join(row)
    assert counts=={'0':232,'1':48,'2':16} and len(peaks)==1
    assert len(tubes)==3
    for s in ("0","-50","50","100"):
        assert len({str(v[s]["signal"][1:]) for v in data.values()})==1
    return dict(reference=common,counts=dict(counts),excluded=55*84-sum(counts.values()),
                matrices=rows,profiles=[data[p] for p in sorted(data)],
                peak=next(iter(peaks)),weights=limits(k.I(low,high)),transported=transport(ms))


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    print(json.dumps(run(),indent=2,sort_keys=True))

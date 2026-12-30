# SPDX-License-Identifier: Apache-2.0
"""N882. Graph and input transport adapted from N872. Exhaustive input audit and interval replay with the original kernel."""
import sys
import copy
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations, permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kern as k

T=(k.r-9*k.q+32*k.ell-16*k.v)*Q(1,8)
M=k.A+2*k.B(T)
extra=(2,5)
pairs=list(product(range(3),range(3,6)))


def tables():
    rows=[a for a in product(range(4),repeat=3) if sum(a)==3]
    for l,r in product(rows,repeat=2):
        last=tuple(3-a-b for a,b in zip(l,r))
        if min(last)<0:
            continue
        yield tuple(edge for edge,n in zip(pairs,l+r+last) for _ in range(n))


def polynomial(ns):
    # Coefficients of the column around T before contact shifts.
    a,b,c=3,k.iv(0),k.iv(k.A)
    for n in ns:
        for coef,(mult,t) in zip(k.C[n:],[(1,k.r),(1,k.q),(2,k.ell),(2,k.v)]):
            a+=coef*mult
            b+=coef*mult*(T-t)
            c+=coef*mult*(T-t)**2
    return a,b,c


template=k.Order()
template.stem(6)
template.stem(6)


def transport(ms):
    # Branch blocks as in N832. Copies are transported by rank within each cell.
    o=k.Order()
    o.stem(6)
    o.stem(6)
    pins=[i for side in o.pins for i in side[1:]]
    P=list(permutations(range(3)))
    images=Counter()
    for p,q,swap in product(P,P,(0,1)):
        lift=list(range(198))
        for side,perm in enumerate((p,q)):
            for start,width in ((59,6),(77,7)):
                for i,j in enumerate(perm):
                    for h in range(width):
                        lift[99*side+start+i*width+h]=99*side+start+j*width+h
        if swap:
            lift=[(i+99)%198 for i in lift]
        assert sorted(lift)==list(range(198))
        for i,j in enumerate(lift):
            assert {lift[t] for t in o.past[i]}==o.past[j]
            assert (o.t[i]-o.t[j]).zero() and (o.w[i]-o.w[j]).zero()
        g=[pins.index(lift[i]) for i in pins]
        mask=tuple(sorted(g[i] for i in extra))
        images[mask]+=1
        moves={e:tuple(sorted(g[i] for i in e)) for e in pairs}
        moved=set()
        for m in ms:
            a=[moves[e] for e in m]
            moved.add(tuple(sorted(a)))
            for inds in combinations(range(9),3):
                before=Counter(i for j in inds for i in m[j])
                after=Counter(i for j in inds for i in a[j])
                assert {g[i]:n for i,n in before.items()}==after
                assert before[2]+before[5]==sum(after[i] for i in mask)
        assert moved==ms
    assert len(images)==9 and set(images.values())=={8}
    return 72*len(ms)*84



def limits(y,n=9):
    """Integer endpoints directed outwards, converted to decimal strings."""
    def fmt(b):
        return ('-' if b<0 else '')+str(abs(b)//10**n)+'.'+str(abs(b)%10**n).zfill(n)
    return [fmt(y.a*10**n//k.D),fmt(-((-y.b*10**n)//k.D))]


def hull(x,y):
    return k.I(min(x.a,y.a),max(x.b,y.b))


def forces(abc,h,d):
    a,b,c=abc
    z=d+Q(1,2)
    m=c+2*b*z+a*z*z-6*z*h+3*h*h
    mx=M+16*h*h
    return -16*mx*h+m*(z-h),-m*(b+a*z-3*h),mx,m


Z,U,W=Q('.50'),Q('.53'),Q('.55')
cases=(0,-50,50,100,None)
zero=k.iv(0)


# Rows are truncated power series in local time with interval coefficients.
# Order: x,z,v,u,w,s,r,y, then the eight velocities, c, Omega, heat.
I=k.iv
starts=list(map(I,('0','.50','.53','.53','.55','.58','.58','.60')))
N=16
dt=Q(1,100*N)
span=k.I(0,I(dt).b)
rad=list(map(Q,('.005','.003','.0003','.002','.001','.0003','.0003','.001',
                '.40','.25','.003','.15','.06','.001','.005','.18','.001','.02','.001')))

def col(a,b,n):
    return sum((a[i]*b[n-i] for i in range(n+1)),zero)

def series(init,ns,drive,degree):
    rows=[[item] for item in init]
    x,z,v,u,w,s,r,y,px,pz,pv,pu,pw,ps,pr,py,c,om,heat=rows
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
        for g,l,t in ((zx,z,x),(vz,v,z),(vx,v,x),(wu,w,u),(wz,w,z),(sw,s,w),
                      (su,s,u),(yr,y,r),(yw,y,w)):
            g.append(l[n]-t[n])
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
        h.append(pw[n]-c[n])
        j.append(py[n]-c[n])
        motor.append(-160*prod(h,om))
        rz=-prod(mz,fz)+3*prod(mv,vz)-8*prod(mw,wz)
        aZ=rz if drive is None else I(2*drive*unit)
        acc=[-16*prod(mx,x)+prod(mz,zx)-27*prod(mv,vx),aZ,
             -prod(mv,fv)*Q(1,1000),prod(mw,wu)-27*prod(ms,su),
             -prod(mw,fw)+3*prod(ms,sw)-8*prod(my,yw)-h[n],
             -prod(ms,fs)*Q(1,1000),prod(my,yr),-prod(my,fy)+motor[n],
             (h[n]-motor[n])*Q(1,1000),160*prod(h,j),sq(h)]
        if n==0:
            loads=[rz,aZ-rz,-h[0],motor[0],1000*acc[8],acc[9],acc[4],acc[7]]
        for row,value in zip(rows,[l[n] for l in rows[8:16]]+acc,strict=True):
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
    state=starts+[zero]*9+[I(10),zero] if init is None else init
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
        assert tube[17].inside(0,12) and tube[18].mag()<k.D
        values=tube+loads
        limits_all=list(map(hull,values,limits_all)) if step else values
        tubes.append(rows)
        state=[ev(a,I(dt)) for a in rows]
    return tubes,limits_all,state

def compare(run,ref):
    diffs=[]
    for row,base in zip(run[N//2:],ref[N//2:]):
        d,w,y,p,t=[add(row[i],base[i],-1) for i in (1,4,7,12,15)]
        vals=[ev(a) for a in (d,w,y,p,t,add(w,y),add(p,t))]
        diffs=list(map(hull,diffs,vals)) if diffs else vals
    return diffs

def group(ns):
    data={}
    for drive in cases:
        rows,all_t,end=solve(ns,drive)
        if drive==0:ref=rows
        full=list(map(hull,full,all_t)) if drive!=0 else all_t
        sig=compare(rows,ref) if drive!=0 else [zero]*7
        if drive!=0:
            sign=1 if sig[0].a>0 else -1
            if drive is not None:assert drive*sign>0
            for i,(bound,v) in enumerate(zip(('0.0005','4e-7','4e-7','2e-5','2e-5','0','0'),sig)):
                assert (v*(sign if i not in (1,3) else -sign)).a>Q(bound)*k.D,(drive,i,limits(v,13))
        data['C' if drive is None else str(drive)]=dict(
            signal=[limits(x,13) for x in sig],tube=[limits(x,12) for x in all_t],
            end=[limits(x,13) for x in end])
    return data,(full,sig)
def replay(m,sel,tube):
    o=copy.copy(template)
    for name in ('t','past','R','names','w','warn'):
        setattr(o,name,getattr(template,name).copy())
    assert len(o.held)==118 and len(o.targets)==36
    pins=[i for side in o.pins for i in side[1:]]
    H,D,J,B,Y,S,R,A=[x-y for x,y in zip(tube[0],starts)]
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
    assert y==215
    assert (W+Y-U-J).a>0 and (Q('.02')+A-S).a>0
    assert all((o.R[i]+tube[0][j]).mag()<25000*k.D for i,j in [(z,20),(w,21),(y,22)])
    o.R.extend(sliders)
    o.names.extend(['slider']*6)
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
                data[ns],tubes[ns]=group(ns)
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
    return dict(counts=dict(counts),excluded=55*84-sum(counts.values()),
                matrices=rows,profiles=[data[p] for p in sorted(data)],
                peak=next(iter(peaks)),weights=limits(k.I(low,high)),transported=transport(ms))


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    print(json.dumps(run(),indent=2,sort_keys=True))

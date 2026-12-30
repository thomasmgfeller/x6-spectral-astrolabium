# SPDX-License-Identifier: Apache-2.0
"""N892. Free central inertia, two reflected loads, simultaneous interval jets."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from motor import k,I,Q,zero,dt,N,col,hull,limits,ev,add,starts,solve,cases
from fehler import profiles,eps,eta,increment

# d, p then two copies of u,w,s,r,y and velocities, c, rotor, heat
def arm(kind):
    q=starts[3:]+[zero]*6+[I(10),zero]
    if kind=='box':
        return [x+k.band(0,eps if i<5 else eta) for i,x in enumerate(q[:-1])]+[k.I(0,I(eps).b)]
    if kind=='shared':
        q[6],q[10]=I(eta),I(-eta)
    return q

def jets(state,degree):
    X=[[x] for x in state]
    cache=[[[] for _ in range(14)] for _ in range(2)]
    for n in range(degree):
        def mul(a,b):return col(a,b,n)
        unit=int(n==0)
        acc=zero
        loads=[]
        for idx,(off,sign) in enumerate([(2,1),(15,-1)]):
            rows=X[off:off+13]
            u,w,s,r,y,pu,pw,ps,pr,py,c,o,H=rows
            wu,wz,sw,su,yr,yw,mw,ms,my,fw,fs,fy,a,b=cache[idx]
            for v,l,t in [(wu,w,u),(sw,s,w),(su,s,u),(yr,y,r),(yw,y,w),(a,pw,c),(b,py,c)]:
                v.append(l[n]-t[n])
            wz.append(w[n]-I('.5')*unit-sign*X[0][n])
            for m,f,h,g,i,j in [(mw,fw,wu,wz,3,8),(ms,fs,sw,su,1,27),(my,fy,yr,yw,3,8)]:
                m.append(I(k.A)*unit+i*mul(h,h)-j*mul(g,g))
                f.append(i*h[n]-j*g[n])
            G=-160*mul(a,o)
            R=-8*mul(mw,wz)
            acc+=sign*R
            F=[mul(mw,wu)-27*mul(ms,su),-mul(mw,fw)+3*mul(ms,sw)-8*mul(my,yw)-a[n],
               -mul(ms,fs),mul(my,yr),-mul(my,fy)+G,a[n]-G,160*mul(a,b),mul(a,a)]
            if n==0:
                loads.extend([R,-a[n],G]+F+[mw[0],ms[0],my[0],wu[0],sw[0],yr[0],wz[0]-wu[0],yw[0]-yr[0]])
            F[2]*=Q(1,1000)
            F[5]*=Q(1,1000)
            for row,v in zip(rows,[r[n] for r in rows[5:10]]+F,strict=True):
                row.append(v*Q(1,n+1))
        X[0].append(X[1][n]*Q(1,n+1))
        X[1].append(acc*Q(1,1000*(n+1)))
    return X,loads

def pair(kind):
    state=([k.band(0,eps),k.band(0,eta)] if kind=='box' else [zero,zero])+arm(kind)*2
    radius=list(map(Q,['.0001','.001']+['.002','.001','.0003','.0003','.001',
                       '.15','.06','.001','.005','.18','.001','.02','.001']*2))
    history=[]
    tot=None
    offsets=[zero for _ in state]
    for step in range(N):
        box=[x+k.band(0,t) for x,t in zip(state,radius)]
        broad,_=jets(box,8)
        assert all(a[1].mag()*dt<t*k.D for a,t in zip(broad,radius))
        fine,_=jets(state,7)
        rows=[p+[q[8]] for p,q in zip(fine,broad)]
        tube=[ev(a) for a in rows]
        _,loads=jets(tube,1)
        assert (loads[0]-loads[19]).mag()<25000*k.D
        for i,j in [(0,2),(19,15)]:
            assert max(x.mag() for x in loads[i:i+11])<25000*k.D
            assert all(x.inside(68,69) for x in loads[i+11:i+14])
            assert all(x.a>0 for x in loads[i+14:i+19])
            assert (tube[j+4]-tube[j+2]).a>0
            assert tube[j+11].inside(0,12) and tube[j+12].mag()<k.D
        full=tube+loads
        tot=list(map(hull,tot,full)) if tot else full
        state=[ev(a,I(dt)) for a in rows]
        for j in [3,6]:
            rows[j][0]=offsets[j]
            offsets[j]=ev(rows[j],I(dt))
        history.append(rows)
    return history,tot,state

def diffs(A,B,other=False):
    vals=[]
    for r,t in zip(A[N//2:],B[N//2:]):
        w,y,p,q=[add(r[i],t[j],-1) for i,j in zip([4,7,12,15],[4,7,12,15] if other else [3,6,8,11])]
        a=[ev(x) for x in (w,y,p,q,add(w,y),add(p,q))]
        vals=list(map(hull,vals,a)) if vals else a
    return vals

def drive(p,d,kind):
    x=starts+[zero]*9+[I(10),zero]
    if kind=='box':
        x=[v+k.band(0,eps if j<8 else eta) for j,v in enumerate(x[:-1])]+[k.I(0,I(eps).b)]
        if d is not None:x[1],x[9]=starts[1],zero
    elif kind in ('shared','reverse'):
        v=I(eta)*(1 if kind=='shared' else -1)
        x[12],x[16]=v,-v
    return increment(solve(p,d,x)[0])

def fmt(a):return [limits(x,15) for x in a]

def run():
    out={}
    for tag in ['nominal','shared','box']:
        B,tube,end=pair(tag)
        speeds=[Q(tube[j].mag(),k.D) for j in (8,11)]
        err=[I(Q('2.3e-7')+v*Q('3e-7')) for v in speeds]
        assert all(x.b<Q('3e-7')*k.D for x in err)
        groups=[]
        for i,p in enumerate(profiles):
            group={}
            for d in cases:
                A=drive(p,d,tag)
                a=diffs(A,B)
                if d==0:
                    assert all(x.zero() for x in a)
                else:
                    sign=(1 if i else -1) if d is None else (1 if d>0 else -1)
                    for j,x in enumerate(a[:4]):
                        cut=err[j].b+Q('2e-7')*k.D if j<2 else Q('2e-5')*k.D
                        assert (x*([-1,1][j%2]*sign)).a>cut,(tag,i,d,j,limits(x,14))
                    if tag!='box':assert all((x*sign).a>0 for x in a[4:])
                group[str(d) if d!=None else 'C']=fmt(a)
                if d==50:small=A
                if d==100:
                    gap=[]
                    for aa,bb,cc in zip(A[N//2:],small[N//2:],B[N//2:]):
                        diff=[ev(add(add(aa[j],bb[j],-1),add(cc[h],cc[h],-1),-1))
                              for j,h in [(4,3),(7,6)]]
                        gap=list(map(hull,gap,diff)) if gap else diff
                    group['gap']=fmt(gap)
            groups.append(group)
        out[tag]=dict(groups=groups,tube=fmt(tube),end=fmt(end),error=fmt(err))
    B=pair('nominal')[0]
    witness=[]
    for p in profiles:
        A=drive(p,0,'shared')
        val=A[N//2][7][0]-B[N//2][6][0]
        assert val.b<-Q('3.99e-7')*k.D
        witness.append(val)
    out['one_side']=fmt(witness)
    return out

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(run(),indent=2,sort_keys=True))

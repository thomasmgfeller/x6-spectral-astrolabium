# SPDX-License-Identifier: Apache-2.0
"""Freie statische Antwort. Reelle Parameter im Einschluss aus #542."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent/'basis'
sys.path.insert(0,str(BASE))
from audit import prepare
from cells import basic, zparam, raw
from modell import S,Q,D,Model,dec,norm,op,mv,inv,controls,force_der,K,Z,trans,solve
from zertifikat import cert_product,defect
from functools import lru_cache
from itertools import product
from math import lcm
d=Q(1,128);W=2042
tube=Q('1e-15');tip=Q('1e-24')
def show(x):return format(dec(x),'.40e')
def diff(a,b):return [u-v for u,v in zip(a,b,strict=True)]
def msub(a,b):return [diff(u,v)for u,v in zip(a,b,strict=True)]
def extend(q,x,col):
    z=x[:]
    for i,v in zip(q.idx,col,strict=True):z[i]+=v
    return z
def tag(q,x,p,j,t):
    g,A,_=q.eq(x,p,W)
    g[j]+=t
    return g,A
def ratmat(A):return [list(map(Q,row))for row in A]
def approximate_inverse(A):return ratmat(inv([list(map(dec,row))for row in A]))
def dot_norm(R,g):return norm(mv(R,g))
def fit(q,x,p,j,load):
    x=list(map(dec,x));p=list(map(dec,p))
    for itr in range(12):
        g,A=tag(q,x,p,j,dec(load))
        y=[v[0] for v in solve(A,[[t]for t in g])]
        if norm(y)<D('1e-80'):return list(map(Q,x))
        x=extend(q,x,[-a for a in y])
    raise ValueError('Newton')
def admissible(q,x,dx):
    t=min(x[j]-x[i]-dx[j]-dx[i] for i,j in q.E)
    w=min(x[q.n+i]-dx[q.n+i] for i in range(q.n) if i not in Z)
    hi=max(x[q.n+i]+dx[q.n+i] for i in range(q.n) if i not in Z)
    assert t>0 and w>0 and hi<1
    return t,w,hi
def scale(u,a):return [e*a for e in u]
def add(*vectors):return [sum(l) for l in zip(*vectors,strict=True)]
def derivative(q,x,n):
    A=x[4]-x[3]
    B=-sum(c*(x[4]-x[i]) for i,j,c in q.r if j==4)
    assert Q('0.70')<A<Q('0.71') and Q('1.16')<B<Q('1.17')
    return -A/B
@lru_cache(None)
def ref():
    data=prepare()
    for k,v in {k:v for f in ['t3.json','tight.json','edge.json'] for k,v in json.loads((ROOT.parent/'t3pair'/f).read_text()).items()}.items():
        data[k]=(dict(n=v['n'],params=v['p'],X=[v['X'][3]]+v['X'][:3],group='Time'),None,Q(v['radius']))
    return data
def case(label):
    data,_,base_rad=ref()[label];n=data['n'];q=Model(n)
    x=list(map(Q,data['X'][1]));p=list(map(Q,data['params']))
    assert all(x[i]==Q(a) for i,a in enumerate(q.seed()) if i not in q.idx)
    er=base_rad if data['group'] in ('Fix','Time') else Q(0)
    # F bei z=(κ,H,Ha,Hb,Hc) ist affin in z. In x ist es quadratisch.
    g,A,Bp=basic(q,x,p,W);R=approximate_inverse(A)
    ef=defect(R,A);nr=op(R)
    assert ef<Q('1e-80') and nr<60000 and q.L<640
    assert op(Bp)<Q(10**5) and 1/S<255
    # Uniform für |Δx|<=0.01. Lxz=10^6 ist aus #542 übernommen.
    Lxz=10**6;param=nr*er*(op(Bp)+Q('0.01')*Lxz)
    assert param<Q('1e-27')
    base=dot_norm(R,g)
    assert base+param<tip/10
    s=derivative(q,x,n)
    assert Q('-.603')<s<Q('-.602')
    assert abs(R[0][1]/R[0][0]-s)<Q('1e-80')
    # Starre Kontrolle: nur t3 ist frei.
    lam=-A[0][0]; assert lam>2*10**6 and A[0][1]==x[n+4]
    rigid=Q(1,8)*((Q(1,16)*x[n+4])/lam)/(d/lam)
    assert rigid==x[n+4]
    out={};ends=[]
    for j in (0,1):
        # y(u)=x+u v+u² b, s(u)=u d, |u|<=1.
        v=scale([row[j]for row in R],-d)
        y=extend(q,x,v);Fv,Av=tag(q,y,p,j,d)
        av=msub(Av,A)
        Qv=scale(mv(av,v),Q(1,2))
        b=scale(mv(R,Qv),-1)
        _,Ab=tag(q,extend(q,x,b),p,j,0)
        ab=msub(Ab,A)
        e=[Q(0)]*len(v);e[j]=d
        coeffs=[g,add(mv(A,v),e),add(mv(A,b),Qv),mv(av,b),scale(mv(ab,b),Q(1,2))]
        assert add(*coeffs)==tag(q,extend(q,x,add(v,b)),p,j,d)[0]
        c=ef+op(cert_product(R,av))+op(cert_product(R,ab))+nr*(q.L*tube+Lxz*er)
        beta=sum(dot_norm(R,val)for val in coeffs)+param
        assert c<Q('.01') and beta+c*tube<tube,(label,j,float(c),float(beta))
        assert norm(v)+norm(b)+tube<Q('.01')
        def pad(z):return extend(q,[Q(0)]*len(x),z)
        dv,db=pad(v),pad(b)
        dx=[abs(a)+abs(h)+tube for a,h in zip(dv,db)]
        gap,lo,hi=admissible(q,x,dx)
        if j==0:
            assert x[n+4]-dx[n+4]>Q('.00681') and hi<Q('.126')
            assert norm([a[0]for a in R])<Q('3e-6')
            assert d/Q('1.16')<Q('.00674')
        ma=norm(controls(x))+norm(force_der(dv))+norm(force_der(db))+2*K*tube
        assert ma<Q('9.18e-8') and gap>Q(".0927") and lo>Q("9.28e-8")
        # Zusätzlich monotone Antwort mit der Basisinverse, auf dem ganzen Weg.
        # A^{-1} e3 = (R A)^{-1} R e3. Symmetrie liefert den Kreuzterm.
        error=c/(1-c)*norm([r[0] for r in R])
        assert -R[0][0]-error>Q('4e-7') and R[1][0]-error>Q('2e-7')
        endpoints=[];t3=[]
        for sign in (-1,1):
            y=fit(q,x,p,j,d*sign)
            f,ay=tag(q,y,p,j,d*sign)
            near=norm(diff(y,extend(q,x,add(scale(v,sign),b))))
            assert near+tip<tube and dot_norm(R,f)+param+c*tip<tip
            # Engerer Einschluss für den beobachteten Zeitkanal. Das
            # 10^-24-Intervall gilt zuvor bereits für den gesamten Zustand.
            _,_,by=basic(q,y,p,W)
            ry=approximate_inverse(ay)
            terr=(dot_norm([ry[0]],f)+defect(ry,ay)*tip+op(cert_product([ry[0]],by))*er+
                  sum(map(abs,ry[0]))*(q.L*tip*tip+Lxz*er*tip))
            assert terr<Q('1e-44')
            assert all(y[ii]==x[ii] for ii in range(len(x))if ii not in q.idx)
            endpoints.append(dict(sign=sign,t3=str(dec(y[3])),t4=show(y[4]),w4=show(y[n+4]),
                            peakP=show(norm(controls(y))),dt3=show(y[3]-x[3])))
            t3.append(y[3])
        ends.append(t3[1]-t3[0])
        out['W' if j==0 else 'L4']=dict(c=show(c),beta=show(beta),mingap=show(gap),minweight=show(lo),
                maxweight=show(hi),maxforce=show(ma),endpoints=endpoints)
    u,v=ends
    assert u>Q('7.45e-9') and v< -Q('4.48e-9')
    ratio=v/u
    # Einschluss der Sekante und ihrer Abweichung von der geometrischen Ableitung
    re=2*Q('1e-44')*(1+abs(ratio))/(u-2*Q('1e-44'))
    assert abs(ratio-s)+re+10*base_rad<Q('5e-17')
    assert Q('-.603')<ratio-re<ratio+re<Q('-.602')
    # Nullprobe mit kompensierenden Lasten an 4 und 5.
    # F3, F4 und F5 sind die einzigen von w4,w5 abhängigen Gleichungen.
    for i in (4,5):
        assert [(a,c)for a,b,c in q.r if b==i]==[(0,Q(-8)),(1,Q(16)),(2,Q(-9)),(3,Q(1))]
    assert abs(x[4]-x[5])<=2*base_rad
    V4=-sum(c*(x[4]-x[i])for i,j,c in q.r if j==4)
    assert min(x[n+4],x[n+5])-base_rad>d/(V4-50*base_rad)
    assert max(x[n+4],x[n+5])+base_rad+d/(V4-50*base_rad)<1
    for z in (-1,1):
        y=x[:];y[n+4]-=z*d/V4;y[n+5]+=z*d/V4
        g1,_,_=q.eq(y,p,W);g1[1]+=z*d;g1[2]-=z*d
        assert norm(diff(g1,g))<Q('1e-65')
    return label,dict(n=n,group=data['group'],w4=show(rigid),t3_base=show(x[3]),fprime=show(s),
        delta_W=show(u),delta_L4=show(v),secant=show(ratio),error_bound='5e-17',branches=out)
def run(pool):
    records=dict(pool.map(case,list(ref()),chunksize=1));assert len(records)==51
    return dict(base_W=W,amplitude=str(d),radius_tube=str(tube),radius_end=str(tip),time_error='1e-44',results=records)
if __name__=='__main__':
    from multiprocessing import Pool
    if not __debug__:raise SystemExit("Optimierung deaktivieren.")
    with Pool(4)as pool:vals=run(pool)
    if '--generate' in sys.argv:(ROOT/'antwort.json').write_text(raw(vals))
    else:assert (ROOT/'antwort.json').read_bytes()==raw(vals).encode()
    print('PASS 51 · 102 Lastpfade · 204 Endpunkte')

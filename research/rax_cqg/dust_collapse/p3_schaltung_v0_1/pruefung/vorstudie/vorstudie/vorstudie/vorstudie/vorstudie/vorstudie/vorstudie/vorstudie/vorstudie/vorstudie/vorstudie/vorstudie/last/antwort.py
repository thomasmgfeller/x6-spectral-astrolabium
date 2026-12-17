# SPDX-License-Identifier: Apache-2.0
"""Gebundene Lastantwort. Exakte rationale Prüfung auf sämtlichen W im Intervall."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'vorstudie'/'t3'))
from path import (ref,Model,Q,D,dec,K,S,Z,basic,approximate_inverse,op,norm,
                  mv,add,scale,extend,msub,defect,cert_product,force_der,
                  controls,admissible,raw,json)
import argparse,collections
from multiprocessing import Pool
from math import floor,ceil
W=2051
rho=Q('1.1e-17')
Lxz=10**6

def contrast(t):
    """Drei Zeitmarken. Keine Gewichte, Lasten oder Präparationswerte."""
    t7,t8,t9=t
    return (t9-t8)-(t8-t7)

def case(k):
    row,_,rad=ref()[k]
    n=row['n'];x=list(map(Q,row['X'][3]));p=list(map(Q,row['params']))
    eps=rad if row['group'] in ('Fix','Time')else Q(0)
    assert (eps==0 and rad==Q('1e-70')) or eps==rad==Q('1e-38')
    return n,x,p,eps,rad

def dm(n,x):return x[n+9]-x[n+8]
def am(x):return contrast(x[7:10])
def point(x):return format(dec(x),'.35e')
def outside(x,up):
    if not x:return '0'
    scale=D(10)**(dec(abs(x)).adjusted()-20)
    z=Q(x)/Q(scale)
    return format((ceil(z) if up else floor(z))*scale,'e')
def interval(a,b):
    assert a<=b
    z=[outside(a,False),outside(b,True)]
    assert Q(z[0])<=a<=b<=Q(z[1])
    return z
def around(v,r):return interval(v-r,v+r)
def upper(x):return outside(x,True)
def lower(x):return outside(x,False)
def divpos(l,h,b,d):
    assert 0<b<=d
    v=[y/z for y in (l,h)for z in (b,d)]
    return min(v),max(v)
def model_check(q,x,p,eps,rad):
    n=q.n
    assert q.idx[0]==3 and len(q.idx)==2*n-9 and 1/S<255 and q.L<640
    assert all(x[i]==Q(t) for i,t in enumerate(q.seed()) if i not in q.idx)
    assert Q(50)<p[0]-eps and p[0]+eps<160
    assert 2*(p[0]+eps)<p[0]*p[1]-eps and p[0]*p[1]+eps<6*(p[0]-eps)
    g,A,B=basic(q,x,p,W)
    R=approximate_inverse(A)
    nr=op(R);ef=defect(R,A)
    assert nr<60000 and ef<Q('1e-80') and op(B)<10**5
    # Bei eingeschlossenen Parametern stammt die Existenz des gemeinsamen
    # Grundpunkts aus #543. Für feste Parameter prüfen wir sie zusätzlich hier.
    if not eps:assert norm(mv(R,g))+rad*(ef+nr*q.L*rad)<rad
    return g,A,B,R,nr,ef

def balance(q,x,p):
    n=q.n;k=p[0]
    E=lambda j:19+sum(c*(x[j]-x[i])**2 for i,b,c in q.r if b==j)
    J=sum(c*x[n+j]*(x[j]-x[i])*((i==8)-(j==8))for i,j,c in q.r)
    fudge=J-S*(E(9)-E(8))/2
    val=S*(am(x)+fudge/k)
    g,_,_=q.eq(x,p,W)
    assert all((n+i)in q.idx for i in [8,9])
    # Exakte Identität auch ausserhalb der stationären Lösung.
    residual=g[q.idx.index(8)]-S*(g[q.idx.index(n+8)]-g[q.idx.index(n+9)])
    assert val-dm(n,x)==S*residual/k
    assert abs(val-dm(n,x))<Q('1e-38')
    return point(fudge/k)

def path(k):
    n,x,p,eps,rad=case(k);q=Model(n)
    g,A,B,R,nr,ef=model_check(q,x,p,eps,rad)
    v=[-r[0] for r in R]
    def delta(z):return msub(q.eq(extend(q,x,z),p,W)[1],A)
    U=delta(v)
    b=scale(mv(R,mv(U,v)),-Q(1,2))
    V=delta(b)
    e=[Q(int(i==0)) for i in range(len(v))]
    coeff=[g,add(mv(A,v),e),add(mv(A,b),scale(mv(U,v),Q(1,2))),
           mv(U,b),scale(mv(V,b),Q(1,2))]
    assert add(*coeff)==q.eq(extend(q,x,add(v,b)),p,W+1)[0]
    assert add(*[scale(z,(-1)**i) for i,z in enumerate(coeff)])==q.eq(extend(q,x,add(scale(v,-1),b)),p,W-1)[0]
    r=[norm(mv(R,u))for u in coeff]
    amp=norm(v)+norm(b)+rho
    beta=sum(r)+nr*eps*(op(B)+Lxz*amp)
    shift=nr*(q.L*rho+Lxz*eps)
    c=ef+op(cert_product(R,U))+op(cert_product(R,V))+shift
    assert amp<Q('.01') and c<Q('0.001') and beta+c*rho<rho and rad<rho,(k,float(amp),float(c),float(beta))
    # Implizite Ableitung der stationären Lösung, mit abgesichertem Fehler.
    eta=(sum(i*a for i,a in enumerate(r))+shift*(norm(v)+2*norm(b)))/(1-c)
    pad=lambda z:extend(q,[Q(0)]*len(x),z)
    dv=pad(v);db=pad(b)
    dx=[abs(u)+abs(w)+rho for u,w in zip(dv,db)]
    gap,lo,hi=admissible(q,x,dx)
    force=norm(controls(x))+norm(force_der(dv))+norm(force_der(db))+2*K*rho
    assert force<Q('1e-7'),(k,float(force))
    d0=dm(n,x);a0=am(x);d1=dm(n,dv);a1=am(dv)
    d2=dm(n,db);a2=am(db)
    de=2*(abs(d2)+eta);ae=2*abs(a2)+4*eta
    assert d1>de and a1>ae and abs(a0)>a1+ae+4*rad and abs(d0)>2*rad
    gain=divpos(a1-ae,a1+ae,d1-de,d1+de)
    out=dict(n=n,group=rowgroup(k),D=around(d0,2*rad),A=around(a0,4*rad),
             A_same_sign=(d0*a0>0),correction=balance(q,x,p),
             derivative_D=around(d1,de),derivative_A=around(a1,ae),
             ratio=interval(*gain),beta_upper=upper(beta),c_upper=upper(c),
             derivative_error=upper(eta),gap_lower=lower(gap),weight_lower=lower(lo),
             weight_upper=upper(hi),force_upper=upper(force))
    for sign in (-1,1):
        out['end'+str(W+sign)]=dict(D=around(d0+sign*d1+d2,2*rho),A=around(a0+sign*a1+a2,4*rho))
    # Ist D=0 im Versuch lokalisiert? Differenzen vom Ausgangspunkt zum
    # gemessenen Nulldurchgang sind ohne Subtraktion grosser Zeitwerte begrenzt.
    a,b0=divpos(-d0-2*rad,-d0+2*rad,d1-de,d1+de)
    if -1<a<=b0<1:
        assert d0-2*rad+d1-de>0 and d0+2*rad-d1+de<0
        delta_lo=(abs(d0)-2*rad)*gain[0]
        delta_hi=(abs(d0)+2*rad)*gain[1]
        out['zero']=dict(W_offset=interval(a,b0),A_distance=interval(delta_lo,delta_hi),
                         error_per_timestamp=interval(delta_lo/8,delta_hi/8))
    else:
        assert a>1 or b0<-1
        out['zero']=None
    return k,out

def rowgroup(k):return 'Archiv31' if len(k)==14 else k[0]
def compare(k):
    a=k+'-';b=k+'+'
    n,x,p,_,e=case(a);n2,y,p2,_,f=case(b)
    assert n2==n
    da=am(y)-am(x);dd=dm(n,y)-dm(n,x);rs=e+f
    assert dd>2*rs and abs(da)>4*rs
    split=[]
    for j in range(1,26):
        values=[]
        for z,h in ((x,e),(y,f)):
            m=10**j
            assert all(abs(round(t*m)-t*m)+m*h<Q(1,2) for t in z[7:10])
            values.append(contrast([round(t*m) for t in z[7:10]]))
        if values[0]!=values[1]:split.append(j)
    return dict(delta_D=around(dd,2*rs),delta_A=around(da,4*rs),
                ratio=interval(*divpos(da-4*rs,da+4*rs,dd-2*rs,dd+2*rs)),
                error_per_timestamp=around(abs(da)/8,rs/2),different_decimals=split)

def run(jobs):
    with Pool(jobs)as pool:rows=dict(pool.map(path,sorted(ref()),chunksize=1))
    pairs={k+str(n):compare(k+str(n)) for k in 'NFTUV' for n in (25,26)}
    assert len(rows)==51 and len(pairs)==10
    counts=collections.Counter(r['group'] for r in rows.values()if r['zero'])
    summary=dict(count=len(rows),sign=sum(r['A_same_sign'] for r in rows.values()),
                 zeros=sum(counts.values()),zero_groups=counts)
    for name in ('derivative_D','derivative_A','ratio'):
        low=min(Q(r[name][0])for r in rows.values())
        high=max(Q(r[name][1])for r in rows.values())
        summary[name]=interval(low,high)
    for name in ('c_upper','beta_upper','force_upper','derivative_error','weight_upper'):
        summary[name]=upper(max(Q(r[name])for r in rows.values()))
    for name in ('gap_lower','weight_lower'):
        summary[name]=lower(min(Q(r[name])for r in rows.values()))
    return dict(W=[2050,2052],radius=str(rho),summary=summary,paths=rows,pairs=pairs)
if __name__=='__main__':
    if not __debug__:raise SystemExit("Assertions erforderlich")
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,default=4,choices=range(1,9))
    ap.add_argument('--generate',action='store_true')
    opt=ap.parse_args()
    result=run(opt.jobs)
    print(result['summary'])
    contents=raw(result).encode()
    f=HERE/'antwort.json'
    if opt.generate:f.write_bytes(contents)
    assert f.read_bytes()==contents
    print("PASS 51 stetige Lastpfade und 10 Paarvergleiche")

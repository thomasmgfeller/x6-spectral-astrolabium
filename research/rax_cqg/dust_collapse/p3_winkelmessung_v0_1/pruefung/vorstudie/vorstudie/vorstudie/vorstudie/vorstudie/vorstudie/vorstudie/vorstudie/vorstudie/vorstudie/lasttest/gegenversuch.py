# SPDX-License-Identifier: Apache-2.0
"""Gegensinnige spätere Lasten bei 7 und 10 auf dem Leitfall V25−."""
from pathlib import Path
from math import floor,ceil
import sys,json

HERE=Path(__file__).resolve().parent
SOURCES=HERE.parent/'vorstudie'
if not (SOURCES/'h_modern.py').exists():SOURCES=HERE.parent/'X6_Gemeinsame_Historie'
sys.path.insert(0,str(SOURCES))
import h_modern as modern
from modellversuch import Q,Versuch,op,norm,basic,inv,dec,defect,K,Z
from modell import mv,force_der,controls,solve
from zertifikat import cert_product

def add(*x):return [sum(v)for v in zip(*x,strict=True)]
def times(v,a):return [b*a for b in v]
def delta(A,B):return [[u-v for u,v in zip(x,y,strict=True)]for x,y in zip(A,B,strict=True)]
def aug(q,x,v):
    y=x.copy()
    for i,h in zip(q.idx,v,strict=True):y[i]+=h
    return y
def gA(q,x,lam):
    g,A,B=basic(q.q,x,q.p,q.W)
    for i,H in enumerate(modern.PICK):
        g[i]-=H*(x[i+1]-q.x[i+1])
        A[i][i]-=H
    g[q.idx.index(10)]+=lam
    g[q.idx.index(7)]-=lam
    return g,A,B
def approx(A):
    return [list(map(Q,r)) for r in inv([list(map(dec,row))for row in A])]
def minus(x,y):return x[0]-y[1],x[1]-y[0]
def interval(x,r):return x-r,x+r
def observations(q,x,r):
    n=q.n
    c={(i,j):v for i,j,v in q.q.r}
    def J(i,j):
        a=x[j]-x[i];w=x[n+j]
        assert a>2*r and w>r
        return sorted((c[i,j]*(a-2*r)*(w-r),c[i,j]*(a+2*r)*(w+r)))
    a,b=J(16,18),J(16,19)
    assert min(a+b)>0
    share=(a[0]/(a[0]+b[1]),a[1]/(a[1]+b[0]))
    return dict(t16=interval(x[16],r),w16=interval(x[n+16],r),J2_16=J(2,16),J16_18=a,J16_19=b,R18=share)
def display(rows):
    return {k:[floor(a*10**24),ceil(b*10**24)] for k,(a,b) in rows.items()}
def run():
    if not __debug__:raise RuntimeError("Ohne Optimierung ausführen")
    q=Versuch('V25-',2042)
    x,_,_=q.state(modern.PICK)
    assert q.packet(x,modern.PICK)==json.loads((SOURCES/'vorstudie'/'beispiele'/'Kandidat.json').read_bytes())
    assert all((a,b) in q.q.E for a in (16,18,19) for b in (7,10))
    d=Q('1e-5')
    n=q.n
    assert n==25 and q.kr and q.e==Q('1e-62')
    rho=Q('1e-15')
    tip=Q('1e-47')
    G,A,B=gA(q,x,0)
    R=approx(A)
    ef=defect(R,A)
    nr=op(R)
    assert ef<Q('1e-90') and nr<55000 and q.q.L<640
    assert op(B)<500
    L=10**6
    param=nr*q.e*(op(B)+Q('1e-5')*L)
    e=[d*((i==10)-(i==7))for i in q.idx]
    v=times(mv(R,e),-1)
    av=delta(gA(q,aug(q,x,v),d)[1],A)
    Qv=times(mv(av,v),Q(1,2))
    b=times(mv(R,Qv),-1)
    ab=delta(gA(q,aug(q,x,b),d)[1],A)
    coeff=[G,add(mv(A,v),e),add(mv(A,b),Qv),mv(av,b),times(mv(ab,b),Q(1,2))]
    assert add(*coeff)==gA(q,aug(q,x,add(v,b)),d)[0]
    c=ef+op(cert_product(R,av))+op(cert_product(R,ab))+nr*(q.q.L*rho+L*q.e)
    beta=sum(norm(mv(R,u)) for u in coeff)+param
    zp=lambda r:aug(q,[Q(0)]*len(x),r)
    dx=[abs(l)+abs(m)+rho for l,m in zip(zp(v),zp(b))]
    gap=min(x[j]-x[i]-dx[i]-dx[j] for i,j in q.q.E)
    positive=min(x[n+i]-dx[n+i] for i in range(n) if i not in Z)
    upper=max(x[n+i]+dx[n+i] for i in range(n))
    P=norm(controls(x))+norm(force_der(zp(v)))+norm(force_der(zp(b)))+2*K*rho
    assert c<Q('1.14e-5') and beta<Q('1.54e-24') and beta+c*rho<rho and norm(v)+norm(b)+rho<Q("1e-5")
    assert gap>Q("0.0927") and positive>Q("2.14e-7") and upper<1 and P<Q("9.68e-8")
    views={0:observations(q,x,modern.RAD)}
    for s in (-1,1):
        y0=aug(q,x,add(times(v,s),b));y=y0[:]
        for _ in range(6):
            g,A1,_=gA(q,y,s*d)
            z=[Q(a[0]) for a in solve([list(map(dec,u)) for u in A1], [[-dec(t)]for t in g])]
            y=aug(q,y,z)
            for i in q.idx:y[i]=Q(round(y[i]*10**84),10**84)
            if norm(z)<Q("1e-63"):break
        near=norm(add(y,times(y0,-1)))
        g,A1,_=gA(q,y,s*d)
        be=norm(mv(R,g))+param
        assert near+tip<rho and be+c*tip<tip
        views[s]=observations(q,y,tip)
    change={k:minus(vals,views[-1][k])for k,vals in views[1].items()}
    assert all(a>0 or b<0 for a,b in change.values())
    assert change['t16'][1]<Q('-2.08e-15')
    assert change['w16'][1]<Q('-2.88e-8')
    assert change['J2_16'][0]>Q('5.19e-7')
    assert change['R18'][0]>Q('5.93e-9')
    return dict(case='V25-',W=2042,springs=modern.PICK,d=str(d),radius=str(rho),end_radius=str(tip),
                alpha_lt='1.14e-5',beta_lt='1.54e-24',max_P_lt='9.68e-8',unit='1e-24',
                outcomes={str(s):display(v)for s,v in views.items()},delta=display(change))
if __name__=='__main__':
    data=(json.dumps(run(),indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    file=HERE/'gegenversuch.json'
    if '--generate' in sys.argv:file.write_bytes(data)
    assert file.read_bytes()==data
    print('PASS  V25- | späteres Lastpaar 7,10 | 6 getrennte Anzeigen')

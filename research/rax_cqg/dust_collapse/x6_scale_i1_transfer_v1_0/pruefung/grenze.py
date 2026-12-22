# SPDX-License-Identifier: Apache-2.0
"""Einzelne Zulässigkeitsschwellen im geteilten Modell, nach der Vorhersage."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from teilung import *
from nachweis import tangente,diff,betrag
from intervalle import I
from wachstum import fmt
from sekanten import stern
def kritischer_wert(m,s,j,daten):
    T,r,q,H,b,free,E,t,w,origin,status,krit=daten
    assert status=='?'
    l,h=FENSTER[m]
    sp='w10' if m=='U' else 't8_9'
    assert all(lo(v,r)>0 for name,v in krit.items() if name!=sp)
    f=krit[sp]
    # In L ist 8 < 9 in der Zeitordnung zu prüfen. In U kippt das Gewicht bei 10.
    dx=[[diff(row,i)for i in range(len(T))]for row in T]
    vec=tangente(T,r,-1,Q(1),dx)
    df=diff(f,-1)
    err=Q()
    for i,(u,v)in enumerate(vec):
        g=diff(f,i)
        df+=g*((u+v)/2)
        err+=betrag(g,r)*(v-u)/2
    d=I(lo(df,r)-err,hi(df,r)+err)*2/(h-l)
    sig=1 if m=='U' else -1
    assert (sig*d).l>0
    def intervall(D,a,W):
        par={-1:(2*D-l-h)/(h-l),-2:a/A,-3:(W-2049)*100}
        u,e=iteration(T,r,q,par,steps=20,digits=49)
        p=sub(f,par|{i:x+sym(i)for i,x in enumerate(u)})
        return I(lo(p,e),hi(p,e))
    def ok(D,a=Q(),W=Q(2049)):
        v=intervall(D,a,W)
        assert v.l*v.h>0
        return v.l>0
    def teile(L,H,ext,anz):
        assert ext(L)<0<ext(H)
        for k in range(anz):
            mid=(L+H)/2
            if ext(mid)>0:H=mid
            else:L=mid
        return L,H
    op=Operator(T)
    pol=op.loese(4)
    assert all(sum(map(abs,v.values()))<l0*SKAL for v,l0 in zip(pol,r,strict=True))
    rem=max(a/l0 for a,l0 in zip(op.normen(pol),r,strict=True))/(1-q)
    err2=sum(betrag(diff(f,i),r)*u*rem for i,u in enumerate(r))
    z=Operator([f])
    terms={k:Q(v,z.den*SKAL**2)for k,v in z.bild(pol)[0].items()}
    def box(D):
        x=(2*D-l-h)/(h-l)
        terms2={}
        for k,v in terms.items():
            terms2[k//32]=terms2.get(k//32,0)+v*x**(k%32)
        c=terms2[0]
        w=err2+sum(abs(v)for k,v in terms2.items() if k)
        return sig*I(c-w,c+w)
    print('Rand',m,s,j,*[(float(box(x).l),float(box(x).h),ok(x))for x in (l,h)],flush=True)
    assert box(l).l<0 and box(h).h>0
    aa=teile(l,h,lambda x:box(x).h,26)[0] if box(l).h<0 else l
    bb=teile(l,h,lambda x:box(x).l,26)[1] if box(h).l>0 else h
    L,H=teile(l,h,lambda x:sig*(1 if ok(x)else -1),38)
    grid=10**10
    bounds=[Q(L*grid//1,grid),Q(H*grid//1+1,grid)]
    assert ok(bounds[0])!=ok(bounds[1])
    print('Schwelle',m,s,j,sp,'Ableitung',float(d.l),float(d.h),'alle',float(aa),float(bb),'a=0 W=2049',*[fmt(v,10)for v in bounds],flush=True)
    return ok,dict(merkmal=sp,steigend=sig>0,fest=[fmt(v,10)for v in bounds],alle=[fmt(Q(aa*grid//1,grid),10),fmt(Q(-((-bb*grid)//1),grid),10)])
if __name__=='__main__':
    for m,s,j in [('U',-1,4),('L',1,4),('U',1,3)]:
        t=dbox(m,s,j)
        ok,res=kritischer_wert(m,s,j,t)
        print(m,s,j,sum(ok(*a)for a in raster(m)))

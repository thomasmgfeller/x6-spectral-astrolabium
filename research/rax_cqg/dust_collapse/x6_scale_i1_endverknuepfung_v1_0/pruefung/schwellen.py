# SPDX-License-Identifier: Apache-2.0
"""Wechsel der Zulässigkeit. Zeiten 8 bis 10 werden in Produktkoordinaten getestet."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordnung import Q, Z, Poly, GRENZEN, sub, sym, lo, hi, iteration, decimal
from boxen import aufbau15
from nachweis import tangente, diff, betrag
from intervalle import I
def rand(typ,daten):
    T,r,q,H,b,free,E,t,w,origin,_=daten
    l,h=GRENZEN[typ]
    u=typ=='U'
    assert all(w[i]=={} if i in Z else
       hi(w[i],r)<1 and (u and i==10 or lo(w[i],r)>0) for i in range(26))
    def den(i):return w[i] if i in (8,9,10) else Poly(1)
    def dist(i,j):return t[j]*den(i)-t[i]*den(j)
    for i,j in E:
        if not u and (i,j) in ((8,9),(8,10)):continue
        assert lo(dist(i,j),r)>0,(typ,i,j)
    assert (8,9) in E and (9,10) in E
    f=w[10] if u else dist(8,9)
    dx=[[diff(p,i) for i in range(len(T))] for p in T]
    vec=tangente(T,r,-1,Q(1),dx)
    df=diff(f,-1)
    err=Q()
    for i,(a0,b0) in enumerate(vec):
        g=diff(f,i)
        df+=g*((a0+b0)/2)
        err+=betrag(g,r)*(b0-a0)/2
    d=I(lo(df,r)-err,hi(df,r)+err)*2/(h-l)
    def schnitt(D):
        z=sub(f,{-1:(2*D-l-h)/(h-l)})
        return I(lo(z,r),hi(z,r))
    a,b,dl,dh={
        'L': ('1944.76','1945.33','-2.78e-6','-2.31e-6'),
        'B': ('1913.18','1916.33','3.59e-7','3.79e-7'),
        'U': ('1940.99967','1940.99976','.77169','.77171')}[typ]
    a,b=Q(a),Q(b)
    sig=-1 if typ=='L' else 1
    assert l<a<b<h and Q(dl)<d.l<=d.h<Q(dh)
    assert (d*sig).l>0 and (sig*schnitt(a)).h<0 and (sig*schnitt(b)).l>0
    assert schnitt(Q(1941)).l>0
    # Für a=0, W=2049 werden zusätzlich zwei eng benachbarte Belegpunkte berechnet.
    def wert(D):
        params={-1:(2*D-l-h)/(h-l),-2:Q(0),-3:Q(0)}
        y,e=iteration(T,r,q,params,steps=20,digits=50)
        ff=sub(f,{**params,**{i:yi+sym(i)for i,yi in enumerate(y)}})
        result=sig*I(lo(ff,e),hi(ff,e))
        assert result.l*result.h>0
        return result.h>0
    left,right=a,b
    assert not wert(left) and wert(right)
    for _ in range(34):
        m=(left+right)/2
        if wert(m):right=m
        else:left=m
    assert right-left<Q('2e-10')
    print('PASS',typ,'Schwelle in',float(a),float(b),'Steigung zwischen',dl,'und',dh)
    print('Bei a=0 und W=2049 liegt die Schwelle zwischen',decimal(Q(left*10**10//1,10**10),10),
          'und',decimal(Q(right*10**10//1+1,10**10),10))
if __name__=='__main__':
    for typ in 'LBU':rand(typ,aufbau15(typ,1,(11,) if typ=='U' else (13,)))

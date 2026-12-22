# SPDX-License-Identifier: Apache-2.0
"""Globale Hilfsiteration für eine einzelne Präparation, ohne Antworttafel.
Die Rechenschritte sind keine Ereignisse der kausalen Ordnung.
"""
from pathlib import Path
import sys
from functools import lru_cache
from math import lcm
if not __debug__: raise RuntimeError("Ohne -O ausführen.")
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'old')]
from schalter import schalte,GRENZEN
from entwurf import (aufbau,spez,relation,M,S,C,Z,tau,Q,Poly,sym,lo,hi,
                     transform,propose,bounds)
A=Q('1.5e-9')
DW=Q('.01')
K=2*S

def sub(p,repl):
    out=Poly()
    for key,c in p.items():
        v=Poly(c)
        for i in key:
            v*=repl[i] if i in repl else sym(i)
        out+=v
    return out

def metriken(T,r):
    assert len(T)==len(r) and min(r)>0
    m=q=Q(0)
    for f,u in zip(T,r,strict=True):
        a,b,c=bounds(f,r)
        m=max(m,(a+b+c)/u)
        q=max(q,(b+2*c)/u)
    return m,q

@lru_cache(None)
def modell(s):
    # Ausgangspunkt aus den F-Zeilen. Er enthält keine freien Gewichte.
    ref,base,free,E=aufbau(s)
    n=len(base)//2
    assert all(base[i]==0 for i in free if i>=n or i in (8,9,10))
    T=n-1
    # Die Ordnung ergibt sich aus dem gemeinsamen Stamm und der Kinderzahl.
    stamm={(i,j) for i,j in relation(25,M)[0] if i<23 and j<23}
    eltern={4,5,6,21}
    past=eltern|{i for i,j in stamm if j in eltern}
    kinder=set(range(23,23+(3+s)//2))
    assert E==stamm|{(i,j) for i in past for j in kinder}|{(i,T) for i in past|kinder}
    assert len(free)==2*n-17 and T==23+len(kinder)
    D=sym(-4)
    a=A*sym(-5)
    p={15:Poly(),17:(a-D/(C*10**6))/2,20:(a+D/(C*10**6))/2,22:-a}
    assert sum(p.values())==Poly() and (p[20]-p[17])*C==D/10**6
    z=list(map(Poly,base))
    for i,h in zip(Z,tau['H']['32'],strict=True):
        z[i]=Q(h)+p[i]/K
    for k,j in enumerate(free):z[j]+=sym(k)
    t,w=z[:n],z[n:]
    assert all(w[i]==Poly() for i in Z)
    assert t[15]==Poly(Q('196609/65536')) and t[20]-t[17]==D/(C*K*10**6)
    F={j:Poly(19) for j in (4,5,6,11,12,13,14,16,18,19,21,*range(23,T))}
    J={i:Poly() for i in range(T) if i not in (8,9,10)}
    for i,j,num in relation(n,M)[1]:
        c=Q(num,C)
        if j in F:F[j]+=c*(t[j]-t[i])*(t[j]-t[i])
        if i not in J:
            assert j not in J
            continue
        f=c*(t[j]-t[i]*w[j]) if j in (8,9,10) else c*w[j]*(t[j]-t[i])
        J[i]+=f
        if j in J: J[j]-=f
    for j in range(3): J[j]-=sym(j-3)
    J[3]+=1+DW*sym(-6)-S*(t[3]-Q(19,6))
    J[7]-=S*(t[7]-7)
    for i in Z:J[i]-=p[i]
    H=list(F.values())+list(J.values())
    assert [sub(row,{-6:0,-5:0}) for row in H]==ref
    return H,transform(H),base,free,E

@lru_cache(None)
def familie(mode,s):
    H,B,b,free,E=modell(s)
    l,h=GRENZEN[mode]
    p0=schalte(mode,l,s,0)[:3]
    p1=schalte(mode,h,s,0)[:3]
    args={i:(x+y+(y-x)*sym(-1))/2 for i,x,y in zip(range(-4,0),(l,*p0),(h,*p1),strict=True)}
    args.update({-5:sym(-2),-6:sym(-3)})
    HH=[sub(p,args) for p in H]
    T=[sub(p,args) for p in B]
    assert [sub(p,{-2:0,-3:0}) for p in HH]==spez(aufbau(s)[0],mode,s)
    r=[v*Q(10001,10000) for v in propose(T)]
    m,q=metriken(T,r)
    assert m<Q('.801') and q<Q('.50'), (m,q)
    return T,r,m,q,HH,b,free,E

def iteration(T,r,q,parameter,steps=28,digits=76):
    """Ganzzahlig gerundete Iteration, danach ungerundetes Residuum."""
    exact=[sub(row,parameter) for row in T]
    den=lcm(*(x.denominator for p in exact for x in p.values()))
    terms=[[(key,int(c*den)) for key,c in p.items()] for p in exact]
    scale=10**digits
    keys=set().union(*exact)
    assert all(len(k)<=2 and all(i>=0 for i in k) for k in keys)
    def image(v):
        mon={k:(scale**2 if not k else v[k[0]]*(scale if len(k)==1 else v[k[1]])) for k in keys}
        return [sum(c*mon[k] for k,c in row) for row in terms]
    v=[0]*len(T)
    for _ in range(steps):
        v=[(2*h+den*scale)//(2*den*scale) for h in image(v)]
    u=[Q(j,scale) for j in v]
    assert all(abs(j)<l for j,l in zip(u,r,strict=True))
    res=[abs(Q(h,den*scale**2)-j) for j,h in zip(u,image(v),strict=True)]
    e=max(j/l for j,l in zip(res,r,strict=True))/(1-q)
    return u,[e*l for l in r]

def punkt(mode,D,s,variante=0,a=Q(0),kappa=0,*,stellwert=None):
    *_,W=schalte(mode,D,s,variante)
    W=W-kappa*a if stellwert is None else Q(stellwert)
    if abs(W-2049)>DW or abs(a)>A:raise ValueError("Ausserhalb der Box")
    l,h=GRENZEN[mode]
    parameter={-1:(2*D-l-h)/(h-l),-2:a/A,-3:(W-2049)/DW}
    T,r,m,q,_,base,free,E=familie(mode,s)
    v,err=iteration(T,r,q,parameter)
    n=len(base)//2
    result=[(v[free.index(n+j)],err[free.index(n+j)]) for j in (16,19)]
    return W,result

def decimal(x,n=15):
    z=round(x*10**n)
    return ('-' if z<0 else '')+str(abs(z)//10**n)+'.'+str(abs(z)%10**n).zfill(n)
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('modus',choices=list('LBU'))
    ap.add_argument('D',type=Q)
    ap.add_argument('s',type=int,choices=(-1,1))
    ap.add_argument('--variante',type=int,default=0,choices=(0,1))
    ap.add_argument('--a',type=Q,default=Q(0))
    ap.add_argument('--ausgleich',action='store_true',help='W um -3650000*a ändern. Setzt Kenntnis von a voraus.')
    args=ap.parse_args()
    W,z=punkt(args.modus,args.D,args.s,args.variante,args.a,3650000 if args.ausgleich else 0)
    print('W =',W)
    for i,(val,eps) in zip((16,19),z,strict=True):
        print('w%d'%i,decimal(val,24),'Fehler vor Anzeigerundung <',(eps*10**70//1+1),'* 10^-70')

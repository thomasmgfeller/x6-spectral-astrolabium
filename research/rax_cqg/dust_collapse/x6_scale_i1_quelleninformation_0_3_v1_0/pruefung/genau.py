# SPDX-License-Identifier: Apache-2.0
"""Zweiseitige Fehlergrenze für das Modell und die Anzahl Nachrichten."""
from pathlib import Path
import sys
from math import lcm
from collections import defaultdict
if not __debug__: raise SystemExit("Ohne Optimierung starten.")
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'ref'/'lokal20'))
from fest import (S,Q,Poly,sym,schalte,sub,beweis,system,transform,normiere,
                  propose,metriken)
# Bivariate Polynome in x und u. Alle gespeicherten Korrekturen in Einheiten 1/B.
B=10**38
def feld(s):
    dc,ds=Q('1941.875'),Q('.875')
    D=dc+ds*sym(-1)
    a=Q('1.5e-9')*sym(-2)
    delta=Q(('8.96e-12' if s<0 else '5.05e-12'))
    M=list(schalte('L',dc,s,0)[:3])
    M[2]+=(Q('.00635995')+s*Q('.00004045'))*(D-dc)
    zz=-3+sym(35+s)
    e,c,f,t,w,h,x,sign=system(s,M,D,a,Q(2049),zz)
    assert h[-1]==t[e+1]+t[e+2]-16 and zz==sym(len(x))-3
    h.append(t[e+1]-(8-delta))
    x.append(Q())
    assert len(h)==len(x)==36+s
    assert h[-2]-h[-1]==t[e+2]-(8+delta)
    # Dasselbe Zentrum und dieselben Radien wie in I1.20, einschliesslich
    # der dritten Eingabe. Erst bei der Auswertung wird sie auf null gesetzt.
    h[-1]+=Q('1e-14')*sym(-3)
    h0=[Poly({k:v for k,v in p.items() if all(i>=0 for i in k)}) for p in h]
    L,_,_,_=beweis(h0,x,len(x))
    y=[L[i].get((),Q()) for i in range(len(x))]
    U=transform(normiere(h,y))
    center=[Poly(v)+Poly({k:a for k,a in row.items() if len(k)==1 and k[0]<0})
            for v,row in zip(y,U,strict=True)]
    F=transform(normiere(h,center))
    r=propose(F)
    m,q=metriken(F,r)
    assert m<Q('.801') and q<Q('.00028') and min(r)>0
    A=zz-1+t[3]+(9-t[2])/8
    assert A.get((len(F)-1,))==1+Q(1,S)
    A=sub(A,{len(F)-1:center[-1]})
    A=sub(A,{-3:Q()})
    assert set(A)<={(),(-1,),(-2,)}
    return F,r,q,A

def ganzzahlzeilen(F):
    rows=[]
    for p in F:
        assert all(len(k)<=2 and min(k,default=0)>=-3 for k in p)
        b=lcm(*(v.denominator for v in p.values()))
        rows.append((b*B*B,[(key,int(c*b)*B**(2-len(key))) for key,c in p.items() if -3 not in key]))
    return rows

def phi(rows,v):
    args={**dict(enumerate(v)),-1:{(1,0):B},-2:{(0,1):B}}
    def terms(key):
        if not key: return {(0,0):1}
        if len(key)==1: return args[key[0]]
        assert len(key)==2
        if key not in cache:
            ret=defaultdict(int)
            for (i,j),c in args[key[0]].items():
                for (k,l),d in args[key[1]].items():
                    ret[i+k,j+l]+=c*d
            cache[key]=ret
        return cache[key]
    cache={}
    for den,row in rows:
        d=defaultdict(int)
        for key,c in row:
            for ij,value in terms(key).items():d[ij]+=c*value
        yield den,d

def kompakt(s,order=5):
    F,r,q,A=feld(s)
    rows=ganzzahlzeilen(F)
    v=[{} for _ in r]
    for step in range(6):
        v=[{ij:round(Q(a*B,den)) for ij,a in z.items() if sum(ij)<=order} for den,z in phi(rows,v)]
    assert all(Q(sum(map(abs,p.values())),B)<h for p,h in zip(v,r,strict=True))
    residual=[]
    for p,(den,z) in zip(v,phi(rows,v),strict=True):
        assert den%B==0
        for k,c in p.items():z[k]-=c*(den//B)
        residual.append(Q(sum(map(abs,z.values())),den))
    rho=max(a/b for a,b in zip(residual,r,strict=True))/(1-q)
    scale=Q(S+1,S)
    out=defaultdict(Q)
    for key,a in A.items():out[key.count(-1),key.count(-2)]+=a
    for ij,c in v[-1].items():out[ij]+=scale*Q(c,B)
    N=10**22
    co={k:round(N*c) for k,c in sorted(out.items()) if round(N*c)}
    E=scale*(residual[-1]+q*r[-1]*rho)+sum(abs(c-Q(co.get(k,0),N)) for k,c in out.items())
    sys.path.insert(0,str(ROOT))
    import kanal
    assert N==kanal.N and co==kanal.C[s] and S==kanal.S
    assert E<Q('6.3e-20')<Q('1e-18')
    # Halbe Endpunktdifferenz bei x=s und globale Lipschitzgrenze des Polynoms.
    M=Q(sum(j*abs(c) for (i,j),c in co.items()),N)
    R=Q(sum(s**i*c for (i,j),c in co.items() if j%2),N)
    TOL=Q('1e-11')
    eps=Q('1e-18')
    K=484997 if s<0 else 510554
    low,high=(Q('484996.673'),Q('484996.674')) if s<0 else (Q('510553.587'),Q('510553.589'))
    assert K-1<low<(R-eps)/TOL<=M/TOL<high<K
    assert eps+M/K<TOL
    assert eps+M/510554<TOL
    assert 2**18<K<2**19
    # Rundung der wahren Quelle vor der Zellenwahl, danach Begrenzung auf das Intervall.
    assert eps+M*(Q(1,2**19)+Q('7.6e-17')/kanal.A)<TOL
    assert eps+M/Q(2**19)<Q('9.739e-12')
    assert TOL/(S+1)<Q('4.769e-18')
    print('PASS N'+str(25+(s+1)//2),'| Gleichungen',len(F),'| Terme',len(co),
          '| Fehler < 6.3e-20 | exakt',K,'Nachrichten | 19 Bit',flush=True)
    return M
if __name__=='__main__':
    m1,m2=[kompakt(s) for s in (-1,1)]
    assert m1<m2 and m2<Q('5.105536e-6')
    print('PASS | Beide Zweige mit demselben Sender. Minimum 510554 Stufen für Fehler < 1e-11.')

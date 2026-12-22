# SPDX-License-Identifier: Apache-2.0
"""Stationäre Last und Zusatzimpuls. Rationale Einschliessungen über I1.12."""
from hashlib import sha256
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Bitte ohne -O starten.")
P = Path(__file__).resolve().parents[1]/'ref'
manifest = (P/'SHA256SUMS').read_bytes()
assert sha256(manifest).hexdigest() == '7b671e2a757105ba2330331e5ed3efea319a82f0a80df9cea9274ee5505b56bf'
for line in manifest.decode().splitlines():
    digest, path = line.split('  ', 1)
    assert sha256((P/path).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(P))
from kanal import (Q, I, h, dbox, spalten, teilen, diff, tangente, A, DW,
                   GRENZEN, lo, hi, fix, dsystem, sym, normiere)
from wachstum import S, TAU, quelle
from ordnung import iteration
from schalter import schalte
from entscheidung import FEST

U = Q(1,128)
assert (A,DW,h) == (Q('1.5e-9'),Q('.01'),Q(1,2**21))


def drin(z,a,b):
    assert Q(a) < z.l <= z.h < Q(b), (z,a,b)


def probe(m,n,c,t,w,T,r,q):
    """D=1941, a=0, W=2049, u=0. Rechne nochmals mit beiden Enden."""
    l,b = GRENZEN[m]
    d = Q(1941)
    par = {-1:(2*d-l-b)/(b-l), -2:Q(), -3:Q(), -50:Q()}
    z,e = iteration(T,r,q,par,steps=30,digits=90)
    point = {k:I(v) for k,v in par.items()}
    point.update({i:I(a-b,a+b).raster(10**65) for i,(a,b) in enumerate(zip(z,e,strict=True))})

    def wert(v):
        return sum((a*prod(point[i] for i in key) for key,a in v.items()), I(0)).raster(10**65)

    x,g = list(map(wert,t)),list(map(wert,w))
    for i in (8,9,10):
        x[i] = (x[i]/g[i]).raster(10**65)
    x.append(x[-1])
    g[-1:] = [I(h),I(h)]
    J,F = [I(0) for _ in x],[I(19) for _ in x]
    assert FEST.keys() <= c.keys()
    for (i,j),a in c.items():
        a += FEST.get((i,j),0)
        delta = x[j]-x[i]
        assert delta.l > 0
        f = a*g[j]*delta
        J[i] += f
        J[j] -= f
        F[j] += a*delta*delta
    J0,J1,J2,_,_,W = schalte(m,d,2*n-51,0)
    assert W==2049
    soll = {0:J0,1:J1,2:J2,3:S*(x[3]-Q(19,6))-1,7:S*(x[7]-7)}
    check = [F[i] for i in (4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1))]
    for i in (15,17,20,22):
        soll[i] = quelle(i,d,Q())
        check.append(x[i]-TAU[i]-soll[i]/(2*S))
    assert soll[20] == -soll[17] == d/(2*10**17)
    check.extend(J[i]-soll.get(i,0) for i in range(n-1) if i not in (8,9,10))
    assert all(-Q('1e-30') < y.l <= 0 <= y.h < Q('1e-30') for y in check)
    assert J[19].l <= 0 <= J[19].h and g[19].l > 0
    return (x[3],g[19],x[-1],J[-2],J[-1])


def lauf(m,n,j):
    s = 2*n-51
    T,r,q,eq,b,free,G,t,w,origin,status,krit = dbox(m,s,j)
    end = n-1
    delta,split = teilen(n,j)
    c = spalten(n+1,split)
    cols = [{i:c[i,k] for i in range(end) if c.get((i,k),0)} for k in (end,n)]
    assert status=='OK' and (cols[0]==cols[1])==(j==1)
    assert all(i not in col for i in (8,9,10) for col in cols)
    if delta:
        H,bb,ff,GG,z = dsystem(m,s,j)
        assert (bb,ff,GG)==(b,free,G) and normiere(H,origin)==eq
        ids = [i for i in range(end) if i not in (8,9,10)]
        for i,v in delta.items():
            H[len(H)-len(ids)+ids.index(i)] -= h*v*U*sym(-50)
        T,r,q,eq = fix(H,origin)
    assert q < Q('.06') and min(lo(v,r) for v in krit.values()) > 0
    assert all(lo(t[end]-t[i],r)>U for i,k in split if k in (end,n))
    dx = [[diff(v,i) for i in range(len(T))] for v in T]
    y = [I(*pair) for pair in tangente(T,r,-2,A,dx)]

    def da(v):
        assert all(len(k)<=1 for k in v)
        return sum((a*y[k[0]] for k,a in v.items() if k and k[0]>=0), I(v.get((-2,),Q())/A))

    pp = [h*sum(a*(t[i]-t[end]-sgn*U*sym(-50)) for i,a in col.items())
          for sgn,col in zip((1,-1),cols,strict=True)]
    if j==1:
        assert pp[0]-pp[1] == -2*h*sum(cols[0].values())*U*sym(-50)
    args = [t[3],w[19],t[end],*pp]
    bounds = [I(lo(v,r),hi(v,r)) for v in args]
    deriv = list(map(da,args))
    drin(bounds[0],'3.16666523','3.16666534')
    drin(bounds[1],'.00630','.00704')
    drin(deriv[0],'.00154','.001624')
    drin(deriv[1],'.2196','.2237')
    drin(deriv[2],'-174','-97')
    for k in (3,4):
        if n==25:
            drin(bounds[k],'9.53e-5','9.68e-5')
            drin(deriv[k],'-.002233','-.002220')
        elif j==1 or k==3:
            drin(bounds[k],'1.317e-5','1.331e-5')
            drin(deriv[k],'-.000187','-.000185')
        else:
            drin(bounds[k],'-1.059e-4','-1.041e-4')
            drin(deriv[k],'.002315','.002329')
    assert Q('.002329')*A < Q('3.5e-12')
    sample = probe(m,n,c,t,w,T,r,q)
    assert all(x.l <= z.l <= z.h <= x.h for x,z in zip(bounds,sample,strict=True))
    print(m,'N'+str(n),'D'+str(j),' | Reihenfolge t3, w19, T, Pi_A, Pi_B')
    for name,vec in [('Probe a=u=0',sample),('ganze Box',bounds),('Ableitung a',deriv)]:
        print(name,'×10^15',*(z.ints(10**15) for z in vec),flush=True)


if __name__=='__main__':
    for n,j in ((25,1),(26,1),(26,2)):
        for m in 'LBU':
            lauf(m,n,j)
    print('PASS | 9 Quader, 9 direkte Kontrollen, alle Ableitungen nach a')

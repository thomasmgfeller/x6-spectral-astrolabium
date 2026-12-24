# SPDX-License-Identifier: Apache-2.0
"""I1.20: Hilfsuhren vorgegeben, Z als freie Variable. Nur Standardbibliothek."""
from pathlib import Path
import sys
if not __debug__:
    raise SystemExit('Ohne -O starten.')
root = Path(__file__).resolve().parent.parent
R = root/'ref'
sys.path.insert(0, str(R/'lokal19'))
from lokal import (Q, S, H, Poly, sym, beweis, sub, lo, hi, schalte, Z,
                   transform, normiere, metriken, propose, system)
from monoton import I, uhren, quellen


def eindeutig(s, e, c, f, t, w, F, center, r):
    """Komponentenweiser Vergleich einer beliebigen zulässigen zweiten Lösung."""
    g = {k:v for k,v in c.items() if v}
    u, _ = uhren(s, g, f, I(-32,34), quellen(I('-1.5e-9','1.5e-9'), I(1941,'1942.75')/10**6))
    outside, weights = {}, set()
    def index(p):
        (ind,) = [k[0] for k in p if k and k[0]>=0]
        assert p == center[ind]+sym(ind)
        return ind
    for i in f:
        k = index(t[i])
        outside[k] = max(abs(u[i].h-lo(center[k],r)), abs(u[i].l-hi(center[k],r)))
    for i in w:
        if i in (0,1,2,3,7,*Z) or i>=e:
            continue
        k = index(w[i])
        assert 0<lo(center[k],r)<=hi(center[k],r)<1
        outside[k] = Q(1)
        weights.add(k)
    # Letzte Komponente ist Z+3. Der Vergleichswert liegt in [-29,37].
    n = len(center)
    assert -1 < lo(center[-1],r) <= hi(center[-1],r) < 1
    outside[n-1] = Q(38)
    B = []
    for row in F:
        coeff = [Q()]*n
        for key,v in row.items():
            ix = [i for i in key if i>=0]
            b = abs(v)
            if len(ix)==1:
                coeff[ix[0]] += b
            elif len(ix)==2:
                i,j = ix
                if j not in outside or i in weights:
                    i,j = j,i
                assert j in outside
                coeff[i] += b*outside[j]
                coeff[j] += b*r[i]
        B.append(coeff)
    # Positive ganzzahlige Skalierung als Vorschlag. Der Test darunter ist exakt.
    scale = [1]*n
    for _ in range(90):
        scale = [1+int(1.45*sum(float(b)*v for b,v in zip(row,scale))) for row in B]
    kappa = max(sum(b*v for b,v in zip(row,scale))/u for row,u in zip(B,scale))
    assert kappa < Q('.70')
    return kappa


def grenzen(p,r,a,b):
    assert Q(a)<lo(p,r)<=hi(p,r)<Q(b)


def minimax(s,F,r,q,A):
    """Rationale Ableitung von A3 nach alpha = a / (1,5 · 10^-9)."""
    assert A.get((len(F)-1,)) == 1+Q(1,S)
    assert all(i<0 or i==len(F)-1 for k in A for i in k)
    partial = []
    for row in F:
        # Grad <= 2. Nach Ableiten bleibt höchstens eine Korrektur übrig.
        assert all(len(k)<=2 for k in row)
        partial.append(sum(abs(v)*k.count(-2)*(r[k[-1]] if k[-1]>=0 else 1)
                           for k,v in row.items() if -2 in k))
    b = max(d/h for d,h in zip(partial,r))
    err = (partial[-1]+q*r[-1]*b/(1-q))*(1+Q(1,S))
    slope = A[(-2,)]
    l,h = ('4.84975e-6','4.84999e-6') if s<0 else ('5.10551e-6','5.10556e-6')
    assert Q(l)<slope-err<=slope+err<Q(h)
    intervals = (('0.22236206','0.22236214'),('0.22237176','0.22237184')) if s<0 else (
                 ('0.14103918','0.14103926'),('0.14104939','0.14104947'))
    for alpha,(a,b) in zip((-1,1),intervals):
        p = sub(A,{-1:Q(-1),-2:Q(alpha),-3:Q()})
        grenzen(p,r,a,b)
    print('  D 1941 | A3 bei alpha=-1,+1',intervals,'| E(A3) in',l,h, flush=True)


def test(s, getrennt):
    dc, ds = Q('1941.875'), Q('.875')
    D = dc+ds*sym(-1)
    a = Q('1.5e-9')*sym(-2)
    del0 = Q('8.96e-12' if s<0 else '5.05e-12') if getrennt else Q()
    delta = del0+Q('1e-14')*sym(-3)
    M = list(schalte('L',dc,s,0)[:3])
    M[2] += (Q('.00635995')+s*Q('.00004045'))*(D-dc)
    for k in (-1,0,1):
        targets = schalte('L',dc+k*ds,s,0)
        assert targets[-1]==2049
        assert all(sub(Poly(M[i]),{-1:Q(k)})==Poly(targets[i]) for i in range(3))
    # I1.19 enthält die Zeile U+V=16. Bei festem U ist nun auch V fest.
    zz = -3+sym(35+s)
    e,c,f,t,w,h,x,sign = system(s,M,D,a,Q(2049),zz)
    assert h[-1]==t[e+1]+t[e+2]-16 and zz==sym(len(x))-3
    assert t[3]==Q(19,6)+zz/S
    h.append(t[e+1]-(8-delta))
    x.append(Q())
    assert len(h)==len(x)==36+s
    assert h[-2]-h[-1]==t[e+2]-(8+delta)
    h0 = [Poly({k:v for k,v in p.items() if all(i>=0 for i in k)}) for p in h]
    L,_,_,_ = beweis(h0,x,len(x))
    y = [L[i].get((),Q()) for i in range(len(x))]
    U = transform(normiere(h,y))
    center = [Poly(v)+Poly({k:a for k,a in row.items() if len(k)==1 and k[0]<0})
              for v,row in zip(y,U,strict=True)]
    F = transform(normiere(h,center))
    r = propose(F)
    m,q = metriken(F,r)
    assert m<Q('.801') and q<Q('.00028') and 0<min(r)<=max(r)<Q('2.2e-7')
    shift = {i:val+sym(i) for i,val in enumerate(center)}
    t,w = ({i:sub(p,shift) for i,p in v.items()} for v in (t,w))
    z = sub(zz,shift)
    d = {i:w[i] if i in (8,9,10) else Poly(1) for i in t}
    A = z-1+t[3]+(9-t[2])/8
    for i in f:
        assert lo(sign[i]*sum(v*(t[i]-t[j]) for (j,k),v in c.items() if k==i),r)>0
    assert all(w[i]==Poly() for i in Z)
    assert all(Q('1e-7')<lo(v,r)<=hi(v,r)<1 for i,v in w.items() if i not in Z)
    grenzen(t[e],r,11,17)
    kappa = eindeutig(s,e,c,f,t,w,F,center,r)
    print('N'+str(e+1),'| delta-Zentrum x 1e14',del0*10**14,'+/- 1 |',len(h),
          'Zeilen | m < 0.801 | q < 0.00028 | kappa < 0.70',flush=True)
    if not getrennt:
        assert (7,10) in c
        assert hi(t[10]-w[10]*t[7],r)<Q('-.35')
        print('  Keine zulaessige Loesung | X10 - w10 t7 < -0.35',flush=True)
        return
    assert all(lo(t[j]*d[i]-t[i]*d[j],r)>Q('7e-6') for i,j in c)
    grenzen(z,r,*(('-2.835','-2.818') if s<0 else ('-2.917','-2.900')))
    grenzen(A,r,*(('.2069','.2227') if s<0 else ('.1254','.1414')))
    grenzen(t[e],r,*(('16.52','16.56') if s<0 else ('11.58','11.61')))
    minimax(s,F,r,q,A)
    # Erste Iteration bei den beiden zentralen, festen Versätzen.
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from frueh import C, regel
    y=einmal(A,F)
    kompakt=Poly({k:Q(val,10**15) for k,val in zip(KEYS,C[s],strict=True) if val})
    rundung=sum(map(abs,(y-kompakt).values()),Q())
    assert rundung<=Q('3e-15')
    fehler=rundung+q*r[-1]*(1+Q(1,S))
    assert fehler<Q('1e-11')
    # Prüfe die isolierte Auswertung einschliesslich der Umkehrung in t3.
    for i in range(-10,11):
        for j in range(-10,11):
            x,u=Q(i,10),Q(j,10)
            j2=schalte('L',dc+ds*x,s,0)[2]
            value,E,t3,et=regel(s,j2,u*Q('1.5e-9'))
            assert sub(kompakt,{-1:x,-2:u})==Poly(value)
            assert value==S*(t3-Q(19,6))-1+t3+(9-2-Q(32,S))/8
            assert fehler<=E==et*(S+1)==Q('1e-11')
            if u==0:
                alt=regel(s,j2)
                assert alt[0]==value and alt[1]==E+Q('4.84999e-6' if s<0 else '5.10556e-6')
    print('  PASS | 441 Kontrollen | Fehler mit a x 1e15 kleiner als',-(-fehler*10**15//1))

KEYS=((),(-1,),(-2,),(-1,-1),(-2,-1),(-2,-2))

def einmal(A,F):
    y=sub(A,{-3:Q(), len(F)-1:sub(F[-1],{-3:Q(),**dict.fromkeys(range(len(F)),Q())})})
    assert set(y)<=set(KEYS)
    return y

if __name__=='__main__':
    for getrennt in (True,False):
        for s in (-1,1):
            test(s,getrennt)

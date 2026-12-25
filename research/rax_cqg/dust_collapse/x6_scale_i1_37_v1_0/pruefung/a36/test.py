# SPDX-License-Identifier: Apache-2.0
"""I1.36 • Sensitivität gegenüber dem unbekannten Hilfsuhrenversatz."""
from pathlib import Path
import json
import sys

if not __debug__:
    raise SystemExit("Ohne Optimierung ausführen.")
R = Path(__file__).resolve().parents[1] / 'ref'
sys.path.insert(0,str(R/'ref/ref/ref/ref/ref/ref/lokal20'))
from fest import (Q, S, Poly, sym, beweis, sub, lo, hi, schalte, Z, transform,
                  normiere, metriken, propose, system, eindeutig, grenzen)


def box(s):
    # Aufbau aus fest.test (I1.20) wie in I1.33, nur die zulässigen Bänder.
    dc, ds = Q('1941.875'), Q('.875')
    D = dc+ds*sym(-1)
    a = Q('1.5e-9')*sym(-2)
    del0 = Q('8.96e-12' if s<0 else '5.05e-12')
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
    grenzen(z,r,-32,34)
    for i in f:
        assert lo(sign[i]*sum(v*(t[i]-t[j]) for (j,k),v in c.items() if k==i),r)>0
    assert all(w[i]==Poly() for i in Z)
    assert all(Q('1e-7')<lo(v,r)<=hi(v,r)<1 for i,v in w.items() if i not in Z)
    grenzen(t[e],r,11,17)
    assert eindeutig(s,e,c,f,t,w,F,center,r)<Q('.70')
    assert all(lo(t[j]*d[i]-t[i]*d[j],r)>Q('7e-6') for i,j in c)
    for j in (16,19):
        assert {i for i,k in c if k==j} == ({0,1,2,15} if j==16 else {0,1,2,15,16})
        assert sign[j]==-1 and j in f
    assert t[15] == t[2]+1 and not w[15]
    assert all(set(p)<={()} for i in (0,1,2,15) for p in (t[i],w[i]))
    assert all(-3 not in k for p in M for k in Poly(p))
    assert all(w[j] == shift[next(k[0] for k in w[j] if k and k[0]>=0)] for j in (16,19))
    print('N'+str(e+1),'|',len(h),'Zeilen | m<0.801 q<0.00028 kappa<0.70 | gleiche Eingangsfelder vor 16')
    return w, F, r, q


def point(w,F,r,q,d):
    param={-1:Q(-1),-2:Q(),-3:Q(d)}
    f = [sub(row,param) for row in F]
    grid=10**88
    v=[Q() for _ in F]
    def val(p):
        return sum(x*(v[k[0]] if k else 1)*(v[k[1]] if len(k)>1 else 1)
                   for k,x in p.items())
    for _ in range(7):
        step = list(map(val,f))
        dist = max(abs(x-y)/z for x,y,z in zip(v,step,r))/(1-q)
        if dist < Q("1e-15"):
            break
        v=[Q(round(x*grid),grid) for x in step]
        assert all(abs(x)<=z for x,z in zip(v,r))
    assert dist < Q('1e-15') and max(r)<Q('2.2e-7')
    result=[]
    for j in (16,19):
        i, = [k[0] for k in w[j] if k and k[0]>=0]
        center = val(sub(w[j],param))
        radius = r[i]*dist
        result.append((center-radius,center+radius))
        scale = 10**20
        print('  D=1941 a=0 eta=%+d w%d x 10^20 in' % (d,j),
              (center-radius)*scale//1, -(-(center+radius)*scale//1))
    return result


def secant(poly1,poly2):
    (x0,x1),(y0,y1) = poly1
    (X0,X1),(Y0,Y1) = poly2
    assert X0>x1 and Y0>y1
    return (Y0-y1)/(X1-x0), (Y1-y0)/(X0-x1)


def test(s):
    w,F,r,q = box(s)
    bounds = json.loads(Path(__file__).with_name('bounds.json').read_text())[str(25+(s+1)//2)]
    l,m,h = [point(w,F,r,q,d) for d in (-1,0,1)]
    left,right = secant(l,m),secant(m,h)
    low,high = ('-9.80e-13','-9.79e-13') if s<0 else ('-1.049e-12','-1.048e-12')
    assert Q(low)<left[0]-right[1]<=left[1]-right[0]<Q(high)
    print('  Sekante links minus rechts in',low,high)
    partial = []
    for row in F:
        assert all(len(k)<=2 and tuple(sorted(k))==k for k in row)
        partial.append(sum(abs(v)*k.count(-3)*(r[k[-1]] if k[-1]>=0 else 1)
                           for k,v in row.items() if -3 in k))
    b = max(d/h for d,h in zip(partial,r))
    for j in (16,19):
        i, = [k[0] for k in w[j] if k and k[0]>=0]
        slope = w[j].get((-3,),Q())
        err = partial[i]+q*r[i]*b/(1-q)
        low,high = bounds[str(j)]
        assert 0<Q(low)<slope-err<=slope+err<Q(high)
        a,b0 = l[0 if j==16 else 1]
        c,d = h[0 if j==16 else 1]
        assert Q(low)<(c-b0)/2<=(d-a)/2<Q(high)
        print('  PASS w%d | d/deta und halbe Spannweite in' % j,low,high)


if __name__=='__main__':
    for s in (-1,1):
        test(s)

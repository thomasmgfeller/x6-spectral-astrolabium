# SPDX-License-Identifier: Apache-2.0
"""I1.19 • Frühe Festlegung von Z und rationale Existenzprüfung dreier Enden."""
from pathlib import Path
from math import isqrt
import sys
if not __debug__: raise SystemExit('Ohne -O ausführen.')
R = Path(__file__).resolve().parent.parent/'ref'
sys.path.insert(0,str(R))
from zusatz import (Q, S, H, TAU, Poly, sym, beweis, grenzen, sub, lo, hi,
                    schalte, quelle, Z, transform, normiere, metriken, propose)
sys.path.insert(0,str(R/'ref'/'ref'/'ref'))
from auswahl import regel

def frueh(typ, s):
    """Nur die vorab festgelegte Rezeptvariante und die Schalterstellung."""
    assert s in (-1, 1) and typ in ("A", "B")
    return -3 + (Q(3-s, 24) if typ == "A" else Q(7-2*s, 50))


def interpolation(s, D):
    """Bei s und vorab mitgeteiltem D. In L kann D auch aus j₂ gewonnen werden."""
    return frueh('B',s)+(D-1941)*Q(4,7)*(frueh('A',s)-frueh('B',s))


def system(s, M, D, a, W, zz):
    """Stamm aus I1.15, drei neue Endspalten und sämtliche Originalzeilen."""

    e,c0,f,fix=regel(s)
    c={ij:x for ij,x in c0.items() if ij[1]<e}
    p={j:{i for i,k in c if k==j} for j in range(e)}
    top=[*range(23,e)]
    for j,g in enumerate((top,[2,17],[2,20]),e):
        v=set(g).union(*(p[i] for i in g))
        for i in v:c[i,j]=Q((1,-9,16,-8,0)[min(4,sum(i in p[k] for k in v))])
        assert 2 in v and not v.intersection((7, 8, 9, 10))
        assert set(g) == v-set().union(*(p[i] for i in v))
    aus=(8,9,10)
    t={0:Poly(0),1:Poly(1),2:Poly(2+Q(32,S)),3:Poly(Q(19,6))+zz/S,**{i:Poly(TAU[i])+quelle(i,D,a)/(2*S) for i in Z}}
    w={i:Poly(v) for i,v in fix.items() if i<e}
    wt=H/4
    w.update({e:Poly(H-2*wt),e+1:Poly(wt),e+2:Poly(wt)})
    assert w[e]+w[e+1]+w[e+2] == Poly(Q(1, 2**20))
    x=[]
    for j in range(e+3):
        if j not in t:t[j]=sym(len(x));x.append(Q(7) if j==7 else Q())
        if j not in w:w[j]=sym(len(x));x.append(Q())
    F={i:Poly(19) for i in f}
    J={i:Poly() for i in range(e) if i not in aus}
    for (i,j),v in c.items():
        if j in F:F[j]+=v*(t[j]-t[i])*(t[j]-t[i])
        if i not in J:continue
        h=v*(t[j]-w[j]*t[i]) if j in aus else v*w[j]*(t[j]-t[i])
        J[i]+=h
        if j in J:J[j]-=h
    for i,rr in enumerate(M):J[i]-=rr
    J[3]+=W-2048-zz
    J[7]-=S*(t[7]-7)
    for i in Z:J[i]-=quelle(i,D,a)
    eq=[*F.values(),*J.values(),t[e+1]+t[e+2]-16]
    sign={i:s if i==21 else 1 if i==11 or i>=23 else -1 for i in f}
    assert len(eq)==len(x)==35+s
    # Die Wurzelwahl liefert nur Newton-Startwerte. Der Boxbeweis prüft die Äste.
    u={i:v.get((),Q()) for i,v in t.items()}
    for j in f:
        sp={i:v for (i,k),v in c.items() if k==j and v}
        b=sum(v*u[i] for i,v in sp.items()); A=sum(sp.values()); C=19+sum(v*u[i]**2 for i,v in sp.items())
        d=10**60
        u[j]=(b+sign[j]*Q(isqrt((b*b-A*C)*d*d//1),d))/A if A else C/(2*b)
        x[next(iter(t[j]))[0]]=u[j]
    return e,c,f,t,w,eq,x,sign

def test(typ,s,zz):
    dc={'A':Q('1942.75'),'B':Q(1941),'C':Q('1941.875')}[typ]
    span=Q('.875') if typ=='C' else Q('.01')
    D=dc+span*sym(-1)
    if typ=='C':
        assert zz==interpolation(s,D)
        assert interpolation(s,1941)==frueh('B',s)
        assert interpolation(s,Q('1942.75'))==frueh('A',s)
    a=Q('1.5e-9')*sym(-2)
    M=list(schalte('L',dc,s,0)[:3])
    M[2]+=(Q('.00635995')+s*Q('.00004045'))*(D-dc)
    assert (M[2]-Q('.3585245')-s*Q('.0298695'))/(Q('.00635995')+s*Q('.00004045'))+1941==D
    for k in (-1,0,1):
        x=schalte('L',dc+k*span,s,0)
        assert x[-1]==2049
        assert all(sub(Poly(M[i]),{-1:Q(k)})==Poly(x[i]) for i in range(3))
    # Unabhängige Variation um die frühe Regel. Alle drei Parameter liegen in [-1,1].
    zz=zz+Q(1,10000)*sym(-3)
    e,c,f,t,w,eq,x,sign=system(s,M,D,a,Q(2049),zz)
    assert all(j>=-3 for row in eq for key in row for j in key)
    h0=[Poly({k:v for k,v in p.items() if all(i>=0 for i in k)}) for p in eq]
    L,rad,_,_=beweis(h0,x,len(x))
    y=[L[i].get((),Q()) for i in range(len(x))]
    lower=[grenzen(sub(t[i],L),rad,18) for i in range(e,e+3)]

    # Affine erste Näherung auf dem ganzen Parameterwürfel und rationaler Boxbeweis.
    U=transform(normiere(eq,y))
    center=[Poly(v)+Poly({k:a for k,a in row.items() if len(k)==1 and k[0]<0})
            for v,row in zip(y,U,strict=True)]
    F=transform(normiere(eq,center))
    r=propose(F)
    m,q=metriken(F,r)
    assert m<Q('.801') and 0<min(r)<=max(r)
    if typ=='C':
        assert q<Q('8.5e-6') and max(r)<Q('6.3e-10')
    else:
        assert q<Q('5.6e-7') and max(r)<Q('3.1e-12')
    shift={i:val+sym(i) for i,val in enumerate(center)}
    t,w=({i:sub(p,shift) for i,p in v.items()} for v in (t,w))
    d={i:w[i] if i in (8,9,10) else Poly(1) for i in t}
    assert all(w[i]==Poly() for i in Z)
    assert all(Q('1e-7')<lo(v,r)<=hi(v,r)<1 for i,v in w.items() if i not in Z)
    assert all(lo(t[j]*d[i]-t[i]*d[j],r)>Q('3e-6') for i,j in c)
    assert all(lo(sign[i]*sum(v*(t[i]-t[j]) for (j,k),v in c.items() if k==i),r)>0
               for i in f)
    l,h=(Q('16.52'),Q('16.56')) if s<0 else (Q('11.58'),Q('11.61'))
    assert l<lo(t[e],r)<=hi(t[e],r)<h
    assert 8-Q('1e-11')<lo(t[e+1],r)<=hi(t[e+1],r)<8
    assert 8<lo(t[e+2],r)<=hi(t[e+2],r)<8+Q('1e-11')
    print('PASS',typ,'N'+str(e+1),len(eq),'Zeilen | 10^18 Untergrenzen am Mittelpunkt',
          'T, T17, T20',*lower,flush=True)


if __name__=='__main__':
    plan=[(typ,s,frueh(typ,s)) for typ in ('A','B') for s in (-1,1)]
    plan+=[('C',s,interpolation(s,Q('1941.875')+Q('.875')*sym(-1))) for s in (-1,1)]
    assert Q(2,10000*S)==Q('9.5367431640625e-11')
    for fall in plan:
        test(*fall)

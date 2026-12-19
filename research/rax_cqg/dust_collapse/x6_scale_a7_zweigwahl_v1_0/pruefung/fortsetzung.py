# SPDX-License-Identifier: Apache-2.0
"""Parametrischer Einschluss über t8 bei sechs weiteren festgehaltenen Randdaten.
Koeffizienten der vorkonditionierten Gleichung über Q, ohne Finite-Differenzen."""
from pathlib import Path
import sys, json
from fractions import Fraction as Q
from itertools import permutations
from collections import defaultdict
BASE=Path(__file__).resolve().parent/'basis'
sys.path.insert(0,str(BASE))
import zweige as z
from transfer import Box, decimal, report
if not __debug__: raise RuntimeError('Ohne -O ausführen')
dr=Q('1e-7')
K,h,ep=z.K,z.H,z.eps
def hessian(poly,eq,free):
    """Nur kubische Terme der Wirkung. Spalten 0..m-1 freie Felder, m entspricht t8."""
    d=defaultdict(lambda:defaultdict(Q))
    index={k:i for i,k in enumerate(free+[8])}
    rows={k:i for i,k in enumerate(eq)}
    for mon,a in poly.items():
        assert len(mon)<=3
        if len(mon)==3 and a:
            for r,i,j in permutations(mon):
                if r in rows and i in index and j in index:
                    d[index[i],index[j]][rows[r]]+=a
    return d

def box(x,r):
    return Box(x-r,x+r)

def check(case,points):
    n,sg=case['N'],case['s']
    pol,b,eq,free,c=z.system(n,sg,case['edge'])
    assert len(b)==7 and b[8]==Q('8.55')
    # Dasselbe Zentrum und dieselben Radien für alle drei Polynome.
    center=case['id'].rsplit('_',1)[0]+'_+0'
    x=list(map(Q,points[center]))
    assert all(x[i]==v for i,v in b.items())
    _,g,M,_=z.kw.ableiten(pol,x)
    m=len(free)
    assert m==len(eq) and all(j in free for j in [17,20,n+16,n+18,*range(2*n,2*n+4)])
    A=[[M[i][j] for j in free] for i in eq]
    assert 8 not in free
    B,scale=z.preconditioner(A)
    H=hessian(pol,eq,free)
    f0=[g[i] for i in eq]
    a8=[M[i][8] for i in eq]
    D=[Q(1,1000) if j<n else Q(1,100) if n+23<=j<2*n else Q(1) for j in free]+[Q(1)]
    q=e=v0=eta=Q()
    v={8:Q(1)}
    for k,row in enumerate(B):
        v[free[k]]=-z.dot(row,a8)/scale
        v0=max(v0,abs(v[free[k]])/D[k])
        e=max(e,abs(z.dot(row,f0))/(scale*D[k]*dr))
        err=sum(abs(int(k==j)-z.dot(row,col)/scale)*D[j] for j,col in enumerate(zip(*A)))/D[k]
        eta=max(eta,err)
        curvature=sum(abs(sum(row[i]*coeff for i,coeff in terms.items()))*D[l]*D[r]
                      for (l,r),terms in H.items())/(scale*D[k])
        q=max(q,err+curvature*dr)
    assert eta<1 and e+v0+q<1
    # y'=v+E(y',1), ||E||<=q. Der Vorfaktor der Fehlergrenze ist 1.
    X=list(map(Box,x)); V=[Box(0) for _ in x]; X[8]=box(b[8],dr);V[8]=Box(1)
    for i,j in enumerate(free):
        X[j]=box(x[j],dr*D[i]);V[j]=box(v[j],q*D[i])
    assert min((X[j]-X[i]).lo for i,j in c)>Q('.08')
    assert all(0<X[n+i].lo<=X[n+i].hi<1 for i in range(n) if i not in z.kw.Z)
    assert all(X[n+i].bound()==0 for i in z.kw.Z)
    # x ist auf jedem Ast das neutrale Zentrum. Für eine wirkliche Lösung
    # gilt wegen der Einwärtsabschätzung bereits ||y-x||_D <= dr*(e+v0+q).
    pmax=max(abs(x[i]) for i in range(2*n,2*n+4))+dr*(e+v0+q)
    assert pmax<Q('2.5e-8')
    assert x[17]==x[20] and x[2*n+1]==x[2*n+2]
    assert all(abs(Q(a)-u)<dr*d for a,u,d in
               ((points[case['id']][j],x[j],D[k]) for k,j in enumerate(free)))
    # Die beiden Quellenzeilen stimmen ausser am Leser überein.
    coeff={j:(a+c[20,j])/2 for (i,j),a in c.items() if i==17}
    assert {j for i,j in c if i==20}==set(coeff)
    assert all(c[17,j]==c[20,j] for j in coeff if j!=18)
    assert coeff[18]==1-ep/2 and c[20,18]-c[17,18]==sg*ep
    w=X[n+18];u=X[18]-(X[17]+X[20])/2
    w1=V[n+18];u1=V[18]-(V[17]+V[20])/2
    b1=K+sum(a*X[n+j] for j,a in coeff.items())
    b2=sum(a*V[n+j] for j,a in coeff.items())
    assert b1.lo>0
    # Exakte Impulsvariation ergibt engere Schranken für die Quellenzeiten.
    dpi=V[2*n:]
    va=(dpi[1]+sum(dpi))/K
    vb=(dpi[2]+sum(dpi))/K
    vm=(va+vb)/2
    for u0 in (va,vb,vm):
        assert Q('-3.87e-8')<u0.lo<=u0.hi<Q('-3.83e-8')
    # Gegenprobe des gesamten quadratischen Tensors an einer echten Boxecke.
    delta=[dr*d*(-1)**k for k,d in enumerate(D)]
    y=x.copy()
    for j,d in zip(free+[8],delta):y[j]+=d
    _,g2,M2,_=z.kw.ableiten(pol,y)
    change=defaultdict(Q)
    for (i,j),terms in H.items():
        for r,k in terms.items():change[r,i]+=k*delta[j]
    for r,row in enumerate(eq):
        for col,j in enumerate(free+[8]):
            assert M2[row][j]-M[row][j]==change[r,col]
        assert g2[row]-g[row]==sum((M2[row][j]+M[row][j])*u0/2 for j,u0 in zip(free+[8],delta))
    gap=ep*w*u/b1
    # Auch bei Nullteilung ist die Schwelle streng überschritten.
    assert gap.lo>h and gap.hi<2*u.lo
    mag=K*gap
    dm=K*ep*((w1*u+w*u1)/b1-w*u*b2/(b1**2))
    assert dm.lo>Q('5.996e-14') and dm.hi<Q('6.026e-14')
    assert Q('.24335')<V[n+16].lo<=V[n+16].hi<Q('.24406')
    assert Q('.04123')<w1.lo<=w1.hi<Q('.04144')
    assert Q('-5.26e-7')<V[18].lo<=V[18].hi<Q('-4.27e-7')
    assert Q('1.0468')*h<gap.lo<=gap.hi<Q('1.0608')*h
    assert q<Q('4.77e-5') and e<Q('1.01e-7') and v0<Q('.245') and eta<Q('5e-75')
    assert Q('1e-22')/(Q('5.996e-14')*dr)<Q('0.01668')
    # Unabhängige Einschliessung jeder Intervallgrenze mit dem alten Punktlöser.
    ends=[]
    for sign in [-1,1]:
        edge=case['edge'].copy()
        edge[0]=str(b[8]+sign*dr)
        y,meta=z.solve(n,sg,edge,start=list(map(Q,points[case['id']])))
        assert meta['valid']
        assert all(abs(y[j]-x[j])+z.R<dr*D[k] for k,j in enumerate(free))
        ends.append((abs(y[2*n+2]-y[2*n+1]),(y[17]+y[20])/2,y[n+16]))
    slopes=[]
    for i,bound in enumerate([dm if sg else None,vm,V[n+16]]):
        if bound is None:
            assert ends[0][i]==ends[1][i]==0
            slopes.append(['0','0'])
            continue
        sec=box(ends[1][i]-ends[0][i],4*z.R)/(2*dr)
        assert bound.lo<=sec.lo<=sec.hi<=bound.hi
        slopes.append(report(sec))
    return dict(id=case['id'],q=decimal(q,True),e=decimal(e,True),v=decimal(v0,True),
                eta=decimal(eta,True),critical_over_h=report(gap/h),
                possible_absP=report(mag) if sg else ['0','0'],
                d_absP=report(dm) if sg else ['0','0'],d_w16=report(V[n+16]),d_w18=report(w1),
                d_m=report(vm),d_t17=report(va),d_t20=report(vb),Sekanten_absP_m_w16=slopes,d_t3=report(V[3]),d_t18=report(V[18]), dD=report(u1),
                pi_max=decimal(pmax,True))

def run():
    cases=json.loads((BASE/'Zweige.json').read_bytes())
    points=json.loads((BASE/'Zentren_neu.json').read_bytes())
    results=[check(c,points) for c in cases if c['valid'] and c['mode']==7]
    assert len(results)==15 and dr==Q('1e-7')
    groups={}
    for c in cases:
        if not c['valid'] or c['mode']!=7: continue
        assert c['id'].endswith(f"_{c['s']:+d}")
        groups.setdefault(c['id'].rsplit('_',1)[0],{})[c['s']]=c['edge']
    assert len(groups)==5 and all(set(d)=={-1,0,1} and d[-1]==d[0]==d[1] for d in groups.values())
    return dict(t8=['8.5499999','8.5500001'],studien=results)

if __name__=='__main__':
    for a in run()['studien']:print(a)

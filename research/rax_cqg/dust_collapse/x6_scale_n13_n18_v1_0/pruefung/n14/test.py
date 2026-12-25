# SPDX-License-Identifier: Apache-2.0
"""N14. Anschluss am Differenzkanal. Ausschliesslich rationale Rechnungen."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy

if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")
src=Path(__file__).resolve().parents[1]/'ref/ref/ref/a36/test.py'
r=runpy.run_path(str(src))
S=r['S']
P=r['Poly']
x=r['sym'](-1)
y=r['sym'](-2)
D=Q('1941.875')+Q('.875')*x
a=Q('1.5e-9')*y
dmin,dmax=Q(1941),Q('1942.75')
wt=Q(1,2**22)
assert S==2**21
def gap(D):
    return D/(2*S*10**17)
def bound(v,scale):
    return (v[0]*scale//1,-(-v[1]*scale//1))
bands={}
for s,k in ((-1,896),(1,505)):
    # Re-establish I1.36 box and verify the terminal columns symbolically.
    import inspect
    assert "Q('8.96e-12' if s<0 else '5.05e-12')" in inspect.getsource(r['box'])
    assert Q(k,10**14)==Q('8.96e-12' if s<0 else '5.05e-12')
    r['box'](s)
    M=r['schalte']('L',Q('1941.875'),s,0)[:3]
    e,C,_,t,w,*_=r['system'](s,M,D,a,Q(2049),r['sym'](-3))
    u,v=e+1,e+2
    assert w[u]==w[v]==P(wt)
    for j,p in ((u,17),(v,20)):
        assert {i:z for (i,l),z in C.items() if l==j}=={0:-8,1:-9,2:1,p:1}
        assert not any(i==j for i,_ in C)
        assert t[p]==P(Q(39,8))+(a+(-1 if p==17 else 1)*D/10**17)/(4*S)
    assert t[20]-t[17]==gap(D)
    delta=(k+r['sym'](-4))/10**14
    J=lambda j,z: -wt*sum(b*(z-t[i]) for (i,l),b in C.items() if l==j)
    assert J(v,8+delta)-J(u,8-delta)==wt*(30*delta+gap(D))
    lo,hi=Q(k-1,10**14),Q(k+1,10**14)
    force=(wt*(30*lo+gap(dmin)),wt*(30*hi+gap(dmax)))
    assert 0 < force[0] < force[1]
    print('N'+str(u),'dI/ddelta x 10^24 in',bound(force,10**24))
    assert -gap(dmin)/30 < 0 < lo
    union=(gap(dmin)/(4*hi),gap(dmax)/(4*lo))
    allD=(gap(dmax)/(4*hi),gap(dmin)/(4*lo))
    assert union[0]<allD[0]<allD[1]<union[1]
    bands[u]=union
    print('N'+str(u),'(kappa/w-15/2) x 10^15, union',bound(union,10**15),
          'all D',bound(allD,10**15))
    checks=0
    # Centered differences of the pair sum, exact for a quadratic polynomial.
    for i,j,h in product((-1,0,1),repeat=3):
        parms={-1:Q(i),-2:Q(j)}
        def val(poly):
            z=r['sub'](poly,parms)
            assert set(z)<=set([()])
            return z.get((),Q())
        d=Q(k+h,10**14)
        G=gap(val(D))
        target=wt*(30*d+G)
        for shift in (Q(),wt*Q(15,2),wt*(Q(15,2)+G/(4*d))):
            def action(z):
                end={u:8-z,v:8+z}
                return (-wt/2*sum(b*(end[l]-val(t[p]))**2 for (p,l),b in C.items() if l in end)
                        -shift*(end[v]-end[u])**2/2)
            step=Q(1,10**16)
            assert (action(d+step)-action(d-step))/(2*step)==target-4*shift*d
            checks+=1
    print('N'+str(u),'exact differences',checks)
assert bands[25][1]<bands[26][0]
print('PASS N14 | free difference excluded, common linear return excluded | P3 HOLD')

# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import sys
from fractions import Fraction as Q
from itertools import product
if not __debug__: raise SystemExit('Ohne Optimierung starten')
r=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(r/'ref'),str(r/'ref/ref/bestand22'),str(r/'a26')]
import bestand as b, relais as R
import test as codec
from kanal import S,A,sende0,schalter2,vorhersage3
L=R.L
U=Q(1,8)
B=1+L
P=Q(19,6)-B
D0=P-Q('2.87')/S
bounds={-1:(Q('-2.835'),Q('-2.818')),1:(Q('-2.917'),Q('-2.900'))}
def choice(x,v,s):
    plan=schalter2(sende0(Q('1941.875')+Q('.875')*x,A*v),s)
    H,t,_=vorhersage3(plan)
    return H,t,plan.j2

for s in [-1,1]:
    b.zweig(s)
    e,c,f,t,w,*_=b.system(s,[0,0,0],1941,0,2049,-3)
    parents=lambda j:{i:k for (i,a),k in c.items() if j==a}
    assert parents(3)==parents(15)=={0:16,1:-9,2:1}
    assert w[15]==b.Poly() and w[3]==b.Poly(U)
    assert {j for j in t if parents(j)==parents(3)}=={3,15}
    lo,hi=(P+z/S for z in bounds[s])
    assert Q('.020829') < U*(lo-L) < U*(hi-L)<Q('.020830')
    assert max(abs(lo-D0),abs(hi-D0))*U<Q('3.1e-9')
    assert lo>D0*Q(31,32)
    print('N'+str(e+1),'| Bedarf bei 2 (Grenzen gerundet)',format(float(U*(lo-L)),'.13f'),format(float(U*(hi-L)),'.13f'))
    for i,j in product(range(-4,5),repeat=2):
        x,v=Q(i,4),Q(j,4)
        H,t3,j2=choice(x,v,s)
        assert lo<t3-B<hi
        a,h,jq=choice(*codec.get49(codec.send49(x,v)),s)
        assert abs(jq-j2)<Q('5.216e-12')
        assert abs(a-H)+Q('1e-18')<Q('1e-11')
        assert (h-t3)*(S+1)==a-H
        assert abs(h-t3)+Q('1e-18')/(S+1)<Q('4.77e-18')
        assert abs(choice(x,v,-s)[0]-H)>Q('.0655')
        ys=(R.richtung(x),R.richtung(v))
        for y in ys:
            g=tuple(Q(3,5)*z for z in y)+(Q(4*s,5),)
            assert sum(z*z for z in g)==1
            assert tuple(z*Q(5,3) for z in g[:2])==y and g[2]*5==4*s
print('PASS | 162 Entscheidungen und 324 dreidimensionale Richtungen')
# Vollständige Differenz auf 23 mit fixem Geräteparameter
x,y,w,v=map(b.var,[2,3,102,103])
T=y-x
for passive in [0,1]:
    E=w*L if passive else v*D0
    D=-E*T+(2*E-v*D0)*D0*Q(1,2)+v*T*T*Q(1,2)
    assert D==v*(T-D0)*(T-D0)*Q(1,2)+(v*D0-E)*(T-D0)
    for delta in [0,Q(1,10**8),-Q(1,10**8)]:
        h=U*(D0-L)*passive
        val={2:B,3:B+D0+delta,102:U,103:U}
        assert D.setze(val)==b.P(U*delta**2/2+h*delta)
        assert [D.d(i).setze(val) for i in val]==list(map(b.P,[-U*delta-h,U*delta+h,-passive*L*delta,delta**2/2+passive*D0*delta]))
    E0=U*L if passive else U*D0
    C=E0-U/2
    K=2*E0-U*D0
    assert C>Q('.4275')*K>0
    for i in range(129):
        F,V,*_=R.hub(Q(i,128))
        kinetic=R.MU*K*V**2/2
        assert C-kinetic>0
        assert U/2+kinetic+(C-kinetic)==E0
print('PASS | 2 Wirkungsidentitäten, 6 Variationen, 258 Hubwerte | I1.27 P3 HOLD')

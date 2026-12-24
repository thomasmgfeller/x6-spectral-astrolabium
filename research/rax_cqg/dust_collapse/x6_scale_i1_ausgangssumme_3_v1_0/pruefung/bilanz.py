# SPDX-License-Identifier: Apache-2.0
"""Frühe Schnittbedingungen, scharfe konvexe Vergleichsschranke und Gegenprobe."""
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne Optimierung starten.')
R=Path(__file__).resolve().parent/'ref'
sys.path.insert(0,str(R/'grenze19'))
from zeiten import D25,D26,Q,H,regel,schalte
from monoton import S, I
def test():
    assert H==Q(1,2**20) and S==2**21
    b=2+Q(32,S)
    z=I(-32,34)/S+Q(19,6)
    E=z+(9-b)/8
    assert (16*z.l-9*(z.l-1)+z.l-b)/8==E.l
    assert (16*z.h-9*(z.h-1)+z.h-b)/8==E.h
    # p(0)=0, p(z)=1. Die A3-Obergrenze ist monoton steigend in z.
    assert 1<b<z.l and (z.h-b)**2 < 9*(z.l-1)**2
    cap=(z.h-b)*(b-1)/(8*(z.h-1))
    assert cap<Q('.06731')
    # Konkave p. Nichtwachsende p werden separat analytisch behandelt.
    assert (z.h-b)*b-9*(z.l-1)<0
    assert 16*z.l-9*(z.h-1)>0 and E.l>4
    # J3=0, A3=0 sowie konvexe und konkave Momente.
    for s,B,A,L in [(-1,3888256,92296294,D25),(1,3949472,92294973,D26)]:
        e,c,f,w=regel(s)
        assert {i:v for (i,j),v in c.items() if j==3}=={0:16,1:-9,2:1}
        assert w[3]==Q(1,8)
        # In I1.19 sind B,A nach oben gerundet. Hier: Verschiebung des
        # Schalterterms fuer 1941 <= D <= 1942.75 (affin).
        l2=Q(L.split()[2])
        m,n=[schalte('L',d,s,0) for d in (Q(1941),Q('1942.75'))]
        assert l2<0 and m[:2]==n[:2] and n[2]>m[2] and m[-1]==n[-1]==2049
        low=E.l-Q(B,10**6)-Q(A,10**6)*H*17+l2*(n[2]-m[2])
        assert low>Q('.139' if s<0 else '.078')>cap
        ub=Q(-3789612 if s<0 else -3831322,10**6)+Q(66067729 if s<0 else 33153659,10**6)*H*17
        assert ub<Q('-3.78') and E.h+ub<Q('.26')
        # Anfangsquellen vollstaendig durch 3 ausgleichen? J3=-sum(J0..J2).
        assert -sum(n[:3])>ub
        print('N',e+1,'| A3 untere Schranke x 1e6',low*10**6//1,
              '| J3 obere Schranke x 1e6',-(-ub*10**6//1))
        # Gegenprobe zum freien Offset. Fuer jedes z mit 0<A3<E ergibt
        # sich genau ein positives rho. Die Formel gilt identisch.
        for Z in (Q('-2.9'),Q('-2.82')):
            t=Q(19,6)+Z/S
            g={i:c[i,3]*(t-ti)/8 for i,ti in enumerate((0,1,b))}
            e3=sum(g.values())
            a3=Z-1+e3
            k=g[1]+b*g[2]
            r=(t*a3-k)/(e3-a3)
            assert 0<a3<e3 and r>0 and (t+r)*a3==sum((ti+r)*g[i] for i,ti in enumerate((0,1,b)))
    print('PASS | Konvexes Maximum x 1e8 kleiner als',-(-cap*10**8//1))
if __name__=='__main__':test()

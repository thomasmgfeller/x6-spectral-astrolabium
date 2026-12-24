# SPDX-License-Identifier: Apache-2.0
"""X6-SCALE I1.19. Duale Schranken ohne vorgegebene Endanschlüsse."""
from pathlib import Path
from fractions import Fraction as Q
import sys
if not __debug__: raise SystemExit('Ohne Optimierung starten.')
R=Path(__file__).resolve().parent.parent/'ref'
sys.path.insert(0,str(R))
from grenze import GRENZEN,H,I,quellen,regel,schalte,uhren

# Reihenfolge 0..6, 11..23 (+ 24 mit demselben Multiplikator wie 23).
# Gesuchte rationale Testvektoren. Vier Positionen werden exakt bereinigt.
U25='0.7620034 0.6886664 0.4784272 1 -1.503848 -1.503848 -0.5851947 2.4366374 -1.6014703 1.6014703 -0.1086415 0.0298513 -0.0902851 -2.3463523 0.0073883 -0.2980948 0 -1.2436052 0.3993481 -5.1154298'
U26='1.1416059 1.1701501 1.1453894 1 0.1577358 0.1577358 0.1577358 0.0606025 -0.0004598 0.0004598 0.0759258 0.9906381 -0.0096605 -0.0509421 0.4425537 0.3073175 0 1.6039056 -0.825797 -2.3352703'
L25='-1.1895727 -1.1031722 -0.7382028 -1 1.8046651 1.8046651 1.3308054 -1.176613 1.8652053 -1.7246164 0.1466904 0.0918751 1.5070612 24.6163741 0.4860577 0.277358 -24.7447257 -1.0898756 -0.8398117 4.9100824'
L26='-0.2979879 -0.1844532 0.1029677 -1 1.4386701 1.4386701 -0.423751 -5.0328981 1.619778 -1.4977155 0.0671646 0.652066 0.5197699 -69.5811481 -0.3718514 0.3708069 74.2697411 5.5698584 -0.0050888 7.8344874'
D25='-1.4937895 -1.4166044 -1.0251967 -1 1.9290712 1.9290712 1.9290712 0.1384927 1.9485655 -1.8017962 0.1737646 -0.0993701 1.8423555 44.4888341 0.7785044 0.245561 -46.2587015 -1.193513 -1.1244453 4.0446969'
D26='-1.4938366 -1.4166365 -1.0251973 -1 1.9290712 1.9290712 1.9290712 0.1384955 1.9485655 -1.8017963 0.1737681 -0.0993161 1.8423185 44.4880608 0.7785256 0.2455751 -46.2578939 -1.0138547 -1.1244842 4.0557137'

def bounds(s):
    e,g,f,w=regel(s)
    P={i:{j for j,k in g if k==i} for i in range(e)}
    ideals=[set()]
    for i in sorted(range(e),key=lambda a:len(P[a])):
        ideals+=[V|{i} for V in ideals if P[i]<=V]
    assert len(ideals)==(452 if s==-1 else 488)
    p=quellen(I('-1.5e-9','1.5e-9'),I(1901,2050)/10**6)
    t,_=uhren(s,{k:v for k,v in g.items() if k[1]<e and v},f,I(-32,34),p)
    assert set(t)==set(range(e))-set(range(7,11))
    floor=Q('6.34')
    assert t[14].l>floor and all(14 in P[i] for i in range(7,11))
    # Berechne unabhängig von den Multiplikatoren die Endspalten.
    tr=[]
    for V in ideals:
        col={i:(1,-9,16,-8,0)[min(4,sum(i in P[j] for j in V))] for i in V if i in t}
        tr.append(({i:c for i,c in col.items() if c},max([t[j].l for j in V if j in t]+[Q(0)])))
    for idx,vs in enumerate((U25,L25,D25) if s<0 else (U26,L26,D26)):
        if idx==2:
            # U und L(1941). Die beiden vorigen Prüfungen erzwingen -4<Z<-2.
            t,_=uhren(s,{k:v for k,v in g.items() if k[1]<e and v},f,I(-4,-2),p)
            assert t[14].l>floor
        L=dict(zip([*range(7),*range(11,24)],map(Q,vs.split()),strict=True))
        if s==1:L[24]=L[23]
        L[17]=L[20]=(L[17]+L[20])/2
        def coeff(j):return sum(L[i]*g[i,j] for i in P[j] if i in L)
        for j,i in [(10,14),(9,12),(8,11),(7,6)]:
            L[i]-=(coeff(j) if j==7 else max(0,coeff(j)))/g[i,j]
        assert coeff(7)==0 and all(coeff(j)<=0 for j in (8,9,10))
        assert L[3]==(1 if idx==0 else -1)
        # Summe der gewichteten Reaktionen im Stamm, J7 ohne Multiplikator.
        base=I(0)
        for j in range(e):
            if j in t:
                k=sum(((L[i]-L[j])*g[i,j]*(t[j]-t[i]) for i in P[j] if g[i,j]),I(0))
            else:
                k=coeff(j)*floor-sum((L[i]*g[i,j]*t[i] for i in P[j] if i in L),I(0))
            base+=k*w[j] if j in w else I(0,max(0,k.h))
        # j3 = Z -(W-2048). Wir stellen nach L3*(Z-(W-2048)) um.
        base-=sum((L[i]*q for i,q in p.items()),I(0))
        cases=[('L',Q(1941)),*[('U',D) for D in GRENZEN['U']]] if idx==2 else [(m,D) for m in GRENZEN for D in GRENZEN[m]]
        b=base.h-min(sum(L[i]*x for i,x in enumerate(schalte(m,D,s,0)[:3])) for m,D in cases)
        # Für jedes Ideal und T>=t_min: uT+v <= alpha*T.
        uv=[(sum(L[i]*c for i,c in col.items()),-sum((L[i]*c*t[i] for i,c in col.items()),I(0)).l,tm)
            for col,tm in tr]
        alpha=max(max(u,u+v/tm) if tm else u for u,v,tm in uv)
        assert alpha>=0 and all(u<=alpha and v+(u-alpha)*tm<=0 for u,v,tm in uv)
        # Konservative Zahlen nach oben gerundet, Summen ohne Gleitkomma.
        def ceil(x,scale):return -((-x*scale)//1)
        B=ceil(b,10**6)
        A=ceil(alpha,10**6)
        def cap(T):
            return ceil((B+A*H*T)/10**6+L[3]+Q('.01'),1000)
        if idx==0:
            assert B<0 and A>0
            # Bei Z=0 muss die mittlere Enduhr die Folgegrenze überschreiten.
            lo=(-B-1010000)/(A*H)
            assert lo>(44115 if s<0 else 89232)
            print('N%d | Z=0 erfordert Tmittel > %d' % (e+1,lo//1))
        if idx==1:
            # J3 = A3 - (8t3+9-t2)/8. Der unbekannte Stellwert
            # hebt sich in der Schranke fuer A3 heraus.
            S=2**21
            assert {i:g[i,3] for i in P[3]}=={0:16,1:-9,2:1}
            assert w[3]==Q(1,8) and t[2].l==t[2].h==2+Q(32,S)
            gmin=Q(19,6)-Q(32,S)+(9-t[2].h)/8
            cut=(gmin-B/Q(10**6))/(A*H/10**6)
            assert cut>(362 if s<0 else 211)
            print('N%d | A3=0 erfordert Tmittel > %d' % (e+1,cut//1))
            for cap0,expect in zip((9,17,200),(28,27,12) if s<0 else (34,32,1)):
                flux=gmin-(B+A*H*cap0)/10**6
                assert flux>Q(expect,1000)
                print('Tmittel <=',cap0,'| A3 x 1000 >',expect)
        upper={-1:((-2779,-2763),(3024,3043),(2900,2921)),
                1:((-2821,-2813),(3018,3059),(2961,2982))}[s][idx]
        assert cap(9)<=upper[0] and cap(250)<=upper[1]
        assert all((B+A*H*T)/10**6+L[3]+Q('.01') < Q(limit,1000)
                   for T,limit in zip((9,250),upper))
        print('N%d | %d Ideale | %s | b,A x 1e6 <='%(e+1,len(tr),('oben','unten','unten L1941/U')[idx]),
              B,A,'| Tmittel <= 9 / 250 | obere Grenzen für %sZ x 1000:'%('+' if idx==0 else '-'),*upper)
if __name__=='__main__':
    for s in (-1,1):bounds(s)
    print('PASS | Schranken aus den Reaktionszeilen, offene Enden.')

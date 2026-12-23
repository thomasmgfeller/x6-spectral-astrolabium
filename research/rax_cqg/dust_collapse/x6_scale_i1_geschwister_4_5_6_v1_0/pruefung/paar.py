# SPDX-License-Identifier: Apache-2.0
"""I1.17. Zwei hälftige Ordnungen mit t3 und w16 gemeinsam."""
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne -O starten.')
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'ref'))
from sechs import (Q,N,H,HALB,INFO,RHO,OFFEN,Z,JIDS,FIDS,Poly,sym,sub,lo,hi,
                    daten,ordnung,referenz,direkt,differenzen,eingang,grenzen)
from gegenprobe import pruefe_felder,transform,normiere,metriken
def zertifikat(h,x):
    assert len(h)==len(x)==72
    for step in range(12):
        U=transform(normiere(h,x))
        delta=[Q(round(p.get((),Q())*10**85),10**85) for p in U]
        if max(map(abs,delta))<Q('1e-50'):break
        x=[v+z for v,z in zip(x,delta)]
    else: raise AssertionError('Mittelpunkt')
    r=[Q('1e-30')]*72
    m,q=metriken(U,r)
    assert m<Q('1.1e-14') and q<Q('2.2e-14')
    return {i:sym(i)+v for i,v in enumerate(x)},r,m,q
PAAR=(((11,23,24),(11,13,23,24)),((12,23,24),(14,23,24)))
def rechne(ref):
    _,z,G,x,b,frei=ref
    K,P,sp,alt=daten(N)
    h=[];u=[]
    for k,gruppe in enumerate(PAAR):
        E=ordnung(G,P,gruppe)
        sh={i:sym(i+36*k) for i in range(36)}
        t=[sub(p,sh) for p in z[:N]+[sym(35)]]
        w=[sub(p,sh) for p in z[N:-1]+[Poly(HALB)]*2]
        g,c=direkt(E,t,w)
        h+=g
        u.append((t,w,c))
    h+=[u[0][k][i]-u[1][k][i] for k,i in ((0,3),(1,16))]
    L,r,m,q=zertifikat(h,2*(x+[b[25]]))
    assert (N,INFO)==(26,('L',1941,0,1,2049))
    cases=[]
    for t,w,c in u:
        t,w=([sub(p,L) for p in a]for a in (t,w))
        d=[w[j] if j in OFFEN else Poly(1) for j in range(27)]
        pruefe_felder(c,t,w,d,b,r)
        differenzen(c)
        cases.append((t,w,c))
        assert all(eingang(c,i)=={0:-8,1:16,2:-9,3:1} for i in (4,5,6))
        assert all(c.get((4,i),0)==c.get((5,i),0) for i in range(27))
        assert all(t[i]==Poly(b[i]) and w[i]==Poly(b[N+i]) for i in (0,1,2,*Z))
        assert all(w[i]==Poly(Q(1,8)) for i in range(4))
        assert w[25]==w[26]==Poly(HALB) and w[7]==Poly(b[N+7])
        for j in (25,26):
            assert all(c.get((i,j),0)==sp[alt][i] for i in (0,1,2,3,7,15,16,17,18,19,20,21,22,23,24))
    t,w,c=cases[0];v,z,e=cases[1]
    assert {ij:a for ij,a in c.items() if ij[1]<25}=={ij:a for ij,a in e.items() if ij[1]<25}
    # F-Uhren auf derselben Wurzel, sobald t3 gleich ist.
    bekannt={0,1,2,3,*Z}
    for j in FIDS:
        row=eingang(c,j)
        assert set(row)<=bekannt
        g=sum(a*(t[j]+v[j]-2*t[i]) for i,a in row.items())
        assert lo(g,r)>Q('.007') or hi(g,r)<Q('-.007')
        bekannt.add(j)
    assert eingang(c,23)==eingang(c,24)
    assert lo(16-9*t[2]+t[3],r)>Q('1.16')
    assert all(c[i,j]==1 for i in (23,24) for j in (25,26))
    # J1, J16, J17, J20. Der Faktor aus I1.16 ist von null getrennt.
    eps=Q('1e-11')
    alpha=(b[20]-b[17])/eps
    assert 0<alpha<Q('5e-10')
    f1=lo(t[17]-t[16],r)*lo(t[18]-t[20],r)*lo(t[19]-1,r)
    f2=alpha*hi((t[19]-t[16])*(t[18]-1),r)
    assert f1-f2>Q('.50')
    from intervalle import I
    T={i:I(lo(y,r),hi(y,r)) for i,y in enumerate(t)}
    def G(j):
        return sum(a*(T[j]-T[i]) for i,a in eingang(c,j).items())
    a,g=G(21),G(23)
    assert a.l>0 and g.l>0 and G(24).l>0
    assert all(c[17,j]==c[20,j] for j in (7,8,21,23,24)) and c[17,8]==-8
    assert t[17]==v[17] and t[20]==v[20] and w[7]==z[7]
    for T2 in (t,v):
        for k in (21,23,24):
            assert lo(sum(vv*(T2[k]-T2[i]) for i,vv in eingang(c,k).items()),r)>0
    assert all(c[21,j]==1 for j in (23,24)) and all(c[21,j]==16 for j in (25,26))
    assert {j:p for (k,j),p in c.items() if k==15 and p and j not in Z}=={7:-8,16:1-eps,18:-9,19:-9,21:16,23:-8,24:-8}
    h=T[23]-T[21]+8*g
    y=2*(T[21]-T[15])*h-(T[23]-T[15])*a
    D={}
    for i in (18,19,22):
        assert [c[i,j]for j in OFFEN]==[-9,16,-8]
        assert c.get((i,23),0)==c.get((i,24),0)
        assert c.get((i,25),0)==c.get((i,26),0)
        assert {k for j,k in c if j==i and c[j,k] and k not in Z}<=set(OFFEN)|{7,21,23,24,25,26}
        D[i]=(c[i,7]*y+c.get((i,21),0)*(T[21]-T[i])*h+
              c.get((i,23),0)*(T[23]-T[i])*a+c.get((i,25),0)*a*g/2)
    det=(T[19]-T[22])*D[18]+(T[22]-T[18])*D[19]+(T[18]-T[19])*D[22]
    print('Koeffizient des Seitenzweigs',det.ints(1))
    assert -139<det.l<=det.h<-138
    assert c[2,11]==-8 and c[3,13]==-8
    for i in (2,3):
        assert {j for k,j in c if k==i and c[k,j] and j not in Z}<=set(range(7))|{11,16,18,19,21,23,24}|({13} if i==3 else set())
    # Diese engen Intervalle illustrieren die Gleichheiten. Beweis durch die Zeilenidentitäten.
    for i in (8,11,13,16,18,19,21,23,24):
        assert max(hi(w[i]-z[i],r),hi(z[i]-w[i],r))<Q('3e-30')
    M=sum(w[4:7])
    assert max(hi(M-sum(z[4:7]),r),hi(sum(z[4:7])-M,r))<Q('7e-30')
    delta=z[6]-w[6]
    assert Q('3.547723975732e-5')<lo(delta,r)<=hi(delta,r)<Q('3.547723975733e-5')
    assert lo(delta,r)/hi(M,r)>Q('.000356')
    for j,(t,w,c) in enumerate(cases):
        print('Paar',j,'| × 10^18 ab für t3, f, M, w4, w5, w6, tA, tB, Mittel, w16, w19, t7')
        print(*(grenzen(p,r,18) for p in (t[3],t[4],sum(w[4:7]),*w[4:7],t[25],t[26],(t[25]+t[26])/2,w[16],w[19],t[7])))
    print('PASS | 72 Gleichungen, Bild < 1.1e-14, q < 2.2e-14, gleiches M, Abstand w6 > 3.547723975732e-5.')
    return cases,r
if __name__=='__main__':rechne(referenz())

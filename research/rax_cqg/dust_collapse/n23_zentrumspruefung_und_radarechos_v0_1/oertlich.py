"""Kontrolle an den archivierten Orten. Enthält auch die alternativen Bahnen 17 und 20."""
from fractions import Fraction as F
from schranken import round_up_sqrt
from strom import phasen

# (erste Innenmarke, zweite Innenmarke, Aussenmarke, Zähler des Gewichts / 50)
ROWS={
    'heavy':{'sieben_Randorte':(2,21,20,7),'gleiches_Seitenbit':(2,21,20,7),'wechselndes_Seitenbit':(2,21,17,7)},
    'light':{'sieben_Randorte':(1,21,17,5),'gleiches_Seitenbit':(2,21,20,6),'wechselndes_Seitenbit':(1,21,20,5)}}


def check(p,t,c,side,name,channel,J,I,square,norm2,diff):
    a,d,b,num=ROWS[side][name]
    if channel==20 and b in (17,20):
        b=37-b
    f=F(num,50)
    v=[f*x+(1-f)*y-z for x,y,z in zip(p[a],p[d],p[b],strict=True)]
    comb=f*c[a]+(1-f)*c[d]-c[b]
    assert comb.l>0
    A=[norm2(q)-square(tt) for q,tt in zip(p,c,strict=True)]
    intercept=f*A[a]+(1-f)*A[d]-A[b]
    def dot(q,r):
        return sum((x*y for x,y in zip(q,r,strict=True)),I())
    gap=intercept.l-max(2*dot(x,v).h for x in p)
    distance=gap/(2*round_up_sqrt(norm2(v).h))
    assert distance>F(158,100)
    # Vorzeichenbehaftetes Zentrum auf der Halbuhrfläche als ortsgebundene Alternative.
    u=F(1,2)
    active=[(i,j) for i,j in J if t[i].h<u<t[j].l]
    assert all(e in active or t[e[1]].h<u or t[e[0]].l>u for e in J)
    Q=sum((J[e] for e in active),I())
    def shift(i,j,k,f):
        return p[i][k]+f*(p[j][k]-p[i][k])
    C=[sum((J[i,j]*shift(i,j,k,(u-t[i])/(t[j]-t[i])) for i,j in active),I())/Q for k in range(3)]
    vlo=norm2(diff(p[10],C)).l
    vhi=norm2(diff(p[15],C)).h
    # d_10 > d_15 und c_10 > c_15 schließen jedes statische R aus.
    assert vlo>vhi and c[10].l>c[15].h
    speeds=[]
    for limits,E in phasen(t,J):
        total=sum((J[e] for e in E),I())
        velocity=[sum((J[i,j]*(p[j][k]-p[i][k])/(t[j]-t[i]) for i,j in E),I())/total
                  for k in range(3)]
        speeds.append(norm2(velocity).data())
    return {'Innenmarken':[a,d],'Aussenmarke':b,'alpha':str(f),'Koeffizient_c_unten':str(comb.l),
            'Abstand_zur_gesamten_Ortshuelle_unten':str(distance),
            'signierter_Schnittschwerpunkt_bei_Halbuhr':[x.data() for x in C],
            'Quadratabstand_zur_Innenmarke_10_unten':str(vlo),
            'Quadratabstand_zur_Aussenmarke_15_oben':str(vhi),'signiertes_Tempoquadrat_je_Phase':speeds}

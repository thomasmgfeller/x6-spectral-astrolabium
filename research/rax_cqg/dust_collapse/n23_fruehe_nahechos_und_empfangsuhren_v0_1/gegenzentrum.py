"""Kontrolliert die freie Kugelmitte gegen archivierte Ortsdaten und das neue Nahecho."""
from fractions import Fraction as F
from nahecho import A0, direction, leg, box

SHIFT=(F('-0.428284436'),F(1),F('0.000333876'))


def test(t,pos,old,new,reference,geo,prior):
    I=geo.I
    # Zentrum der zweiten Kugel ist (0,0,-2048)+SHIFT.
    q=[[v-d for v,d in zip(row,SHIFT,strict=True)] for row in pos]
    def bit(at,u):
        a,b=prior.coefficients(at,u)
        return prior.sign_bit(2048*a+b)
    assert [bit(at,u) for at,u in zip(q,t,strict=True)]==[int(i in geo.EMPTY) for i in range(23)]
    def read(links,u):
        values=[]
        for i,j in links:
            if t[j].h<=u.l or u.h<=t[i].l:
                continue
            if not t[i].h<u.l<=u.h<t[j].l:
                return None
            v=bit(geo.interp(q[i],q[j],t[i],t[j],u),u)
            if v is None:
                return None
            values.append([i,j,v])
        return values
    result={}
    for label,rel in [('N22',old),('N23',new)]:
        links=prior.hasse(rel)
        ref=reference[label]
        for key,v in ref['absolute_Schnitte'].items():
            assert read(links,I(F(key)))==v
        band=prior.cover(*geo.U,lambda u:read(links,prior.band_time(u,t)))
        assert band['Wert']==ref['relatives_Band']['Wert']
        result[label]={'Schnitte':len(ref['absolute_Schnitte']),'Teilintervalle_im_Band':band['Anzahl_Teilintervalle']}
    def rays(u):
        v=[bit(geo.interp(q[i],q[11],t[i],t[11],u),u) for i in (3,4,5)]
        return None if None in v else v
    response=prior.cover(*geo.W,rays)
    assert response['Wert']==reference['Strahlen_3_4_5_ueber_11']['Wert']
    assert [read([(i,21)],t[i]+F(7,1024)) for i in (17,20)]==reference['Startregel_7_1024']
    # Positionsabhängige Radialargumente der 19 positiven Marken bleiben trennbar.
    order={}
    for i in range(23):
        if i in geo.EMPTY:continue
        c=(t[i]-F(1,2))/8
        d=[*q[i][:2],2048+q[i][2]]
        order[i]=geo.norm2(d)/geo.square(2048-c)
    ranking=sorted(order,key=lambda i:order[i].l)
    assert all(order[a].h<order[b].l for a,b in zip(ranking,ranking[1:]))
    n=direction(I(A0))
    s=t[17]
    a=leg(pos[17],s,n,I(1024),geo)
    b=leg(q[17],s,n,I(2048),geo)
    delta=2*(a-b)
    assert delta.mag()<F(1,1000)
    return {'Zentrum_bei_R_2048':[str(SHIFT[0]),str(SHIFT[1]),str(-2048+SHIFT[2])],
            'Echo_R_1024':box(s+2*a),'Echo_anderes_Zentrum_R_2048':box(s+2*b),
            'absolute_Zeitdifferenz_unter':str(delta.mag()),'fruehe_Seitenkontrollen':result,
            'positive_Radialargumente_getrennt':len(ranking),'gleiche_Rangfolge_wie_Referenz':ranking==reference['Rangfolge_der_19_positiven_Radialquadrate']['Wert']}

# SPDX-License-Identifier: Apache-2.0
"""Voll freigegebene Zeitfenster bis zur ersten Verletzung. R+ spät, W0."""
import anlauf
from ausgleich import E,U,H,C

def test(name,n):
    e=float(E)
    a=s=0. if name=='Tempo_Plus' else e
    b=s
    h=g=0.
    neu=name.startswith('Neu') or name=='Tempo_Plus'
    u,k=(float(U),float(H)) if neu else (0.,0.)
    r=e
    x=y=-r
    m=0
    if name.startswith('Rand'):
        j=int(name[4:])
        m=(2,3,6,14,28)[j-14]
        r=2.**(-j)
        x=y=-r
    if name=='Tempo_Plus':x,y=0.,e
    if name=='Neu_Lage':y=0.
    if name=='Neu_Exakt':x=y=0.
    werte=[]
    ende=1932 if name=='Tempo_Plus' else (512 if neu else 30)
    for i in range(1,ende+1):
        if i==m:x=y=r
        if name=='Neu_Wechsel':x=y=e*(-1)**i
        if name=='Neu_Getrennt':
            x=e*(1 if i%5<2 else -1)
            y=e*(1 if i%3==0 else -1)
        (phi,p,d,q),rest,_,_=anlauf.flug((s,a,b,b),n)
        assert rest<1e-7 and phi-(1+p)/56<0 and phi+(1+p)/4>1/16
        F=phi+19*p/28
        J=(h+float(C)*g)/(1+g)
        if F>1/112:
            werte.append((i,s,a,phi,p,F,0,None,None,None,None,None,None,J,None))
            break
        (f,z,t,l),rest,_,_=anlauf.flug((h,g,x,y),n)
        assert rest<1e-7
        assert max(abs(f-1.25*z),abs(t-1.25*l),abs(z),abs(l),abs(phi),abs(p))<1/64
        h,g=t+(4.25-k)*l,l
        chi=f-(1.25+u)*z
        werte.append((i,s,a,phi,p,F,1,chi,z,h,g,x,y,J,chi+3*z))
        s,a=chi+4.25*z,z
    if m:assert len(werte)==m+1 and not werte[-1][6]
    if name=='Tempo_Plus':assert 1392<=len(werte)<=1932 and not werte[-1][6]
    if name=='Gleich':assert len(werte)==4 and not werte[-1][6]
    if name.startswith('Neu'):assert len(werte)==512 and werte[-1][6]
    return werte

def run():
    daten={}
    tab=['Versuch;Nr;sigma;alpha;phi;p;F;Voll;chi;r;Archiv_s_neu;Archiv_gang_neu;x;y;J_vor;Standfehler_T3']
    for name in ['Rand'+str(i) for i in range(14,19)]+['Gleich','Neu_Gleich','Neu_Wechsel','Neu_Getrennt',
                                                          'Neu_Lage','Neu_Exakt','Tempo_Plus']:
        u,v=test(name,128),test(name,256)
        assert len(u)==len(v)
        diff=0.
        for j,z in zip(u,v,strict=True):
            for a,b in zip(j,z,strict=True):
                if a is None:assert b is None
                else:diff=max(diff,abs(a-b))
            tab.append(name+';'+';'.join('' if t is None else str(t) if type(t)==int else
                               '%.12f'%(t if abs(t)>5e-13 else 0.) for t in z))
        assert diff<1e-8
        daten[name]=dict(Zeilen=len(v),Erste_Verletzung=None if v[-1][6] else v[-1][0],
                         F_letzter=round(v[-1][5],11),Minimum=round(min(z[5] for z in v),11),
                         Maximum=round(max(z[5] for z in v),11),
                         Max_Stand_T3=round(max(abs(z[-1]) for z in v if z[6]),11),
                         Max_Gang=round(max(abs(z[8]) for z in v if z[6]),11))
    return dict(Faelle=daten,Zeilen=len(tab)-1,Schritte=[128,256],Gitterabweichung_unter='1e-8'), ('\n'.join(tab)+'\n').encode()

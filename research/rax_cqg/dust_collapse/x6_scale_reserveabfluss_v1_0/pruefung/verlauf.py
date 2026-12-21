# SPDX-License-Identifier: Apache-2.0
"""Numerische Kontrollbahnen für die späte R+-Ankunft und W0."""
import anlauf

E=1/16384
def bahn(name,n,maximum):
    drift=name.startswith('Drift')
    B=name.startswith('Lauf')
    s=a=b=0. if drift else E
    h=g=0.
    rows=[]
    for i in range(1,maximum+1):
        x=(1 if i%3==0 else -1)/256
        y=(1 if i%5<2 else -1)/256
        if name=='Wechsel':l=m=E*(-1)**(i-1)
        elif name=='Gleich':l=m=E
        elif name=='Summe':l=m=E/(168*i*(i+1))
        elif name=='Drift':l=m=2.**-18
        elif name=='Drift_Lage':l,m=2.**-18,0.
        elif name=='Drift_Gang':l,m=0.,2.**-18
        elif name=='Lauf_Plus':l=m=1/1024
        elif name=='Lauf':
            l=(1 if i%4<2 else -1)/1024
            m=(1 if i%3==1 else -1)/1024
        elif name=='Geparkt':l=m=0.
        else:raise KeyError(name)
        (p,t,_,_),rest,_,_=anlauf.flug((s,a,b,b),n)
        F=p+19*t/28
        assert rest<1e-7 and p-(1+t)/56<0 and p+(1+t)/4>1/16
        if F>1/112:
            rows.append((i,s,a,p,t,F,0)+10*(None,))
            break
        if B:
            f,k=l,m
            h=g=None
        else:
            (d,k,da,v),rest,_,_=anlauf.flug((h,g,-l,-m),n)
            assert rest<1e-7
            f=d-1.25*k
            h,g=da+4.25*v,v
            if name in ('Summe','Geparkt'):
                assert abs(h)+5*abs(g)<=E and abs(f+4.25*k)<=E
            if name=='Geparkt':assert max(map(abs,(h,g,f,k)))<1e-12
        assert max(map(abs,(f,k,p,t)))<1/64
        T=(2.5+1/16)/(7/8)
        sign=-1 if B else 1
        pc=sign*4*y
        C=7/8+sign*(x+(T-.5)*y)
        assert abs(x-sign*(C-7/8-(T-.5)*pc/4))<1e-14 and pc*pc/8==2*y*y
        rows.append((i,s,a,p,t,F,1,f,k,h,g,x,y,l,f+3*k,m,pc))
        s,a=f+4.25*k,k
    return rows

def run():
    szenarien={'Wechsel':3,'Gleich':4,'Geparkt':1024,'Summe':1024,
               'Lauf':1024,'Lauf_Plus':1024,'Drift':36,'Drift_Lage':46,'Drift_Gang':142}
    out={}
    csv=['Fall;Nr;sigma;alpha;phi;p;F;Voll;chi;Gang;Archiv_s_neu;Archiv_g_neu;x;y;Zusatz_Lage;Stand_T3;Zusatz_Gang;PC']
    for name,maximum in szenarien.items():
        fehler=maximum!=1024
        u,v=[bahn(name,n,1024 if not fehler else 200) for n in (128,256)]
        assert len(u)==len(v) and bool(v[-1][6])!=fehler
        assert len(v)==maximum
        diff=0.
        for a,b in zip(u,v,strict=True):
            for x,y in zip(a,b,strict=True):
                if y is None:assert x is None
                else:diff=max(diff,abs(x-y))
            csv.append(name+';'+';'.join('' if k is None else str(k) if type(k)==int else
                                      '%.14f'%(k if abs(k)>5e-15 else 0.) for k in b))
        assert diff<1e-8
        out[name]=dict(Zeilen=len(v),Erste_Verletzung=len(v) if fehler else None,
                       Minimum=round(min(row[5] for row in v),11),
                       Maximum=round(max(row[5] for row in v),11),
                       Letzter_Vorlauf=round(v[-1][5],11),
                       Max_Stand_T3=round(max(abs(row[14]) for row in v if row[6]),11))
    return dict(Faelle=out,Zeilen=len(csv)-1,Gitter=[128,256],Differenz_unter='1e-8'), ('\n'.join(csv)+'\n').encode()

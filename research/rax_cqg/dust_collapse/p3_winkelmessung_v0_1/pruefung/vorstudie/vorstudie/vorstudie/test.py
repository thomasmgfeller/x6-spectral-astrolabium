# SPDX-License-Identifier: Apache-2.0
"""Direkte Kontrolle aus der skalaren Wirkung und Absicherung der berichteten Grenzen."""
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lauf import *
from raster import raster
from collections import Counter
def mittel(x):return x.mid()/B
def sonden(cell,box,faktor):
    # Zentrum des realen Intervallpakets als separates Beispiel. Korrelierte
    # Mittel müssen keinem gemeinsamen alten Lastwort entsprechen.
    X=cell
    k,H,u=map(mittel,[X.k,X.H,X.u]);S0=mittel(S)
    L=H*faktor
    P={n:mittel(p)for n,p in X.P.items()}
    C=list(map(mittel,X.c));R=list(map(mittel,X.r))
    def fun(z,s,h):
        d,v,U=z
        w=S0*(1+v)
        p=k*(U+1-d);mu=H*(U-u)
        G0=-(19+sum(c*(d+r)**2 for c,r in zip(C,R)))*w/2+H*(U-u)**2/2-k*((U+1-d)**2+(U-v)**2)/2
        e=[-c*w*(d+r)for c,r in zip(C,R)]
        f=(sum(t*t for t in e)+p*p+mu*mu)/(4*H)
        J={'t'+str(i):x+(p if i==10 else 0)for i,x in zip(X.labels,e)}
        J.update({'t*':-sum(J.values()),'u10':mu,'u*':-mu})
        E=sum((P.get(a,0)+s*x)**2/2 for a,x in J.items())
        return G0+(E+h*f)/L
    # Alle Parameter vor dem Fixpunkt auf Punktintervalle setzen, A und D neu berechnen.
    def punkt(x):return pt(x.mid())
    T={n:-punkt(y)for n,y in zip(X.labels,X.r)}
    pst={n:punkt(p)for n,p in X.P.items()}
    Z=Zelle(T,punkt(X.u),punkt(X.k),punkt(X.H),pst,{n:round(mittel(c))for n,c in zip(X.labels,X.c)})
    n=0
    for i in (1,2,3,4,5,6,7):
        s,h=profil(num(i)/8)
        x=Z.fest(s,h,faktor,box,14)
        z=list(map(mittel,Z.geo(x)[:3]))
        for j in range(3):
            q=z.copy();q[j]+=1.e-20j
            assert abs(fun(q,mittel(s),mittel(h)).imag/1.e-20)<1.e-10
            n+=1
    return n
def run():
    D=load(ROOT/'daten/Bereiche.json')
    bound=Counter();lo=Counter();hi=Counter()
    for key,rec in D.items():
        tag,m,el=key.split('/')
        if not rec['zulaessig']:
            assert tag[:2]=='25'and m=='Eingang'and el=='10-24'and rec['frei']['abstand'][1]<0
            bound['gesperrt']+=1;continue
        r=rec['frei']
        bound['zulaessig']+=1
        if r['mu'][0]>0:
            assert r['Netto'][0]>0 and r['Anteil'][1]<21485*10**19
            bound['frei+']+=1
        if r['Netto'][0]>0:bound['freiE']+=1
        if el=='10':assert r['mu'][1]<0 and r['Netto'][0]>0
        for factor in ['1','4']:
            z=rec[factor]['Ende']
            assert rec[factor]['lip']<2*10**22 and rec[factor]['Teilintervalle']==16
            assert z['Anteil'][0]>0 and z['Anteil'][1]<10**24
            assert z['Resetverlust'][0]>125*10**21
            if z['Netto'][0]>0:bound[factor]+=1
            else:assert factor=='4' and el=='10-25'
            if factor=='1':
                for k,a,b in [('Netto','4.985','14.630'),('Anteil','0.2932','0.4598'),('Feld','1.319','7.565'),('Vorratband','15.38','38'),('dd','0.00214','0.01171'),('dU','0.00393','0.00923'),('dv','0.00392','0.00929')]:
                    assert num(a).b<z[k][0]*10**48<=z[k][1]*10**48<num(b).a,(key,k)
    assert bound=={'gesperrt':4,'zulaessig':276,'frei+':108,'freiE':164,'1':276,'4':248}
    print('PASS 276 zulässige und 4 gesperrte Bereiche · 108 freie Teilentlastungen · netto positiv mit Schaltung 276 bzw. 248')
    old=load(HERE/'daten/Lastbereiche.json')
    probes=0
    for tag,m,el,c,doc in start():
        if el==(10,):
            z=D[gruppe(tag+'/'+m,el)]['frei']
            for k in ('d','w','U','mu','Netto'):
                x=read(old[tag][m]['werte'][k]);lo,hi=z[k]
                assert I(lo*10**48,hi*10**48).meet(x) is not None
        if not D[gruppe(tag+'/'+m,el)]['zulaessig']:continue
        for factor in (1,4):
            box,_=c.kontraktion(factor)
            probes+=sonden(c,box,factor)
    assert probes==11592
    print('PASS 56 Vergleiche mit #555 · 11592 innere Gradiententests der kopplungsabhängigen Wirkung')
    seen=set();stops=0
    for tag,m,w,el,arr in raster():
        key=gruppe(tag+'/'+m,el)
        seen.add((key,w))
        obj=D[key];stops+=int(not obj['zulaessig'])
        for i,x in zip(['frei','1','4'],arr,strict=True):
            t=obj[i]if i=='frei'else obj[i]['Ende'if obj['zulaessig']else 'Diagnose']
            for k,y in zip(('d','v','U','mu'),x,strict=True):
                lo,hi=t[k]
                assert lo/1e24-1e-10<=y<=hi/1e24+1e-10,(key,w,i,k,y,t[k])
    assert len(seen)==7560 and stops==108
    print('PASS 7560 Rasterkombinationen · 22680 unabhängige Feldlösungen · 68040 Gradientenkomponenten · 90720 Werte verglichen')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

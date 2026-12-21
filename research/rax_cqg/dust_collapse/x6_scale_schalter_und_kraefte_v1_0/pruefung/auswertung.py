# SPDX-License-Identifier: Apache-2.0
"""Gemeinsamer Ergebnissatz. Nur Standardbibliothek und geprüfte Vorarbeiten."""
from itertools import product
import json
import anlauf, beweis, haupt, kette, kraftgrenze, last, pruefpunkte

def jsondatei(r):
    return (json.dumps(r,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()

def sweep():
    csv=['Exponent;i_s;i_a;i_r;i_b;Nr;sigma;alpha;rho;beta;phi;p;d;q;T_bei_u_1;Zeigerfehler_u_1;Fehler_am_Austritt;Voll;Energierest']
    result={}
    for k in (14,13):
        daten=[]
        for index in product(range(-2,3),repeat=4):
            s,a,r,b=(i/2**(k+1) for i in index)
            mehr=[]
            for j in (1,2):
                init=(s,a,r,b)
                z,drift,_,_=anlauf.flug(init,256)
                phi,p,d,q=z
                assert drift<1e-9
                rueck=anlauf.umkehr(z,256)
                assert max(abs(x-y) for x,y in zip(init,rueck))<1e-10
                # Langsamster und spätester R+-Anflug. Extrapolation im Falle
                # einer zu frühen Abschaltung nur als Diagnose verwenden.
                t=(1-phi)/(1+p)
                f=d+(1+q)*t-1
                ende=phi+p*19/28
                voll=ende<=1/112 and phi+(1+p)/4>=1/16
                assert abs(ende-1/112)>1e-8
                assert (phi-(1+p)/56)<0
                assert j==2 or voll
                delta=2*((1+p)**2+(1+q)**2-(1+a)**2-b*b-1)
                assert abs(delta)<1e-10
                mehr.append([voll,abs(ende),abs(f),abs(q),abs(p)])
                vals=(*init,*z,t,f,ende,int(voll),delta)
                csv.append(';'.join(map(str,(k,*index,j)))+';'+';'.join('%.13f'%(w if abs(w)>5e-14 else 0) for w in vals))
                s,a=phi+4.25*p,p
            daten.append(mehr)
        info=[]
        for j in (0,1):
            samples=[x[j] for x in daten]
            nr=sum(int(x[0]) for x in samples)
            assert nr==625 if k==14 or j==0 else 0<nr<625
            info.append(dict(Durchgang=j+1,voll=nr,gesamt=len(samples),
                        max_Absolutwerte_unter_voller_Freigabe={
                        name:round(max(x[i] for x in samples if x[0]),10)
                        for i,name in enumerate(['Fehler_am_Austritt','Zeigerfehler_u_1','q','p'],1)}))
        result[str(k)]=info
    return result,('\n'.join(csv)+'\n').encode()

def compute():
    b=beweis.run()
    f=kraftgrenze.run()
    e=pruefpunkte.run()
    h=haupt.run()
    l=last.run()
    a,r=sweep()
    k,c=kette.run()
    return {'Schranken.json':jsondatei(b),'Kraefte.json':jsondatei(f),
            'Variation.json':jsondatei(e),'Abschaltung.json':jsondatei(h),
            'Glatte_Last.json':jsondatei(l),'Raster.json':jsondatei(a),
            'Raster.csv':r,'Kette.json':jsondatei(k),'Kette.csv':c}


# SPDX-License-Identifier: Apache-2.0
"""Ergebnisdateien der Vorzone, der Informationsbilanz und der Übergabe."""
from fractions import Fraction as F
import json
import flugreferenz,variation,bilanz,durchgang

def ausgabe(x):
    return (json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode()

def zeitreihe():
    # Modell C. Betrag der Phase 1/32 und fristgerechter Anflug.
    rows=['u;delta;Zeigerfehler;Speicher;Zeigertempo;Speichertempo;T_inkl_Schalter;Potential;E']
    for i in range(-64,1):
        u=F(i,128)
        for delta in [F(1,32),F(-1,32)]:
            U,Z,R,B=variation.bahn('C',u,delta,F(0))
            a=R.t-1
            T=2*(1+a)+F(1,2)*Z.t**2+2*(R.t-a*U.t)**2
            assert T-2*a==F(9,2)
            rows.append(';'.join(str(j) for j in (u,delta,R.v-u-4,B.v,R.t,B.t,T,-2*a,T-2*a)))
    return ('\n'.join(rows)+'\n').encode()

def compute(old):
    a=flugreferenz.run()
    v=variation.run()
    b,l=bilanz.run(old)
    n,f=durchgang.run(old)
    assert a['EL_Zeilen']+sum(s['EL_Zeilen'] for s in v['Modelle'].values())==3099
    assert a['Zustaende']+sum(s['Zustaende'] for s in v['Modelle'].values())==833
    return {'Flugreferenz.json':ausgabe(a),'Variation.json':ausgabe(v),
            'Bilanz.json':ausgabe(b),'Leser.csv':l,'Verlauf_C.csv':zeitreihe(),
            'Durchgaenge.json':ausgabe(n),'Durchgaenge.csv':f}

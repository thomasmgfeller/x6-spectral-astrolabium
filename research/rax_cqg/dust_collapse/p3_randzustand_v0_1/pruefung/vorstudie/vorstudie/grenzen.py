# SPDX-License-Identifier: Apache-2.0
"""Kontinuierliche Lastwürfel und Vergleich beliebiger gemeinsamer monotoner Wegauslöser."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feder import *

def run():
    data={};mins={};mat=material()
    for name,seq in boxes():
        tag,mode=name.split('/')
        d=seq[1][0]-seq[0][0];e=seq[2][0]-seq[1][0]
        assert e.a>d.b>0
        f=e/d
        (x,q),(y,r)=projected(seq)
        R=(1+beta)*3/(2*num(128).sqrt())
        # Bei Beladung 8 tragen die Übertragungsrampe (1/2) und die Entspannung (1) bei.
        lower=h.minimum(y/x,q/r,(1+2*K*y)/(1-2*K*R))/f-1
        assert lower.a>0
        data[name]=dict(d=[d,e],H=mat[tag],Weggrenze=lower,Offen=[[x,q],[y,r]],Teilschranken=[v/f-1 for v in (y/x,q/r,(1+2*K*y)/(1-2*K*R))])
        for label,inertia in masses.items():
            z=initial()
            for _,j,C in seq:z=advance(z,j,C,mat[tag],inertia)
            a,b,c=z['records']
            for k,g in [(x,b),(y,c)]:meet(k,g['Aktiv'])
            pred=d/b['S']*c['S']
            err=pred/e-1
            data[name][label]=dict(Abschluesse=[{k:r[k] for k in ('Feder','Aktiv','Nachlauf','Weg','S','omega','O','Y','q','kleinsteReserve','M','C','D','W','E','V')}for r in (a,b,c)],
                           Prognose=pred,Fehler=err,Gang=[d/b['S'],e/c['S']])
    assert len(data)==56
    for prefix in ('Quelle','Bilanz','Eingang'):
        row=[x for name,x in data.items() if name.split('/')[1].startswith(prefix)]
        print(prefix,len(row),'Weg',hull(x['Weggrenze'] for x in row))
        for label in masses:
            a=[x[label]for x in row]
            print(label,'Fehler',hull(x['Fehler'] for x in a),'Nachläufe',*[hull(x['Abschluesse'][i]['Nachlauf']for x in a) for i in (0,1,2)])
            print('Beispiel',[(r['S'],r['Weg'])for r in a[0]['Abschluesse']])
    for label in masses:
        print(label,'Vmin',hull(r['kleinsteReserve']for x in data.values()for r in x[label]['Abschluesse']))
    store('Bereiche.json',data)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

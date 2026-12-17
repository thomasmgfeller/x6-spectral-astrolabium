# SPDX-License-Identifier: Apache-2.0
"""Die im Bericht kommunizierten Grenzen nochmals direkt an den Daten prüfen."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eingang import *
assert __debug__
def get(k):return load(ROOT/'daten'/(k+'.json'))
s=get('Bilanzen')['Alle']
assert s['Woerter']==1512
for k,lo,hi in [('Maximum','43.4498','43.7792'),('I05','86.4379','87.4529'),('I2','21.9039','21.9711'),('K4','43.4404','43.7701')]:
    l,r=s['Werte'][k]
    assert num(lo).b<l<=r<num(hi).a
assert s['Zaehler']==dict(Maximum10=1512,Rueckgabe9=1296,I2=1512,K4=1512)
for b,k,y in [('32',{'0':1296,'2':216},[0,0]),('64',{'3':1296,'5':216},[2305,7388]),('128',{'5':1512},[9968,31609])]:
    assert s['Reihen']['1_'+b]==dict(Kontakte=k,Echo=y)
    assert s['Reihen']['0_'+b]==dict(Kontakte=k,Echo=y if b=='32' else ['dauerhaft']*2)
for g in get('Raster').values():
    for m in g.values():
        for w in WORDS:
            z=m[w]
            assert (read(z['Material'])+read(z['Materialgegen'])-num('0.9897')*read(z['E'])).a>0
assert min(v[0] for g in get('Wortpaare').values() for v in g.values())>num('132.51').b
assert max(t['defekt'] for g in get('Lastbereich').values()for d in g.values()for t in d['Beweis'].get('schritte',[]))<num('0.000249').a
print('PASS Berichtsgrenzen und Reichweiten, Materialanteil > 98,97 %, beliebige Zweierfolge > 132,51')

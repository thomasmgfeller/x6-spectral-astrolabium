# SPDX-License-Identifier: Apache-2.0
"""Ältere mechanische Dauern, spätere Freigaben und die Unterscheidbarkeit des Gangs."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from laufzeit import *
def gate(x,rate):
    if rate.b<x[0].a:return 'passt'
    if rate.a>x[1].b:return 'zu kurz'
    return 'offen'
def thresholds(r):
    Z=load(V/'daten/Perioden.json')
    C=load(V/'vorstudie/daten/Bereiche.json')
    assert len(Z)==280 and Z.keys()==C.keys()
    limits={}
    for k,o in Z.items():
        assert IDS.isdisjoint(C[k]['schicht'])
        prefix=k.rsplit('/',1)[0]
        for f,z in r[prefix]['Anschluss'].items():
            assert z.meet(unpack(o['start'][f])) is not None
        gap=unpack(o['start']['Abstand'])
        if not o['zulaessig']:
            assert gap.b<0
            continue
        assert gap.a>0
        for f in ('1','4'):
            for n,p in enumerate(o[f]['Perioden'],1):
                dur=unpack(p['Zeit']);window=unpack(p['Zeitband'])
                assert window.a>0 and dur.a>0 and window.a<=gap.b
                limits[k+'/'+f+'/'+str(n)]=(window/dur,gap/dur)
    assert len(limits)==276*4
    return limits
def run():
    r=early()
    for k,x in r.items():
        a,b,c=x['Faktor']
        assert a.a>b.b and b.a>c.b
        assert max(y.b for y in x['Vorhersage'])<0 and x['Determinante'].b<0
    flat=gegen.probe()
    for (tag,m,w),q in flat.items():
        x=r[tag+'/'+m]
        for i,(dt,t) in enumerate(q):
            for z,y in ((dt,x['Feld'][i]),(t,x['Kontakt'][i])):
                assert y.a/B-1e-11<=z<=y.b/B+1e-11
    print('PASS 56 Lastwürfel, 2184 rekonstruierte Präfixe, 1512 Dreierfolgen und Anschluss an #557')
    print('PASS lückenlose und affine Kontakthypothese in jedem Lastwürfel ausgeschlossen')
    limits=thresholds(r)
    counts={};allg={}
    for rate in plan['Gegenwerte']:
        res={k:gate(x,num(rate))for k,x in limits.items()}
        assert 'offen' not in res.values()
        allg[rate]=res
        counts[rate]={f:[sum(y=='passt' for k,y in res.items() if k.endswith('/'+f+'/'+n)) for n in ['1','2']]for f in ['1','4']}
    assert allg['1/20']==allg['1/10'] and set(allg['1/10'].values())=={'passt'}
    assert counts['1']=={'1':[252,252],'4':[252,224]}
    # Abstand zu der nächsten Grenze bei Einheitstakt.
    margin={k:(x[0].a-B if allg['1'][k]=='passt'else B-x[1].b) for k,x in limits.items()}
    assert min(margin.values())>0
    tight=min(margin,key=margin.get)
    print('PASS Freigaben je eine und zwei Perioden',counts)
    print('Kleinste Reserve bei 1',tight,margin[tight]/B)
    print('Kleinste hinreichende Obergrenze',min(x[0].a for x in limits.values())/B)
    print('Grösste notwendige Grenze bei zwei Perioden',max(x[1].b for k,x in limits.items()if k.endswith('/2'))/B)
    write('Fenster',dict(Entscheidungen=counts,Zeuge=tight,ReserveUntergrenze=margin[tight]*S//B,
            Schwellen=encode({k:list(t) for k,t in limits.items()})))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

"""Offline-Reproduktion der frühen Nahechos und des stationären Empfangstests."""
import argparse
from contextlib import contextmanager
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import gegenzentrum
import lichtordnung
import nahecho
import sechsordnung
import sechsstrahl
import wirkung

ROOT=Path(__file__).resolve().parent
BASE='523d51ee0173add4ed9abb4eeebe16cbbe445cf2'


def read(path):
    return json.loads(path.read_text())


@contextmanager
def inputs():
    source=ROOT/'eingaben/PR424_Pruefpaket.zip'
    assert sha256(source.read_bytes()).hexdigest()=='eebc4dc8cdae2493c3cf784fbe8eb0a6eb5611cb97b7075fe40c420ad64cce43'
    with TemporaryDirectory() as d:
        paths=[Path(d)/str(i) for i in (424,423,422)]
        with ZipFile(source) as z:
            manifest=z.read('SHA256SUMS')
            assert sha256(manifest).hexdigest()=='7599f50f55afde85840fda1c6aa1903722f60e322bddd18ac8e98845e5b100c5'
            names={'SHA256SUMS'}
            for line in manifest.decode().splitlines():
                digest,name=line.split('  ',1)
                assert sha256(z.read(name)).hexdigest()==digest
                names.add(name)
            assert names==set(z.namelist())
            z.extractall(paths[0])
        subprocess.run([sys.executable,'-B','pruefen.py'],cwd=paths[0],check=True,stdout=subprocess.PIPE)
        for parent,to,i in zip(paths[:2],paths[1:],(423,422),strict=True):
            with ZipFile(parent/f'eingaben/PR{i}_Pruefpaket.zip') as z:
                z.extractall(to)
        sys.path[:0]=list(map(str,paths[1:]))
        try:
            yield paths
        finally:
            del sys.path[:2]


def radar(old,t,p,y,prior,geo,store,free):
    cases=[(int(k),'1/8',1,row['Empfangsuhren']) for k,row in prior['Zwei_Puls_Radar'].items()]
    cases.extend((r['Sollradius'],r['Sollrate'],r['Sendeabstand'],r['Zeiten'])
                 for r in prior['Radar_mit_freier_Schrumpfrate']['drei_Pulse_und_eine_Vorhersage'])
    result=[]; large={}
    for r,v,h,rec in cases:
        sends=[F(1,2)+j*h for j in range(len(rec))]
        times,_,labels,groups,_,rel=lichtordnung.build(t,p,old,sends,rec,geo)
        first=lichtordnung.read_scatter(rel,times,labels,groups)
        assert [x['Amplitude_am_ersten_Empfang'] for x in first]==[1,-8]*len(rec)
        k=wirkung.future_extension(old,rel,len(times))
        order_id=store(rel)
        if r in (1024,2048):
            large.setdefault(len(times),set()).add(order_id)
        result.append({'R':r,'v':v,'Sendeabstand':h,'N':len(times),'Paarzahl':len(rel),
                       'Ordnung_SHA256':order_id,'Ereignisse':labels,'Streuleser':first,
                       'Betrag_D_neue_Stellen_mindestens':wirkung.inserted_D(times,y,k,geo),
                       'Gewichtsreduktion':wirkung.forced_zero(k,len(times),free)})
    assert all(len(group)==1 for group in large.values()) and len(result)==12
    return result


def evaluate(paths):
    import auslese
    import geometrie as geo
    import modell
    p424,p423,p422=paths
    reference=read(p424/'Ergebnisse.json');archive=read(p422/'Ergebnisse.json')
    old_data=read(p423/'Ergebnisse.json')['Praeparationen']
    positions=read(p423/'eingaben/Ortszeugen.json')
    pair=read(p422/'eingaben/Vergleichspaar.json')
    old,_=modell.make(pair,archive['Vergangenheit_22'],archive['Zukunft_22'])
    exteriors=set(geo.EMPTY)
    exterior_order=sorted((i,j) for i,j in old if i in exteriors and j in exteriors)
    assert exterior_order==[(17,22),(20,22)] and len(old)==161
    assert not any(j==a for i,j in exterior_order for a,b in exterior_order)
    orders={}
    def store(rel):
        pairs=sorted(rel)
        key=sha256(json.dumps(pairs,separators=(',',':')).encode()).hexdigest()
        orders[key]=pairs
        return key
    result={'Basiscommit':BASE,'N23_Ordnung':store(old),'N23_Aussenkandidaten':sorted(exteriors),
            'N23_Aussenrelation':exterior_order,'maximale_Stationskette':2,'Praeparationen':{}}
    for side in ('heavy','light'):
        f=archive['Randpraeparationen'][side]['Zwei_Links_Parameterrechteck']
        t,y,w=([geo.I(*a) for a in f[key]] for key in ('normierte_Uhren','rohe_Uhren','Gewichte'))
        assert {i for i,q in enumerate(w) if q.l==q.h==0}==exteriors
        assert sum(q.l>0 for q in w)==19
        p=geo.points(positions[side]['gleiches_Seitenbit'],t,17)
        assert all(t[10].l>q.h for i,q in enumerate(t) if i!=10)
        n25,one=nahecho.full_band(t,p,old,geo)
        k=wirkung.future_extension(old,n25,25)
        direct={str(i):[(j,k[i,j]) for j in (23,24) if (i,j) in k] for i in (4,12)}
        assert [j for j,v in direct['4']]==[23] and [j for j,v in direct['12']]==[24]
        one.update({'Ordnung_SHA256':store(n25),'einzelne_Uhrzeilen':direct,'freie_neue_Uhren':2})
        counter=gegenzentrum.test(t,p,set(map(tuple,pair['relation'])),old,
                      old_data[side]['gleiches_Seitenbit']['17']['Erweiterte_Kontrollen'],geo,auslese)
        assert counter['gleiche_Rangfolge_wie_Referenz'] and F(counter['absolute_Zeitdifferenz_unter'])<F(22,1_000_000)
        rings=sechsstrahl.run(p[17],t[17],t[10],geo,gegenzentrum.SHIFT)
        for row in rings:
            shift=gegenzentrum.SHIFT if row['verschoben'] else (0,0,0)
            times,rel=sechsordnung.build(t,p,old,row['Radius_Soll'],shift,geo)
            k=wirkung.future_extension(old,rel,35)
            reduction=wirkung.forced_zero(k,35,modell.FREE)
            assert not reduction['unentschieden']
            row.update({'Ordnung_SHA256':store(rel),'Paarzahl':len(rel),'Gewichtsreduktion':reduction,
                        'D_Abstand_von_null':wirkung.inserted_D(times,y,k,geo),
                        'freie_neue_Uhren':12,'erste_Amplituden':[1]*6})
        result['Praeparationen'][side]={'Sender_17':nahecho.box(t[17]),'Ende_Archiv_10':nahecho.box(t[10]),
                  'Terminaltest':wirkung.terminal(old,y,geo),'Ein_Strahl_Tangentialfamilie':one,
                  'Ein_Strahl_freies_Zentrum':counter,'Sechs_Nahechos':rings,
                  'Realisierungen_PR424':radar(old,t,p,y,reference['Praeparationen'][side],geo,store,modell.FREE)}
    for key,n in [('physische_P3_Punkte',60),('physische_Pilotradien',8)]:
        assert reference[key]=={'Anzahl':n,'Status':'NOT_RUN'}
        result[key]=reference[key]
    result['Ordnungen']=orders
    return result


if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--schreiben',action='store_true',help='Ergebnisregister lokal neu erzeugen')
    with inputs() as paths:
        data=evaluate(paths)
    encoded=(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
    target=ROOT/'Ergebnisse.json'
    if args.parse_args().schreiben:
        target.write_bytes(encoded)
    else:
        assert target.read_bytes()==encoded,'Ergebnisregister weicht ab'
    print('PASS · 2 stationäre Präparationen · 434 Terminalvarianten je Präparation · 24 alte Radarkontrollen · 6 neue Sechsstrahlkontrollen · 6 siebte Echos · 8/60 physisch NOT_RUN')

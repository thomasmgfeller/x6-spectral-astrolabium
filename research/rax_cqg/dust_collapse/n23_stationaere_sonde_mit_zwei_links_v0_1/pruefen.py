"""Prüft Vorzeichenbilanz, lokale Existenz, Uhrfenster und die flache Einbettung."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from brueche import I
from gegenrechnung import verify
from modell import FREE, POS, make, evaluate
from stationaer import certify, causal_image, direct, fill
from stromsumme import compare
from uhrbilanz import prove

HERE=Path(__file__).resolve().parent
PAST=(0,1,17,20)
FUTURE=(7,8,9,10,21)
SIDES=('heavy','light')

def read(path):
    return json.loads((HERE/path).read_bytes())

def check_jacobian(field,seed,edges):
    """Independent exact central differences for a function quadratic in each coordinate."""
    y,w=([I(F(a)+F(b))/2 for a,b in field[k]]+[I()] for k in ('clock_box','weight_box'))
    c=[I(a) for a in seed['Y']+seed['w']]
    F0,J,_=evaluate(*fill(y,w,c),edges,I())
    direct0=direct(*fill(y,w,c),edges)
    assert all(a.data()==b.data() for a,b in zip(F0,direct0,strict=True))
    step=F(1,1024)
    for j in range(len(c)):
        plus,minus=c.copy(),c.copy()
        plus[j]+=step; minus[j]-=step
        f1=direct(*fill(y,w,plus),edges)
        f2=direct(*fill(y,w,minus),edges)
        for i,(a,b) in enumerate(zip(f1,f2,strict=True)):
            value=(a-b)/(2*step)
            assert value.l==value.h==J[i][j].l==J[i][j].h
    return len(c)**2

def replay_previous():
    with TemporaryDirectory() as tmp, ZipFile(HERE/'eingaben/PR421_Pruefpaket.zip') as archive:
        assert archive.testzip() is None
        archive.extractall(tmp)
        subprocess.run([sys.executable,'-B',str(Path(tmp)/'pruefen.py')],cwd=tmp,check=True,
                       stdout=subprocess.PIPE)
        result=json.loads((Path(tmp)/'Ergebnisse.json').read_bytes())
        return result['Terminaltest']['zusaetzlicher_Koeffizient_lambda_auf_22_21']['ausgeschlossen_bis_einschliesslich']

def run():
    provenance=read('Herkunft.json')
    for name,entry in provenance['Quellen'].items():
        assert sha256((HERE/name).read_bytes()).hexdigest()==entry['sha256'],name
    pair=read('eingaben/Vergleichspaar.json')
    xyz=[tuple(map(F,row)) for row in read('eingaben/Ortskoordinaten.json')]
    seeds=read('eingaben/Startwerte.json')
    rel,edges=make(pair,PAST,FUTURE)
    result={'Basiscommit':provenance['Commit'],'Ordnung_N22':pair['order_id'],
            'Vergangenheit_22':PAST,'Zukunft_22':FUTURE,'Uhrzeilen':compare(rel,edges),
            'wiederholte_Schranke_aus_PR421':replay_previous(),'Randpraeparationen':{}}
    assert result['wiederholte_Schranke_aus_PR421']=='68/13'
    nominal=dict(edges)
    nominal[22,21]+=100
    nominal[22,7]-=F(89,8)
    assert nominal[22,21]==101 and nominal[22,7]==-F(81,8)
    old=set(map(tuple,pair['relation']))
    for side,scale in zip(SIDES,(1,16),strict=True):
        field=pair[side]
        original=causal_image(xyz,[I(*v) for v in field['normalized_clocks']],old)
        assert original=={'gleich':231,'abweichend':[],'offen':[]}
        proof=prove(field,scale)
        alt=verify(field,scale)
        assert F(proof['obere_Grenze_eta']) < -F(137,250)
        center=certify(field,seeds[side],rel,edges,xyz,side)
        robust=certify(field,seeds[side],rel,edges,xyz,side,robust=True)
        for case in (center,robust):
            flat=case['flacher_Ordnungsvergleich']
            assert not flat['offen'] and len(flat['abweichend'])==(23 if side=='heavy' else 22)
        result['Randpraeparationen'][side]={'Dyadischer_Beweis':proof,'Rationale_Gegenrechnung':alt,
                'Kontrolle_alte_Koordinaten_und_Uhren':original,
                'abgeglichene_Jacobi_Eintraege':check_jacobian(field,seeds[side],nominal),
                'Zwei_Links_Nennpunkt':center,'Zwei_Links_Parameterrechteck':robust}
    result.update({'lambda_allein':'AUSGESCHLOSSEN_ALLE_REELLEN_WERTE',
                   'eta_allein':'AUSGESCHLOSSEN_DURCH_PR421','Zusatzkoeffizienten':{'lambda':'100','eta':'-89/8'},
                   'physische_Pilotradien':{'Anzahl':8,'Status':'NOT_RUN'},
                   'physische_P3_Punkte':{'Anzahl':60,'Status':'NOT_RUN'}})
    return result

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Python ohne -O starten.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ausgabe',action='store_true')
    args=parser.parse_args()
    data=(json.dumps(run(),ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    path=HERE/'Ergebnisse.json'
    if args.ausgabe:
        path.write_bytes(data)
    else:
        assert data==path.read_bytes(),'Ergebnisregister weicht ab'
    print('PASS Ein-Link-Ausschluss, zwei Vorzeichenrechnungen, vier Kontraktionsnachweise und Einbettungskontrollen.')

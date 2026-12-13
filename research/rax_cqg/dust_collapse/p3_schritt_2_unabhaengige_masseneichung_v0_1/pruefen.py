"""Unveränderte Quelldaten prüfen und sämtliche neuen Zertifikate nachrechnen."""
from pathlib import Path
from fractions import Fraction as F
from tempfile import TemporaryDirectory
import argparse
import hashlib
import json
import shutil
import subprocess
import sys

from aussenmessung import pruefen as aussen
from staub import auswerten
from materiestandard import messen
from praefix import pruefen as praefix

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'quellen'
CONTRACT='d4725c374e915230f21de82b7addcca77d10c74fbf1f4c83be2629ce13b93794'

def lesen(name):
    return json.loads((SRC/name).read_bytes())

def run():
    if not __debug__:
        raise RuntimeError("Ohne -O starten")
    assert hashlib.sha256((ROOT/'Pruefvertrag.md').read_bytes()).hexdigest()==CONTRACT
    for fname,entry in lesen('Herkunft.json')['dateien'].items():
        assert hashlib.sha256((SRC/fname).read_bytes()).hexdigest()==entry['sha256'],fname
    with TemporaryDirectory() as tmp:
        work=Path(tmp)
        (work/'input').mkdir()
        for source,dest in [('N22-Nullpruefer.py','pruefen.py'),('paar.json','input/Vergleichspaar.json'),
                            ('null.json','Ergebnisse.json'),('Nullkontrolle.tsv','Nullkontrolle.tsv')]:
            shutil.copyfile(SRC/source,work/dest)
        subprocess.run([sys.executable,'-B','pruefen.py'],cwd=work,check=True,stdout=subprocess.PIPE)
    n22,n23,pair=map(lesen,['N22.json','N23.json','paar.json'])
    assert n22['selected_pair']==pair and pair['external_mass_standard'] is None
    assert lesen('null.json')['independent_positive_mass_standard'] is None
    assert F(str(lesen('P3.json')['primary_tolerances']['mass_or_flux_over_M']))==F(1,50)
    assert lesen('P3-Zulassung.json')['physical_pass'] is False
    assert lesen('Schritt1.json')['P3']['Status']=='HOLD'
    assert len(n22['physical_targets'])==8 and n22['P3_NOT_RUN']==60
    assert n23['physische_P3_Punkte']['Status']=='NOT_RUN'
    assert 'unabhaengige_Taktkontrolle' in lesen('Stationsuhren.json')
    assert 'absolute Längeneinheit' in (SRC/'Stationsuhren.md').read_text()
    return {'Staub':auswerten(pair,n22,n23),'Gravitationskontrolle':aussen(),
            'klassischer_Materietransfer':messen(),'Praefix1564':praefix(),
            'physische_Masseneichung':{'Status':'HOLD','externer_positiver_Standard':None,
              'Verstaerkung':None,'zurueckgehaltene_Masse':None,
              'fehlender_Kanal':'Zwei gemeinsam präparierte statische Aussenstationen mit Eigenbeschleunigung und Frequenztransfer oder ein anderer unabhängiger Standard'},
            'P3':{'Pilotradien_NOT_RUN':8,'Pruefpunkte_NOT_RUN':60}}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--erzeugen',action='store_true')
    args=parser.parse_args()
    result=json.dumps(run(),indent=2,sort_keys=True,ensure_ascii=False)+'\n'
    path=ROOT/'Ergebnisse.json'
    if args.erzeugen:path.write_bytes(result.encode())
    elif path.read_bytes()!=result.encode():raise SystemExit('Ergebnisse weichen ab')
    print('PASS · Quelldaten, Vakuum, vollständige Schnittprüfung, Modelltransfer und Aussenmessung')

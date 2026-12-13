"""Offline-Prüfung der Ursprungsdaten, der Pfade und der synchronisierten Flächenauslese."""
from fractions import Fraction as F
from hashlib import sha256
import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from ordnung import auswerten
from kontrollen import run
from schnittmessung import kontrollieren
from empfang import auswerten as empfang

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'quellen'
PLAN='68bf7120d55a249c50ccf7786a8ef55c2e3383708ba93d0182240f36aedfff08'

def daten(name):
    return json.loads((SRC/name).read_bytes())


def archiv(name):
    with ZipFile(SRC/name) as z, TemporaryDirectory() as tmp:
        assert z.testzip() is None
        for row in z.read('SHA256SUMS').decode().splitlines():
            digest,path=row.split(None,1)
            assert sha256(z.read(path.strip())).hexdigest()==digest
        z.extractall(tmp)
        result=subprocess.check_output([sys.executable,'-B','pruefen.py'],cwd=tmp)
        if name.startswith('N22'):
            assert json.loads(result)==json.loads(z.read('Ergebnis.json'))
        else:assert 'PASS' in result.decode()
    return 'PASS'


def execute():
    if not __debug__:raise RuntimeError('Ohne -O starten')
    assert sha256((ROOT/'Pruefvertrag.md').read_bytes()).hexdigest()==PLAN
    for name,v in daten('Herkunft.json')['Dateien'].items():
        assert sha256((SRC/name).read_bytes()).hexdigest()==v['sha256']
    states=auswerten(daten('N22.json'),daten('N23.json'))
    simulations,witness=run()
    pilot=daten('P3_Pilot.json')
    assert F(str(daten('P3_Plan.json')['primary_tolerances']['R']))==F(1,20)
    assert daten('Schritt2.json')['P3']=={'Pilotradien_NOT_RUN':8,'Pruefpunkte_NOT_RUN':60}
    for key,old in [('0.25','1/4'),('4','4')]:
        l,h=map(F,pilot['p3_reference_check']['reference'][old]['radius_bounds_exact'])
        for station in ('nah','fern'):
            a,b=map(F,simulations[station+'/'+key+'/stern']['R_wahr'])
            assert a<=l<=h<=b
    assert all(pilot['physical'][k] is None for k in ('radius_M_1_4','radius_M_4'))
    for state in states.values():
        assert state['positive_Pfade']==6 and state['alle_Fenstermarken']['Anteil']==[0,0]
        assert state['Vier_Marken']['auf_positiven_Hassepfaden']['maximale_Antikette']==3
    for k,v in simulations.items():
        for name,p in v['Profile'].items():
            assert p['Auslese']['Radiusband']==p['Auslese']['Flaechenband']=='PASS'
        if k.startswith('nah/') and k.endswith('/stern'):
            assert v['Frequenz_aus_einfachem_Takt']['standard']['Radiusband']!='PASS'
        early=v['Zeit']['nach_lokal_bestaetigter_Eichung']
        expected=k.startswith('nah/') and k!='nah/4/halb'
        assert early==('JA' if expected else 'NEIN')
    return dict(Staubordnungen=states,klassische_Kontrollen=simulations,
                falsche_Reflektormarke=witness,Materialsehnen=kontrollieren(simulations),
                leere_Empfaenger=empfang(daten('N22.json'),daten('N23.json')),
                P3=dict(Status='HOLD',Radius_physisch=None,Flaeche_physisch=None,
                        Pilotradien_NOT_RUN=8,Pruefpunkte_NOT_RUN=60))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--erzeugen',action='store_true')
    parser.add_argument('--mit-quellpruefungen',action='store_true')
    args=parser.parse_args()
    out=json.dumps(execute(),indent=2,ensure_ascii=False,sort_keys=True)+'\n'
    p=ROOT/'Ergebnisse.json'
    if args.erzeugen:p.write_bytes(out.encode())
    elif out.encode()!=p.read_bytes():raise SystemExit('Ausgabe weicht vom Ergebnisregister ab')
    if args.mit_quellpruefungen:
        for z in ('N22_Flaechenkontrolle.zip','N23_Einbettung.zip'):print(z,archiv(z))
    print('PASS · Pfade, Fenster, Lichtlaufzeiten, Flächenintervalle und Materialgegenprobe')

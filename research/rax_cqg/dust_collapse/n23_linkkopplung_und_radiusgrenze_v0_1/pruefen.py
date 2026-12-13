"""Alle Ergebnisse offline reproduzieren. Python ab 3.10, Standardbibliothek."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path

from gegenprobe import verify
from geometrie import audit
from terminal import PAST, FUTURE, certify, check_rows

ROOT=Path(__file__).resolve().parent

def read(name):
    return json.loads((ROOT/name).read_bytes())

def build():
    source=read('Herkunft.json')
    for name,entry in source['Dateien'].items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==entry['sha256'],name
    pair=read('eingaben/Vergleichspaar.json')
    check_rows(pair)
    for s in ('heavy','light'):
        assert Q(pair[s]['weight_box'][21][0])>0
    B=Q(9,4)
    threshold=17/(1+B)
    assert B**2/68 < Q(1,2)
    assert threshold==Q(68,13) and threshold*B/(17-threshold)==1
    return {'Ordnung_alt':pair['order_id'],'Vergangenheit_22':PAST,'Zukunft_22':FUTURE,
            'Stationspruefung':{s:{'Zweierteilung':certify(pair[s]),'Dreierteilung':verify(pair[s])}
                               for s in ('heavy','light')},
            'Terminaltest':{'untere_Schranke_H_strikt':str(-B),'notwendige_Alternative':['G21/w21 > 1','D21 > 1/2'],
                            'zusaetzlicher_Koeffizient_lambda_auf_22_21':{
                                'ausgeschlossen_bis_einschliesslich':str(threshold),
                                'groessere_Werte':'OFFEN','obere_Schranke_D21_bei_negativem_lambda':str(B**2/68)}},
            'Geometrie':audit(pair,read('eingaben/Ortskoordinaten.json'),read('eingaben/Linkvergleich.json')),
            'physische_Pilotradien':{'Anzahl':8,'Status':'NOT_RUN'},
            'physische_P3_Punkte':{'Anzahl':60,'Status':'NOT_RUN'}}

def main():
    if not __debug__:
        raise RuntimeError('Für die Zertifikatsprüfung Python ohne -O starten.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ausgabe',action='store_true',help='Ergebnisregister neu schreiben')
    options=parser.parse_args()
    data=(json.dumps(build(),indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    dest=ROOT/'Ergebnisse.json'
    if options.ausgabe:
        dest.write_bytes(data)
    else:
        assert dest.read_bytes()==data,'Das Ergebnisregister weicht ab.'
    print('PASS Feldzeilen, zwei unabhängige Überdeckungen, Kopplungsschranke, Radius-Gegenpaar und Zentrumskontrolle.')

if __name__=='__main__':
    main()

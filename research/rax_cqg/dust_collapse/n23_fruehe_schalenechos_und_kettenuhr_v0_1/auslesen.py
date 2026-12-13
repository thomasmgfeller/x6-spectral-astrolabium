"""Vorhersagen aus der Datei mit frühen Stationsmeldungen. Benötigt nur lesen.py und arithmetik.py."""
import argparse
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from lesen import predict


def encode(value):
    return (json.dumps(value,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()


def evaluate(packet):
    nominal=predict(packet)
    assert nominal['Status']=='VORHERSAGE'
    largest={'Laufzeit':F(0),'Arealradius':F(0)}
    intersections={}
    digest=sha256()
    n=0
    for perturb in product((-1,0,1),repeat=3):
        obs=deepcopy(packet)
        for shot,j in zip(obs['Posteingang'],perturb,strict=True):
            lo,hi=shot['Taktbereich']
            shot['Taktbereich']=[lo+j,hi+j]
        pred=predict(obs)
        assert pred['Status']=='VORHERSAGE'
        for k in largest:
            largest[k]=max(largest[k],F(pred[k]['relativer_Fehler_hoechstens']))
            lo,hi=map(F,pred[k]['Intervall'])
            if k in intersections:
                a,b=intersections[k]
                lo,hi=max(a,lo),min(b,hi)
            intersections[k]=lo,hi
        digest.update(encode(pred))
        n+=1
    return {'nominal':nominal,'alle_27':{k:str(v) for k,v in largest.items()},
            'gemeinsamer_Einschluss':{k:list(map(str,v)) for k,v in intersections.items()},
            'Anzahl_Meldungen':n,'Einzelrechnungen_SHA256':digest.hexdigest()}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fruehe_meldungen',type=Path)
    parser.add_argument('ausgabedatei',type=Path)
    args=parser.parse_args()
    packets=json.loads(args.fruehe_meldungen.read_bytes())
    result={k:evaluate(v) for k,v in packets.items()}
    args.ausgabedatei.write_bytes(encode(result))

"""Vollständige Nachrechnung mit rationaler Arithmetik und dem versiegelten Vorgänger."""
import argparse
import json
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from auslese import centre_control, complete_controls, event_readout
from geometrie import (COLLAR, EMPTY, SIDES, I, Q, classify, collar_obstruction,
                       common_scale, diff, norm2, points, square, timing)

HERE = Path(__file__).resolve().parent
SOURCE_SHA = '53d31f19e46250da5b80f755a15c291b1b4b5b5754d47ac64830d872ff41611f'


def load_source():
    path = HERE/'eingaben/PR422_Pruefpaket.zip'
    assert sha256(path.read_bytes()).hexdigest() == SOURCE_SHA
    with TemporaryDirectory() as tmp, ZipFile(path) as archive:
        sums = archive.read('SHA256SUMS')
        assert sha256(sums).hexdigest() == '7d4f2f4eb402940cb77529b7dd3f0b3d432a56a3a235919bb898fb7690f9e933'
        names = set()
        for row in sums.decode().splitlines():
            digest,name = row.split('  ',1)
            assert sha256(archive.read(name)).hexdigest() == digest, name
            names.add(name)
        assert names | {'SHA256SUMS'} == set(archive.namelist())
        archive.extractall(tmp)
        subprocess.run([sys.executable,'-B','pruefen.py'],cwd=tmp,check=True,stdout=subprocess.PIPE)
        return [json.loads(archive.read(n)) for n in ('Ergebnisse.json',
                'eingaben/Vergleichspaar.json','eingaben/Ortskoordinaten.json')]


def check_probe(p,t,rel,a):
    # Unabhängig von der Division zur Berechnung des interpolierten Ortes.
    dur = t[21]-t[a]
    elapsed = t[22]-t[a]
    assert 0 < elapsed.l <= elapsed.h < dur.l
    for i in range(22):
        v = [dur*(start-here)+elapsed*(end-start)
             for start,end,here in zip(p[a],p[21],p[i],strict=True)]
        cone = square(t[22]-t[i])*square(dur)-norm2(v)
        if (i,22) in rel or (22,i) in rel:
            assert cone.l > 0
        else:
            assert cone.h < 0


def run():
    source,pair,coords = load_source()
    assert pair['external_mass_standard'] is None
    assert pair['physical_radius_heavy'] is None and pair['physical_radius_light'] is None
    archive = [[I(v) for v in row] for row in coords]
    old = set(map(tuple,pair['relation']))
    rel = old | {(i,22) for i in source['Vergangenheit_22']} | {(22,j) for j in source['Zukunft_22']}
    assert len(old)==152 and len(rel)==161
    witnesses = json.loads((HERE/'eingaben/Ortszeugen.json').read_bytes())
    clocks = {}
    out = {}
    for side in SIDES:
        ref = source['Randpraeparationen'][side]
        box = ref['Zwei_Links_Parameterrechteck']
        assert Q(box['Gebiet_plus_minus'])==Q(1,10**7)
        t = clocks[side] = [I(*v) for v in box['normierte_Uhren']]
        for i,v in enumerate(box['Gewichte']):
            w = I(*v)
            assert (w.l == w.h == 0) if i in EMPTY else (w.l > 0)
        assert len(box['Gewichte']) == 23
        sets = witnesses[side]
        p = points(sets['sieben_Randorte'],t)
        moved = [i for i in COLLAR if any(x.l!=y.l for x,y in zip(p[i],archive[i],strict=True))]
        assert moved == [10]
        out[side] = {'Randwiderspruch':collar_obstruction(archive,t,rel),
                     'sieben_Randorte':{'geaenderte_Randorte':moved,'Paare':classify(p,t,rel),
                     'Verschiebung_10_quadratisch':norm2(diff(p[10],archive[10])).data()}}
        for label in ('gleiches_Seitenbit','wechselndes_Seitenbit'):
            cases = {}
            for channel in (17,20):
                p = points(sets[label],t,channel)
                check_probe(p,t,rel,channel)
                row = {'Paare':classify(p,t,rel),'Kugeltest':event_readout(p,t,label)}
                if label=='gleiches_Seitenbit':
                    row['Erweiterte_Kontrollen'] = complete_controls(p,t,old,rel)
                    row['Unabhaengig_vorgegebenes_Zentrum'] = centre_control(p,t)
                cases[str(channel)] = row
            out[side][label] = cases
    return {'Basiscommit':'17becb70814aceb0e130da5c78478de38e49d5a4','Ordnung':pair['order_id'],
            'gemeinsame_Metrik':common_scale(clocks,rel),'zeitliche_Abtastung':timing(clocks),
            'Praeparationen':out,'physische_Pilotradien':source['physische_Pilotradien'],
            'physische_P3_Punkte':source['physische_P3_Punkte']}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Python ohne -O starten.')
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--ausgabe',action='store_true')
    flag = arg.parse_args()
    data = (json.dumps(run(),indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    dest = HERE/'Ergebnisse.json'
    if flag.ausgabe:
        dest.write_bytes(data)
    else:
        assert data==dest.read_bytes(),'Register weicht ab.'
    print('PASS · Vorgänger, Dreiecks- und Randwidersprüche, zehn vollständige Kegeltests, Sondenzeiten und Kugelfamilien.')

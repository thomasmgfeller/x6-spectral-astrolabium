"""Alle Zertifikate und Prognosen aus dem archivierten Eingang reproduzieren."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

from gegenprobe import audit, lower_bound
from modell import CLOCKS, POSES, ROOT, encode, inputs, order_test, predictions, sources

PRED = '864077150b418c51e6c6f12746b5aa43ecdbaec2f7bcf26e0ccc7c83b9f80a9f'


def run():
    with sources() as base:
        subprocess.run([sys.executable,'-B','pruefen.py'],cwd=base/'425',check=True)
        archive,rel,_,cases = inputs(base)
        p = predictions(cases)
        assert sha256(encode(p)).hexdigest()==PRED
        assert (ROOT/'Prognosen.json').read_bytes()==encode(p)
        local = order_test(archive,cases)
        ticks = audit(base,p,rel,archive,local)
        bounds = {side: {channel:str(lower_bound([p['/'.join((side,pose,channel))]
                         for pose in POSES])) for channel in CLOCKS} for side in cases}
        return {'Quelle_main':'09759ab9e0ab84edd62020bcc7595c40bc975114',
                'diskreter_Streutest':local,'unabhaengige_Taktkontrolle':ticks,
                'Untergrenze_relativer_Erstechofehler_aus_intrinsischem_Datensatz':bounds,
                'physische_Pilotradien':archive['physische_Pilotradien'],
                'physische_P3_Punkte':archive['physische_P3_Punkte']}


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Ohne -O starten.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ausgabe',type=Path,help='Ergebnisregister in eine Datei schreiben.')
    args=parser.parse_args()
    payload=encode(run())
    if args.ausgabe:
        args.ausgabe.write_bytes(payload)
    else:
        assert (ROOT/'Ergebnisse.json').read_bytes()==payload
    print('PASS · Diskreter Streutest, Prognosen und unabhängiger Uhrzähler.')

"""Vollständige Simulation und unabhängiger erneuter Aufruf des Zähllesers."""
import argparse
import csv
from dataclasses import asdict
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

from auswerten import kodieren, MUS, SPALTEN
from leser import Ordnung, alt, zaehlen
from modell import archiv, direktordnung, erweitern, streuen

ROOT = Path(__file__).resolve().parent
PLAN = 'd885ccba88a34e57ce8815b3500215f0425176897ba8c8498ed7d08086a6a905'


def material(o, bits):
    return dict(zip(o.neue_ids,bits.tolist(),strict=True))


def erzeuge():
    referenz = archiv()
    # Ergänzende Technikprobe für eine neue zeitartige Kante im kurzen Fenster.
    kurze_kette = np.array([[15/32,10.,0.,-.25],
                            [16/32,10.01,0.,-.25],
                            [17/32,10.02,0.,-.25],
                            [16/32,11.0,0.,-.25]])
    probes = erweitern(referenz,kurze_kette)
    assert probes.relation == direktordnung(np.vstack((referenz[0],kurze_kette)))
    assert {(23,24),(24,25),(23,25)} <= set(probes.relation)
    out = io.StringIO(newline='')
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(SPALTEN)
    belege = {}
    diagnosen = dict(Realisationen=0,Zusatzereignisse=0,Brutepaarvergleiche=0,
                     Vergleiche_Archiv_neu=0,Relationen_neu_neu=0)
    for mu in MUS:
        for rolle,umfang in enumerate((2048,512,1023,2048)):
            for welt in (range(1) if rolle==0 else range(2)):
                rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261202,mu,rolle,welt])))
                for i in range(umfang):
                    punkte,seiten = streuen(rng,mu)
                    o = erweitern(referenz,punkte)
                    assert alt(o)==(1024,2048)
                    n,k = zaehlen(o,material(o,seiten[welt]))
                    partner = -1
                    if rolle==0:
                        gross = material(o,seiten[1])
                        n2,partner = zaehlen(o,gross)
                        assert n==n2 and partner-k==np.count_nonzero(seiten[0]!=seiten[1])
                    writer.writerow((mu,rolle,welt,i,n,k,partner))
                    diagnosen['Realisationen']+=1
                    diagnosen['Zusatzereignisse']+=n
                    for a,b in o.relation:
                        if max(a,b)>=23:
                            key = 'Relationen_neu_neu' if min(a,b)>=23 else 'Vergleiche_Archiv_neu'
                            diagnosen[key]+=1
                    if i<4:
                        assert o.relation == direktordnung(np.vstack((referenz[0],punkte)))
                        diagnosen['Brutepaarvergleiche']+=1
                    if i==0 and rolle==0:
                        # Vollständiges Beispielregister auf den gemeinsamen anonymen Ereignis-IDs.
                        belege[str(mu)] = dict(alt=asdict(o),innen_klein=seiten[0].tolist(),
                                               innen_gross=seiten[1].tolist())
                        for j in range(2):
                            ids = tuple(reversed(o.neue_ids))
                            mapping = dict(zip(o.neue_ids,ids))
                            renamed = Ordnung(o.archiv_aussen,ids,tuple(sorted(
                                (mapping.get(a,a),mapping.get(b,b)) for a,b in o.relation)))
                            bits = {mapping[a]:v for a,v in material(o,seiten[j]).items()}
                            assert zaehlen(renamed,bits) == zaehlen(o,material(o,seiten[j]))
                            if bits:
                                bits.pop(next(iter(bits)))
                                try: zaehlen(renamed,bits)
                                except ValueError: pass
                                else: raise AssertionError('fehlende Meldung')
    return out.getvalue().encode(),kodieren(dict(Beispiele=belege,Kontrollen=diagnosen))


def haupt(erzeugen):
    if not __debug__:raise ValueError('Prüfer ohne -O ausführen')
    assert sha256((ROOT/'Pruefvertrag.md').read_bytes()).hexdigest()==PLAN
    zaehlungen,kontrollen = erzeuge()
    for name,data in [('Zaehlregister.csv',zaehlungen),('Registerbeispiele.json',kontrollen)]:
        if erzeugen:(ROOT/name).write_bytes(data)
        else:assert (ROOT/name).read_bytes()==data,name
    ergebnis = subprocess.check_output([sys.executable,'-B',str(ROOT/'auswerten.py'),str(ROOT/'Zaehlregister.csv')])
    if erzeugen:(ROOT/'Ergebnisse.json').write_bytes(ergebnis)
    else:assert (ROOT/'Ergebnisse.json').read_bytes()==ergebnis
    print('PASS · Reproduktion, Register, Archivbeziehungen und isolierte Radiusauslese')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--erzeugen',action='store_true')
    haupt(parser.parse_args().erzeugen)

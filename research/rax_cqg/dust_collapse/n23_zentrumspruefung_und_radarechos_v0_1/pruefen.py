"""Vorgänger verifizieren und die N23-Zentrumsprüfung offline bytegenau reproduzieren."""
import argparse
from contextlib import contextmanager
from fractions import Fraction as F
from hashlib import sha256
from heapq import heappush,heappop
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from oertlich import check
from gegenrichtung import gegenort,linse
from echo import tests as echo_tests, blind_tests
from schranken import ereignisschwerpunkt, untergrenze, weggrenzen, winkel
from strom import brauchbare_kanten, pruefe_strom

ROOT=Path(__file__).resolve().parent
COMMIT='b2fbd061c7febe0b695a8c07cd93ad8c426887bd'


@contextmanager
def vorgaenger():
    raw=(ROOT/'eingaben/PR423_Pruefpaket.zip').read_bytes()
    assert sha256(raw).hexdigest()=='f8e72502f95e4fc114fba28f42931550a39bb4574acecbb22c67593d2b75b929'
    with TemporaryDirectory() as tmp, ZipFile(BytesIO(raw)) as first:
        bundle=Path(tmp)/'pr423'
        manifest=first.read('SHA256SUMS')
        assert sha256(manifest).hexdigest()=='906f58633cacf0ccaa0db3d9e3edd5d8897b7785166e2237b82e308fb8a6201e'
        names={'SHA256SUMS'}
        for line in manifest.decode().splitlines():
            digest,name=line.split('  ',1)
            assert digest==sha256(first.read(name)).hexdigest(),name
            names.add(name)
        assert set(first.namelist())==names
        first.extractall(bundle)
        subprocess.run([sys.executable,'-B','pruefen.py'],cwd=bundle,stdout=subprocess.PIPE,check=True)
        sub=Path(tmp)/'pr422'
        with ZipFile(bundle/'eingaben/PR422_Pruefpaket.zip') as second:
            second.extractall(sub)
        sys.path[:0]=[str(bundle),str(sub)]
        try:
            yield bundle,sub
        finally:
            del sys.path[:2]


def kontrollwege(t,rel,D):
    # Zweite, quellweise Berechnung auf dem ungerichteten gewichteten Kausalgraphen.
    graph=[[] for _ in t]
    for a,b in rel:
        gap=t[b].h-t[a].l
        graph[a].append((b,gap))
        graph[b].append((a,gap))
    for src in range(len(t)):
        queue=[(F(0),src)];known={src:F(0)}
        while queue:
            d,i=heappop(queue)
            if known[i]!=d:
                continue
            for j,step in graph[i]:
                nd=d+step
                if j not in known or nd<known[j]:
                    known[j]=nd
                    heappush(queue,(nd,j))
        assert [known[i] for i in range(len(t))]==D[src]


def run():
    with vorgaenger() as (bundle,sub):
        from brueche import I
        from geometrie import points,square,norm2,diff
        from modell import make,COLLAR,POS,ZERO
        prior=json.loads((sub/'Ergebnisse.json').read_bytes())
        pair=json.loads((sub/'eingaben/Vergleichspaar.json').read_bytes())
        witnesses=json.loads((bundle/'eingaben/Ortszeugen.json').read_bytes())
        rel,edges=make(pair,prior['Vergangenheit_22'],prior['Zukunft_22'])
        result={}
        for side in ['heavy','light']:
            s=prior['Randpraeparationen'][side]['Zwei_Links_Parameterrechteck']
            t,y,w=([I(*v) for v in s[k]] for k in ('normierte_Uhren','rohe_Uhren','Gewichte'))
            c=[(v-F(1,2))/8 for v in t]
            positive=[i for i,v in enumerate(w) if v.l>0]
            assert set(positive)==set(POS)|set(COLLAR)
            assert all(w[i].l==w[i].h==0 for i in ZERO)
            D=weggrenzen(t,rel)
            kontrollwege(t,rel,D)
            L=untergrenze(t,c,rel,positive)
            einfach=L
            L,linsenbericht=linse(t,c,D,rel,side,einfach,I,square)
            U={name:ereignisschwerpunkt(D,w,c,ids) for name,ids in
               [('alle_19',positive),('innen_11',POS),('Rand_8',COLLAR)]}
            assert L>F(709,1000) and max(U.values())<F(55,100)
            assert L-U['alle_19']>(F(73,100) if side=='heavy' else F(77,100))
            J=brauchbare_kanten(t,y,w,edges,F(s['Gebiet_plus_minus']),I)
            flows=pruefe_strom(t,c,J,D,L,I)
            location={}
            for name,stored in witnesses[side].items():
                for channel in ([None] if name=='sieben_Randorte' else [17,20]):
                    p=points(stored,t,channel)
                    location[f'{name}_{channel or "frei"}']=check(p,t,c,side,name,channel,J,I,square,norm2,diff)
            result[side]={'Zweipunkt_Radius_unten':str(einfach),'Radius_unten':str(L),'Linsenbeweis':linsenbericht,'Radius_oben_bei_Ereignisschwerpunkt':{k:str(v) for k,v in U.items()},
                          'Abstand_vom_19er_Schwerpunkt_mindestens':str(L-U['alle_19']),
                          'Distanzen_zu_15_oben':list(map(str,D[15])),
                          'Strom':flows,'Winkel':winkel(D,c,L,ZERO),'Gegensonde':gegenort(t,c,D,L,rel),
                          'Radar_mit_freier_Schrumpfrate':blind_tests([F(x) for x in witnesses[side]['gleiches_Seitenbit'][17]],I),
                          'Zwei_Puls_Radar':echo_tests([F(x) for x in witnesses[side]['gleiches_Seitenbit'][17]],I),'Ortskontrollen':location}
        return {'Referenzcommit':COMMIT,'Praeparationen':result,'physische_Pilotradien':prior['physische_Pilotradien'],
                'physische_P3_Punkte':prior['physische_P3_Punkte']}


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Python ohne -O aufrufen.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ausgabe',action='store_true')
    args=parser.parse_args()
    output=(json.dumps(run(),indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    path=ROOT/'Ergebnisse.json'
    if args.ausgabe:
        path.write_bytes(output)
    else:
        assert output==path.read_bytes()
    print('PASS · Referenzpaket, Radiusuntergrenzen, Schwerpunkte, frühe Gegenrichtung, 6 Zwei-Puls- und 18 Drei-plus-eins-Radarkontrollen.')

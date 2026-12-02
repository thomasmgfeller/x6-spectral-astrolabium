"""Reproduce all exact package results using the Python standard library."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from brueche import I
from ordnung import ideals, relation
from terminal import chains, classify, refitted_chains
from elimination import resultant_audit
from material import archived_geometry, instrument, collapse_controls, decode, BASELINE

ROOT=Path(__file__).resolve().parent
ARCHIVE=ROOT/'quellen/PR435.zip'
SOURCES={'Pruefvertrag.md':'d97a5e3b2e90f1408dbe1ae20209844df7aed725130195e0644b51b1af8f3d53',
         'Messzusatz.md':'fd858fce39548f2c8753603b65cc361a93a26bfaeda34e9805de9c1e9ee0f8bb',
         'quellen/PR435.zip':'bf4fdef6abc70711011290dafddae7f7488d101cece8edaff412dacba3936e1f'}


def inputs(replay):
    for filename,digest in SOURCES.items():
        assert sha256((ROOT/filename).read_bytes()).hexdigest()==digest
    with ZipFile(ARCHIVE) as z:
        assert z.testzip() is None
        for line in z.read('SHA256SUMS').decode().splitlines():
            sha,path=line.split(None,1)
            assert sha256(z.read(path.strip())).hexdigest()==sha
        n22,n23,previous=[json.loads(z.read(n)) for n in
                          ['quellen/N22.json','quellen/N23.json','Ergebnisse.json']]
        with ZipFile(BytesIO(z.read('quellen/N23_Einbettung.zip'))) as embedded:
            coords=json.loads(embedded.read('eingaben/Ortszeugen.json'))
            with ZipFile(BytesIO(embedded.read('eingaben/PR422_Pruefpaket.zip'))) as original:
                assert original.read('brueche.py')==(ROOT/'brueche.py').read_bytes()
        if replay:
            with TemporaryDirectory() as tmp:
                z.extractall(tmp)
                subprocess.run([sys.executable,'-B','pruefen.py','--mit-quellpruefungen'],
                               cwd=tmp,check=True)
    return n22,n23,previous,coords


def run(replay):
    n22,n23,previous,coords=inputs(replay)
    edges=relation(n22,n23)
    sets=ideals(edges)
    row={s:v['Zwei_Links_Parameterrechteck'] for s,v in n23['Randpraeparationen'].items()}
    states={s:[I(*v) for v in r['rohe_Uhren']] for s,r in row.items()}
    normal={s:[I(*v) for v in r['normierte_Uhren']] for s,r in row.items()}
    assert all(F(15,32)<v[21].l<=v[21].h<F(17,32) for v in normal.values())
    assert all(F(r['Gewichte'][21][0])>0 for r in row.values())
    single={}
    for extra in (F(0),F(1,32),F(1,16)):
        single[str(extra)]=classify(sets,edges,states,extra,crosscheck=not extra)
    for side in states:
        assert Counter(v['Grund'] for v in single['1/32'][side])=={'UHR_ZU_FRUEH':26,'DICHTEZEILE':10}
    serial=chains(sets,edges,states)
    assert Counter(v['Grund'] for v in serial)=={'GLEICHES_VORZEICHEN':494,'POSITIVES_QUADRATISCHES_MINIMUM':1}
    refits={}
    for extra in (F(0),F(1,128),F(1,64)):
        refits[str(extra)]=refitted_chains(sets,edges,states,extra)
    for name in states:
        assert all('OFFEN' not in v['Endtests'] for v in refits['1/128'][name])
    audit=resultant_audit(sets,edges,states)
    assert all(len(v['Intervall_offen'])==0 and v['Resultante_sicher_ungleich_null']==495 for v in audit.values())
    geo=archived_geometry(coords,normal)
    arrays=instrument()
    for k,v in arrays.items():
        assert v['Radiusband']==('PASS' if k.startswith('fein/') else 'HOLD')
    assert decode({0:'X',BASELINE:'I'},'fein') is None
    classical=collapse_controls(previous)
    assert all(v['Radiusband']=='PASS' for k,v in classical.items() if k.endswith('/fein'))
    assert all(v['Radiusband']!='PASS' for k,v in classical.items() if k.endswith('/grob'))
    assert previous['P3']=={'Status':'HOLD','Flaeche_physisch':None,'Radius_physisch':None,
                            'Pilotradien_NOT_RUN':8,'Pruefpunkte_NOT_RUN':60}
    return dict(Stand='1a7688c67f0842a869a1d75ec1a9313bcc699032',
        Vergangenheitsideale=[sorted(p) for p in sets],Einzelereignis=single,
        Serielle_Paare_feste_Altfelder=serial,Serielle_Paare_freie_Altfelder=refits,
        Unabhaengige_Resultante=audit,Familien_am_Zielstempel=geo,
        Seitensonden_im_flachen_Modell=arrays,Seitensonden_im_klassischen_Kollaps=classical,
        P3=previous['P3'])


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Ohne -O starten')
    p=argparse.ArgumentParser()
    p.add_argument('--erzeugen',action='store_true')
    p.add_argument('--mit-quellpruefungen',action='store_true')
    args=p.parse_args()
    data=(json.dumps(run(args.mit_quellpruefungen),ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    out=ROOT/'Ergebnisse.json'
    if args.erzeugen:
        out.write_bytes(data)
    elif out.read_bytes()!=data:
        raise SystemExit('Ergebnisregister weicht ab')
    print('PASS · 36 Einzelanbindungen, 495 serielle Anbindungen je Zweig, Resultanten, Seitenmessungen und P3-Status')

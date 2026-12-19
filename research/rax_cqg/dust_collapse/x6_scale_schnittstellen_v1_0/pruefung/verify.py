# SPDX-License-Identifier: Apache-2.0
"""Prüfung ohne Netz. --extra setzt NumPy, SymPy und g++ voraus."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
import argparse,json,sys,subprocess as sp

P=Path(__file__).resolve().parent
PREVIOUS='X6_SCALE_A7_Zweigwahl'
BASEHASH='51767054543bd5c47c59a192f9fd5c93223acf93bba3affb6f019f5cb8834a41'
if not __debug__:
    raise RuntimeError('Ohne -O ausführen.')

def manifest(folder):
    covered=set()
    for row in (folder/'SHA256SUMS').read_text('utf8').splitlines():
        h,name=row.split('  ',1)
        f=folder/name
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        assert name not in covered and not f.is_symlink() and f.is_file()
        assert sha256(f.read_bytes()).hexdigest()==h,name
        covered.add(name)
    assert covered=={f.relative_to(folder).as_posix() for f in folder.rglob('*')
                     if f.is_file() and f!=folder/'SHA256SUMS' and
                     '__pycache__' not in f.parts and not f.name.startswith('.')}

def run(temp,opt):
    manifest(P)
    manifest(P/'python_causets')
    z=P/(PREVIOUS+'_Pruefpaket.zip')
    assert sha256(z.read_bytes()).hexdigest()==BASEHASH
    with ZipFile(z) as data:
        assert data.testzip() is None and len(set(data.namelist()))==len(data.namelist())==57
        data.extractall(temp)
    old=temp/PREVIOUS
    model=old/'basis/quellen/Modell.json'
    assert model.read_bytes()==(P/'python_causets/Modell.json').read_bytes()
    print('PASS | Integrität und Archiv aus #579',flush=True)
    if not opt.kurz:
        sp.run([sys.executable,'-IBS','verify.py'],cwd=old,check=True)
    else:
        print('AUSGELASSEN | Vorstudie #579 nicht neu gerechnet',flush=True)
    sys.path.insert(0,str(P))
    import bruecke,skalen
    from motiv2d import motiv
    out=bruecke.run(old)
    raw=motiv.run(model)
    assert json.loads(json.dumps(raw))==json.loads((P/'motiv2d/test.json').read_bytes())
    assert raw==motiv.run(P/'motiv2d/Daten.json')
    out['Treffer.json']=bruecke.asjson(skalen.run(raw['Diamant']))
    assert set(out)=={f.name for f in (P/'daten').iterdir() if not f.name.startswith('.')}
    for name,buf in out.items():
        assert buf==(P/'daten'/name).read_bytes(),name
    print('PASS |',len(out),'Ausgaben bytegleich, 976 Ideale, 31 Zentren, 2D bis 100000',flush=True)
    apidir=P/'python_causets'
    for matrix in ([False,True] if opt.extra else [False]):
        test=[sys.executable,'-IB' if matrix else '-IBS','ordnungstest.py',str(model)]
        if matrix:test.append('--matrix')
        got=sp.check_output(test,cwd=apidir)
        assert got==(apidir/('Matrizen.json' if matrix else 'Ereignisse.json')).read_bytes()
        for row in json.loads(got)['Ergebnisse']:
            n=str(row['N'])
            reference=json.loads(out['Befunde.json'])[n]
            assert row['Intervalle_N0_bis_N3']==reference['N0_bis_N3']
            assert row['D_X6']==reference['B'] and row['Relationen']==reference['R']
            assert reference['Ideale']==raw['Archiv'][n]['Ideale']==row['Ideale']
            for lst in raw['Archiv'][n]['weitere_Motive']:
                rel=json.loads(model.read_bytes())[0][n]['E']
                assert {17,20}<=set(lst)
                assert not any(i in (17,20) and j in lst for i,j in rel)
        print('PASS | Python-causets',json.loads(got)['Modus'],flush=True)
    if opt.extra:
        sp.run([sys.executable,'-IB',str(P/'rueckweg.py')],check=True)
        sp.run([sys.executable,'-IB','check_coefficients.py'],cwd=P/'formal',check=True)
        exe=temp/'typentest'
        sp.run(['g++','-std=c++17','-Wall','-Wextra',str(P/'typentest.cpp'),'-o',str(exe)],check=True)
        assert sp.check_output([str(exe)])==(P/'Typentest.txt').read_bytes()
        print('PASS | C++-Typen und symbolische Algebra')
    else:
        print('AUSGELASSEN | --extra für NumPy, SymPy und C++')
    print('LEAN UNGEPRÜFT | Julia und Cunningham nicht ausgeführt | P3 HOLD')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extra',action='store_true')
    parser.add_argument('--kurz',action='store_true',help='Überspringt den Rechenlauf der Vorstudie.')
    with TemporaryDirectory() as t:
        run(Path(t),parser.parse_args())

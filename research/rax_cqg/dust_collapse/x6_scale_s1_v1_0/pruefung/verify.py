# SPDX-License-Identifier: Apache-2.0
"""S1. Integrität und Reproduktion. Optional --mit-a7 für die A7-Originalprüfung."""
import sys,subprocess,hashlib,zipfile,json
from pathlib import Path
from tempfile import TemporaryDirectory
if not __debug__:raise RuntimeError('Bitte ohne -O starten.')
base=Path(__file__).resolve().parent
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def verify():
    fs={}
    for line in (base/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h,k=line.split('  ',1)
        assert Path(k).name==k and k not in fs and not (base/k).is_symlink()
        assert sha(base/k)==h,k
        fs[k]=h
    assert set(fs)=={f.name for f in base.iterdir()if f.is_file()and f.name!='SHA256SUMS'and not f.name.startswith('.')}
    print('PASS |',len(fs),'Dateien per SHA-256 geprüft.',flush=True)
    a7=base/'X6_Autonomie_7_Pruefpaket.zip'
    assert sha(a7)=='de367444dafedece54f220f36855201f91d3da81c71ed98c1097424971d13616'
    src=json.loads((base/'Quellen.json').read_bytes())
    assert src['commit']=='3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728' and next(f for f in src['files'] if f['id']=='Paket')['sha256']==sha(a7)
    with TemporaryDirectory() as tmp:
        p=Path(tmp)
        with zipfile.ZipFile(a7)as z:
            assert z.testzip()is None and len(z.namelist())==len(set(z.namelist()))==29
            assert all(k=='X6_Autonomie_7/'+Path(k).name for k in z.namelist())
            z.extractall(p)
        folder=p/'X6_Autonomie_7'
        with zipfile.ZipFile(folder/'X6_Anfangsreaktionen_Pruefpaket.zip')as z:
            (p/'Modell.json').write_bytes(z.read('X6_Anfangsreaktionen/Modell.json'))
        for f,arg in [('einheiten.py',p/'Modell.json'),('struktur.py',p/'Modell.json'),('vergleich.py',folder)]:
            subprocess.run([sys.executable,'-IBS',base/f,arg],check=True,cwd=p)
        if '--mit-a7' in sys.argv:subprocess.run([sys.executable,'-IBS',folder/'verify.py'],check=True,cwd=p)
    print('PASS | X6-SCALE S1. Stationäre Variante A. P3 bleibt HOLD.')
if __name__=='__main__': verify()

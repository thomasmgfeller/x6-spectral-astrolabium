# SPDX-License-Identifier: Apache-2.0
"""Reproduktion mit Python 3.12, offline. Start mit python3 -IBS verify.py"""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import sys, subprocess, json
root=Path(__file__).resolve().parent
original=root/'X6_Anfangsreaktionen_Pruefpaket.zip'
def checksums():
    seen=set()
    for line in (root/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        expected,name=line.split('  ',1)
        assert name==Path(name).name and name not in seen
        p=root/name
        assert not p.is_symlink() and sha256(p.read_bytes()).hexdigest()==expected,name
        seen.add(name)
    assert seen=={f.name for f in root.iterdir()if f.is_file() and f.name!='SHA256SUMS' and not f.name.startswith('.')}
    assert sha256(original.read_bytes()).hexdigest()=='299a6467a866db5e50ebf7407d716b514597c4d175e04512169a9e0728f13515'
    print('PASS | SHA-256 für',len(seen),'Dateien, einschliesslich Originalarchiv.',flush=True)

def run(name,*args):
    print('Prüfe',name,flush=True)
    subprocess.run([sys.executable,'-IBS',str(root/name),*map(str,args)],check=True)

def main():
    if not __debug__:raise RuntimeError('Ohne Optimierung starten.')
    checksums()
    with TemporaryDirectory() as tmp:
        src=Path(tmp)/'X6_Anfangsreaktionen'
        with ZipFile(original) as z:
            assert len(set(z.namelist()))==len(z.namelist())==20
            assert all(p=='X6_Anfangsreaktionen/'+Path(p).name for p in z.namelist())
            assert z.testzip() is None
            z.extractall(tmp)
        with ThreadPoolExecutor(max_workers=2) as pool:
            orig=pool.submit(run,src/'verify.py')
            ctrl=pool.submit(run,'kontrolle.py',original)
            ctrl.result()
            orig.result()
        run('zeiten_praefix.py')
        run('praefix.py',src)
        run('praefix_kontrolle.py',src/'Modell.json',root/'Praefix.json','--zeiten')
        run('leser.py',src)
        for f in ('dirichlet','gegenpaar','kruemmung','stabil'):run(f+'.py',src)
        # Negativkontrolle. Ersetze einen verbotenen Multiplikator für J0.
        broken=json.loads((root/'Praefix.json').read_bytes())
        broken[0]['y25'][0]=1
        bad=Path(tmp)/'ungueltig.json'
        bad.write_text(json.dumps(broken),encoding='utf-8')
        reject=subprocess.run([sys.executable,'-IBS',str(root/'praefix_kontrolle.py'),str(src/'Modell.json'),str(bad)],capture_output=True)
        assert reject.returncode!=0 and b'AssertionError' in reject.stderr and b'assert all(y[i]==0' in reject.stderr
        print('PASS | Verbotene Abhängigkeit von J0 wurde erkannt.')
    print('PASS | Autonomie 6. Bedingte Trennung, individuelle Gegenpaare und lokale Fortsetzung. P3 bleibt auf HOLD.')
if __name__=='__main__':main()

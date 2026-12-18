# SPDX-License-Identifier: Apache-2.0
"""Autonomie 7. Offline mit python3 -IBS verify.py starten."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from concurrent.futures import ThreadPoolExecutor
from subprocess import run
import sys,json,csv
here=Path(__file__).resolve().parent
orig=here/'X6_Anfangsreaktionen_Pruefpaket.zip'
def integrity():
    files=set()
    for line in (here/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest,name=line.split('  ',1)
        assert name==Path(name).name and name not in files
        file=here/name
        assert not file.is_symlink() and sha256(file.read_bytes()).hexdigest()==digest,name
        files.add(name)
    assert files=={f.name for f in here.iterdir() if f.is_file() and f.name!='SHA256SUMS' and not f.name.startswith('.')}
    assert sha256(orig.read_bytes()).hexdigest()=='299a6467a866db5e50ebf7407d716b514597c4d175e04512169a9e0728f13515'
    print('PASS |',len(files),'SHA-256-Prüfungen und Identität des Originals.',flush=True)
def execute(task):
    name,*params=task
    r=run([sys.executable,'-IBS',here/name,*params],check=True,capture_output=True)
    return name,r.stdout.decode('utf-8')
def check_rejection(src,tmp):
    # Jede Negativprobe verwendet eine Kopie, nie die Originaldatei.
    for name,file,field in [('streifen','Streifen','y'),('zeugen_kontrolle','Zeugen','center')]:
        data=json.loads((here/(file+'.json')).read_bytes())
        if name=='streifen':data[0][field][0]=1
        else:data[0][field][19]+=10**60
        copy=tmp/(file+'.json')
        copy.write_text(json.dumps(data))
        p=run([sys.executable,'-IBS',here/(name+'.py'),src,copy],capture_output=True)
        assert p.returncode!=0 and b'AssertionError' in p.stderr
    print('PASS | Verbotener J0-Multiplikator und verschobene Zeit bei 19 verworfen.')
def main():
    if not __debug__:raise RuntimeError('Ohne Optimierung starten.')
    integrity()
    with TemporaryDirectory()as tmp:
        p=Path(tmp)
        with ZipFile(orig)as f:
            assert f.testzip()is None and len(f.namelist())==len(set(f.namelist()))==20
            assert all(a=='X6_Anfangsreaktionen/'+Path(a).name for a in f.namelist())
            f.extractall(tmp)
        src=p/'X6_Anfangsreaktionen'
        work=[('zeugen.py',src),('zeugen_kontrolle.py',src,here/'Zeugen.json'),('vergleich.py',src),
              ('folgerung.py',src,here/'Streifen.json'),('kontrolle.py',src),('koordinaten.py',src),
              ('w_verlauf.py',src),('zusatzpaare.py',src)]
        with ThreadPoolExecutor(max_workers=2)as pool:
            for name,out in pool.map(execute,work):
                print(name,flush=True)
                print(out if '--details' in sys.argv else '\n'.join(line for line in out.splitlines() if line.startswith('PASS')),flush=True)
        check_rejection(src,p)
    print('PASS | Autonomie 7. 22 Lösungen. Kein gemeinsames lokales Gewichtspaar für zwei der elf Präparationen. P3 bleibt HOLD.')
if __name__=='__main__':main()

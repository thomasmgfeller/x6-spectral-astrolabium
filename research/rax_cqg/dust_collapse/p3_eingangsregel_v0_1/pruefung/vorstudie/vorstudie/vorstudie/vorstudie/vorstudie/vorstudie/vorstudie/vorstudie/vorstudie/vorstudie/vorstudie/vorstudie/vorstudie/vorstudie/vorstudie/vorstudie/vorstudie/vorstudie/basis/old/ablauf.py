# SPDX-License-Identifier: Apache-2.0
import hashlib,sys,shutil,subprocess,json
from pathlib import Path
from tempfile import TemporaryDirectory
from erzeugen import build,raw
ROOT=Path(__file__).resolve().parent
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def run(out,workers):
    out.mkdir(exist_ok=True)
    files=['modell.py','grenze.py','erzeugen.py','inverse.py','lesen.py','Plan.json','quellen/Zertifikat.lean']
    ids={name:sha(ROOT/name) for name in files}
    (out/'Plan_SHA256.json').write_text(raw(ids))
    build(out)
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        (tmp/'quellen').mkdir()
        for path in ['modell.py','inverse.py','lesen.py','quellen/Zertifikat.lean']:
            shutil.copyfile(ROOT/path,tmp/path)
        shutil.copyfile(out/'Messung.json',tmp/'Messung.json')
        assert all(sha(ROOT/f)==v for f,v in ids.items())
        subprocess.run([sys.executable,'-B','-S','lesen.py',str(workers)],cwd=tmp,check=True)
        shutil.copyfile(tmp/'Prognose.json',out/'Prognose.json')
    (out/'Versuch_SHA256.json').write_text(raw({f:sha(out/f) for f in ['Plan_SHA256.json','Messung.json','Prognose.json','Referenz.json']}))
if __name__=='__main__':run(ROOT/'daten',3)

"""Stationaritätszertifikate direkt aus den beiden unveränderten Quellarchiven prüfen."""
import hashlib
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

def zertifizieren(src, name):
    with TemporaryDirectory() as tmp, ZipFile(src/(name+'-Zertifikate.zip')) as z:
        assert z.testzip() is None
        root=Path(tmp)
        z.extractall(root)
        manifest,=root.rglob('SHA256SUMS')
        base=manifest.parent
        for line in manifest.read_text().splitlines():
            digest,p=line.split(None,1)
            assert hashlib.sha256((base/p.strip()).read_bytes()).hexdigest()==digest
        assert (base/'Ergebnisse.json').read_bytes()==(src/(name+'.json')).read_bytes()
        subprocess.run([sys.executable,'-B','pruefen.py'],cwd=base,check=True)
        print('PASS · Originalzertifikate '+name,flush=True)

if __name__=='__main__':
    src=Path(__file__).resolve().parent/'quellen'
    for name in sys.argv[1:] or ['N22','N23']:zertifizieren(src,name)

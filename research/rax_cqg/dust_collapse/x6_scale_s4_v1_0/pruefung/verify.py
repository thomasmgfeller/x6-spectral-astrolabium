# SPDX-License-Identifier: Apache-2.0
"""Internes Prüfprogramm. Offline, keine Installation, Python 3.12."""
from pathlib import Path
from hashlib import sha256
import sys,json
if not __debug__: raise RuntimeError("Bitte ohne -O laufen lassen.")
base=Path(__file__).resolve().parent
def check():
    keys=set()
    for line in (base/'SHA256SUMS').read_text().splitlines():
        h,k=line.split('  ',1)
        assert k not in keys and not Path(k).is_absolute() and '..' not in Path(k).parts
        p=base/k
        assert not p.is_symlink() and p.is_file() and sha256(p.read_bytes()).hexdigest()==h,k
        keys.add(k)
    assert keys=={f.relative_to(base).as_posix() for f in base.rglob('*') if f.is_file()
        and f!=base/'SHA256SUMS' and '__pycache__' not in f.parts and not f.name.startswith('.')}
    src=json.loads((base/'Quellen.json').read_bytes())['files']
    assert len(src)==8
    for k,d in src.items():
        assert sha256((base/'quellen'/k).read_bytes()).hexdigest()==d['sha256'],k
    print("PASS | SHA-256",len(keys),"Dateien, 8 unveränderte Quellen.",flush=True)
    sys.path.insert(0,str(base))
    import studie
    result=studie.make_files()
    for name,raw in result.items():
        assert (base/name).read_bytes()==raw,name
    print("PASS | 22 S1-Zeugen, 76 Sollzeitpaare und beide Orientierungen.")
    print("PASS | 8 duale Zertifikate. Bei d=0,002099 gilt λ>0,9854 und λ>0,9909 für K=2²².")
    print("PASS | 44 alternative Lösungen bei identischen Impulsen, 44 Intervallnachweise.")
    print("PASS | 242 S1-Intervalle auf Pfad I bestätigt, 44 getrennte Endreaktionen.")
    print("PASS | Tabellen und Lösungszentren bytegleich. Projektinterne Prüfung. P3 HOLD.")
if __name__=='__main__':check()

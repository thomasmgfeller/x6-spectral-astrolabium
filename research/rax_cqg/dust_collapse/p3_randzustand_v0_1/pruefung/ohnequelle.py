# SPDX-License-Identifier: Apache-2.0
"""Vergleich mit einer Kopie ohne historische Messwerte und ohne Endkraftdatei."""
from pathlib import Path
import sys,subprocess,tempfile,hashlib
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D/'vorstudie'))
import leerprobe as base
program="""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path.cwd()))
from fort import *
obj={}
for label,p in {**setup(True),**extra()}.items():
    for n,I0 in [(4,v.Inertia),(0,ZERO)]:
        obj[label+str(n)]=extend(p,(Band,)*4,n,I0)
assert len(obj)==26
sys.stdout.buffer.write(h.a.raw(enc(obj,72)))
"""
def compute(root):
    return subprocess.run([sys.executable,'-IBS','-c',program],cwd=root,stdout=subprocess.PIPE,check=True).stdout
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    with tempfile.TemporaryDirectory() as t:
        p=Path(t);base.prepare(p/'vorstudie')
        for name in 'Plan.json Vorgabe.sha256 Anschluss.json Anschluss.sha256 Fortsetzung.json Fortsetzung.sha256 abschluss.py gedachtnis.py fort.py vierter.py'.split():
            (p/name).write_bytes((D/name).read_bytes())
        assert not list(p.rglob('Stationaer.json'))
        a=compute(p)
    assert a and a==compute(D)
    print('PASS 26 Viererfolgen ohne frühere Messdateien, SHA-256',hashlib.sha256(a).hexdigest())

# SPDX-License-Identifier: Apache-2.0
"""Offline reproduction, N619–658."""
from pathlib import Path
import hashlib, json, re, subprocess, sys
if not __debug__:
    raise SystemExit('Remove -O and -OO')
base = Path(__file__).resolve().parent
checks = {}
for line in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest,name=line.split('  ',1)
    path=base/name
    assert path.parent==base and not path.is_symlink() and name not in checks
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,name
    checks[name]=digest
assert set(checks)=={p.name for p in base.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
assert checks['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
assert checks['gegenprobe.json']=='92aab8b54e54a0f0e592478338b89cbcbbcb3f4161380bbe457e978a82106747'
assert list(map(int,re.findall(r'^## N(\d+)\b',(base/'Herleitung.md').read_text('utf8'),re.M)))==list(range(619,659))
for name in ('info','ordnung','dynamik','spur'):
    out=subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=base)
    assert json.loads(out)==json.loads((base/(name+'.json')).read_bytes()),name
    print('PASS',name)
subprocess.run([sys.executable,'-IBS','kontrolle.py'],cwd=base,check=True,stdout=subprocess.DEVNULL)
data=json.loads((base/'spur.json').read_bytes())
assert len(data['census'])==117
assert len(data['examples'])==4
assert all(abs(float(x))<1e-8 for e in data['examples'][2:] for x in e['final'])
print('PASS N619–658 | 704 states | 81 layouts | 117 profiles | partial record | P3 HOLD')

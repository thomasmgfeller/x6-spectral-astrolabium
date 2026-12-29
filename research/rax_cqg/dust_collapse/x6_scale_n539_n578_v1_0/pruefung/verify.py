# SPDX-License-Identifier: Apache-2.0
"""Offline reproduction, N539–578."""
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
assert checks['bilanz.json']=='96d0f4619b15d5a63274d0bc8f47ec43ddfcb683e2222578492aec8bab69c39f'
assert checks['gegenprobe.json']=='92aab8b54e54a0f0e592478338b89cbcbbcb3f4161380bbe457e978a82106747'
assert list(map(int,re.findall(r'^## N(\d+)\b',(base/'Herleitung.md').read_text('utf8'),re.M)))==list(range(539,579))
for name in ('p','last','wahl','folge'):
    out=subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=base)
    assert json.loads(out)==json.loads((base/(name+'.json')).read_bytes()),name
    print('PASS',name)
print('PASS N539–578 | 11043 cases | 24 controls | 512 proposals | 42 / 78 supported pairs | P3 HOLD')

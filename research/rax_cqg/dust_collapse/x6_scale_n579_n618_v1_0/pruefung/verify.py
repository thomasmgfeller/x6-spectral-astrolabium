# SPDX-License-Identifier: Apache-2.0
"""Offline reproduction, N579–618."""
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
assert list(map(int,re.findall(r'^## N(\d+)\b',(base/'Herleitung.md').read_text('utf8'),re.M)))==list(range(579,619))
for name in ('paar','uhren','traeger','auswahl'):
    out=subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=base)
    assert json.loads(out)==json.loads((base/(name+'.json')).read_bytes()),name
    print('PASS',name)
def ideals(j):
    return 5*3**(4-j)*sum((3-x)**2*(3-y)**j for x in range(3) for y in range(x+1))
pair = json.loads((base/'paar.json').read_bytes())
assert pair['census']['total']==36*ideals(3)+9*ideals(4)==280935
assert len(pair['witness']['changed'])==36
assert json.loads((base/'auswahl.json').read_bytes())['capacity']['total']==111
print('PASS N579–618 | 280935 layouts | 36 changed loads | 111 supported X | P3 HOLD')

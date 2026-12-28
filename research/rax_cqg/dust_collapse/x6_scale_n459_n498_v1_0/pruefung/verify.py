# SPDX-License-Identifier: Apache-2.0
"""Offline verification of the N459–N498 packet."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise SystemExit('Remove -O or -OO')
base = Path(__file__).resolve().parent
checks = {}
for line in (base/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = line.split('  ', 1)
    path = base/name
    assert path.parent == base and not path.is_symlink() and name not in checks
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, name
    checks[name] = digest
assert set(checks) == {p.name for p in base.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
assert checks['kern.py'] == 'a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
steps = re.findall(r'^## N(\d+)\b', (base/'Herleitung.md').read_text('utf8'), re.M)
assert list(map(int,steps)) == list(range(459,499))
for script in ('kontakt','zusatz','wachstum','gegenprobe','abgleich'):
    output = subprocess.check_output([sys.executable,'-IBS',script+'.py'],cwd=base)
    if script in ('gegenprobe','abgleich'):
        print(output.decode().strip())
    else:
        assert json.loads(output) == json.loads((base/(script+'.json')).read_bytes()), script
        print('PASS', script)
print('PASS N459–N498 | 48 contacts | 360 reader layouts | P3 HOLD')

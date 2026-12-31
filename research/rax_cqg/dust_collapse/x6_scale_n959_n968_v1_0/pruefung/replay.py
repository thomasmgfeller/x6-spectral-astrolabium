# SPDX-License-Identifier: Apache-2.0
"""N949–N952. Replay fixed upstream evidence in an isolated directory."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
OLD = '1addee85073c866c9d2004b0e1361c3b990cdcf49a6ec4fa90d16b4826bc8ff3'


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def upstream(short):
    pins = HERE / 'N948.sha256'
    assert digest(pins) == OLD
    with tempfile.TemporaryDirectory() as tmp:
        for line in pins.read_text('utf8').splitlines():
            sha, f = line.split('  ')
            if f in ('verify.py', 'lauf.json'):
                continue
            if f.endswith(('.py', '.json')) or f in ('Pruefplan.md', 'LICENSE', 'NOTICE', 'N938.sha256'):
                src = HERE / ('Altplan.md' if f == 'Pruefplan.md' else f)
                assert digest(src) == sha, f
                shutil.copyfile(src, Path(tmp) / f)
        subprocess.run([sys.executable, '-IBS', 'nachweis.py'] + (['--kurz'] if short else []),
                       cwd=tmp, check=True)


def replay(short=False):
    if not __debug__:
        raise SystemExit('Run without -O')
    upstream(short)
    for name in ('modell', 'probe949', 'haushalt', 'grenztest', 'anzeige'):
        raw = subprocess.check_output([sys.executable, '-IBS', name+'.py'], cwd=HERE)
        assert json.loads(raw) == json.loads((HERE/(name+'.json')).read_bytes()), name
        print(name, 'OK', flush=True)


if __name__ == '__main__':
    replay('--kurz' in sys.argv)

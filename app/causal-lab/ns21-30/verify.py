#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Offline verification of the fixed protocol, reported scores and local application."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
EXPECTED = set("""
ADAPTIVE.md BLIND.md CHANNELS.md PROTOCOL.md README.md adaptive.js applicability.json
applicability.py blind.js blind.json channels.js freeze.json index.html interventions.js
interventions.json report.js studio.css studio.js test_adaptive.js test_browser.py
test_channels.js test_report.js verify.py
""".split())


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


def digest(path):
    require(not path.is_symlink(), "Unexpected symlink")
    return sha256(path.read_bytes()).hexdigest()


def read(name):
    return json.loads((HERE/name).read_bytes())


def verify():
    found = set()
    for line in (HERE/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ',1)
        require(name in EXPECTED and name not in found, 'Unexpected manifest entry')
        require(digest(HERE/name)==expected, 'Checksum mismatch '+name)
        found.add(name)
    require(found==EXPECTED, 'Incomplete publication')
    fixed = read('freeze.json')
    require(fixed['schema']=='x6.ns30.freeze/1' and fixed['base']=='4470fe81afbbd403a60e4a7e32f6e7df0656bf75',
            'Wrong protocol')
    require(set(fixed['files'])==set('''adaptive.js channels.js interventions.js applicability.py
        PROTOCOL.md blind.js BLIND.md ../ns11-20/ar.js ../ns11-20/planner.js ../ns11-20/archive.py
        ../ns11-20/archive.json'''.split()), 'Frozen files missing')
    for name, expected in fixed['files'].items():
        require(digest(HERE/name)==expected, 'Frozen file mismatch '+name)
    for path in [HERE.parent/'io.js', HERE.parent/'lab.css', HERE.parent/'ns11-20/demo.js']:
        require(digest(path)+'  '+path.name in (path.parent/'SHA256SUMS').read_text().splitlines(),
                'Shared asset mismatch '+path.name)
    challenge = read('blind.json')
    require(challenge['commitment']==fixed['commitment'] and challenge['lock']==fixed['lock'] and
            challenge['sha256']['adaptive']==fixed['files']['adaptive.js'], 'Blind protocol mismatch')
    require(sha256(bytes.fromhex(challenge['seed'])).hexdigest()==fixed['commitment']['seed'],
            'Hidden seed mismatch')
    print('NS30 SHA-256 and prior commitments OK', len(found), 'files', flush=True)
    for test in ['test_adaptive.js','test_channels.js','test_report.js','blind.js','interventions.js']:
        subprocess.run(['node',test],cwd=HERE,check=True)
    subprocess.run([sys.executable,'-IBS','applicability.py'],cwd=HERE,check=True)
    print('PASS NS21–NS30 reproduction. This includes the negative scientific decision.')


if __name__=='__main__':
    verify()

#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Offline X6 verification. Standard library only unless a flag requests a compiler."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / 'SHA256SUMS'


def integrity():
    seen = set()
    for line in MANIFEST.read_text(encoding='ascii').splitlines():
        digest, name = line.split('  ', 1)
        path = ROOT / name
        if (name in seen or path.is_symlink() or ROOT not in path.resolve().parents
                or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest):
            raise SystemExit(f'FAIL integrity {name}')
        seen.add(name)
    essential = {'audit.py', 'verify.py', 'reference.json', 'inputs/N25.json', 'inputs/N26.json',
                 'compare.py', 'cpp/check_action.py', 'formal/NoGo.lean', 'formal/check_nogo.py',
                 'p3/Modell.json', 'p3/Anker.json', 'stability.py'}
    essential.update(f'x6/N{n}_{m}.csv' for n in (25, 26) for m in ('C', 'Index', 'L'))
    if not essential <= seen:
        raise SystemExit(f'FAIL missing entries {essential-seen}')
    print('PASS SHA-256', len(seen), 'listed files', flush=True)


def run(file, *args):
    subprocess.run([sys.executable, '-IBS', str(ROOT / file), *args], check=True)


def main():
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit('Use Python 3.10+ with assertions on.')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--binary64', action='store_true', help='run optional cancellation diagnostic')
    cli.add_argument('--cpp', action='store_true', help='compile standalone C++17 controls')
    cli.add_argument('--header', type=Path, help='also compile both versions of pinned calcAction')
    cli.add_argument('--lean', action='store_true', help='also run Lean 4.24.0 on PATH')
    args = cli.parse_args()
    integrity()
    sys.path.insert(0, str(ROOT))
    import audit
    output = json.dumps(audit.audit(), indent=2) + '\n'
    if output.encode('ascii') != (ROOT / 'reference.json').read_bytes():
        raise SystemExit('FAIL recomputed reference differs')
    print('PASS reference.json byte for byte', flush=True)
    run('compare.py', '--self-test')
    run('formal/check_nogo.py', *(['--lean'] if args.lean else []))
    if args.binary64:
        run('stability.py')
    if args.cpp or args.header:
        extra = ['--header', str(args.header.resolve())] if args.header else []
        run('cpp/check_action.py', '--matrices', str(ROOT/'x6'), *extra)
    else:
        print('Optional C++ test NOT_RUN.')
    print('PASS both X6 local certificates and requested controls.')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reproduce the local, deterministic checks. No network or file writes."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit("Assertions required")
root = Path(__file__).resolve().parent
entries = {}
for line in (root / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
    digest, name = line.split('  ', 1)
    if name in entries or name in ('', '.', '..') or Path(name).name != name:
        raise SystemExit('Invalid manifest entry')
    entries[name] = digest
    path = root / name
    if path.is_symlink() or sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit('Digest mismatch ' + name)
tests = ['test_model.js', 'test_language.js', 'test_io.js', 'test_signal.js',
         'test_guard.js', 'test_replay.js', 'benchmark.js', 'verify_model.py', 'compare.py']
if not set(tests + ['lab.js', 'signal.js', 'index.html', 'comparison.json',
                    'results.json', 'model.js', 'replay.js', 'guard.js', 'io.js',
                    'language.js', 'language_cases.json', 'llm_predictions.txt',
                    'test_browser.py', 'lab.css', 'verify.py']) <= entries.keys():
    raise SystemExit('Incomplete manifest')
print('SHA-256 OK', len(entries), flush=True)
for name in tests:
    cmd = ['node', name] if name.endswith('.js') else [sys.executable, '-IBS', name]
    subprocess.run(cmd, cwd=root, check=True)
print('PASS NS1–NS10 deterministic checks. Run test_browser.py separately.')

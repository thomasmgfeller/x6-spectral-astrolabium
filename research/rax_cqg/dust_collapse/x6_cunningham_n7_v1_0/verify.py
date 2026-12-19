#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify the unaltered N7 release and the sign table on the companion page.
Run python3 -IBS verify.py inside the repository study directory using Python 3.10+.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import runpy
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ZIP_SHA = 'e5adebd98a0fdeeb63ec6e5c1e1a87cf0ba1689a2f244eac58d56775f8e6a4a9'


def require(value, message):
    if not value:
        raise SystemExit(message)


def main():
    package = ROOT / 'X6_Cunningham_N7_Pruefpaket.zip'
    require(sha256(package.read_bytes()).hexdigest() == ZIP_SHA, 'Changed ZIP')
    with ZipFile(package) as z:
        prefix = 'X6_Cunningham_N7/'
        manifest = z.read(prefix + 'SHA256SUMS')
        require(manifest == (ROOT / 'SHA256SUMS').read_bytes(), 'Manifest mismatch')
        names = {prefix + 'SHA256SUMS'}
        for line in manifest.decode('ascii').splitlines():
            digest, filename = line.split('  ', 1)
            data = z.read(prefix + filename)
            require(data == (ROOT / filename).read_bytes() and sha256(data).hexdigest() == digest,
                    'Mismatch in ' + filename)
            names.add(prefix + filename)
        require(len(names) == len(z.namelist()) == 9 and names == set(z.namelist()), 'ZIP members')
    print('PASS archive, report and all nine member comparisons', flush=True)
    output = subprocess.check_output([sys.executable, '-IBS', str(ROOT / 'count7.py')])
    require(output == (ROOT / 'count7.log').read_bytes(), 'Enumeration differs from count7.log')
    print(output.decode('ascii'), end='')

    # The normalizing factors are positive. Integer brackets suffice for the signs.
    counts = {3: Counter(), 4: Counter()}
    extend = runpy.run_path(str(ROOT / 'check_issue.py'))['extend']
    for n, links, *rest in extend():
        if n != 7 or links <= n:
            continue
        one, two, three = rest[:3]
        for d, value in [(3, 8*(n-links) + 27*one - 18*two),
                         (4, n-links + 9*one - 16*two + 8*three)]:
            counts[d][(value > 0) - (value < 0)] += 1
    page = (ROOT / 'index.html').read_text(encoding='utf-8')
    require(ZIP_SHA in page, 'Missing public ZIP digest')
    for d, counter in counts.items():
        row = [counter[s] for s in (-1, 0, 1)]
        require(sum(row) == 21805, 'Unexpected exposure count')
        cells = ''.join(f'<td>{v:,}</td>' for v in row).replace(',', '’')
        require(f'<th scope="row">{d}D</th>{cells}' in page, 'Incorrect sign table')
        print(f'PASS {d}D, negative / zero / positive', *row)


if __name__ == '__main__':
    main()

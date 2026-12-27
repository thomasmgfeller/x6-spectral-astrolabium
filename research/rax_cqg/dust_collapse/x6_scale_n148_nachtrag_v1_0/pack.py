# SPDX-License-Identifier: Apache-2.0
"""Reproduzierbare Verpackung. Ausgabe im aktuellen Arbeitsverzeichnis."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo

root = Path(__file__).resolve().parent
files = ['.gitattributes', 'LICENSE', 'NOTICE', 'README.md', 'Lauf.txt', 'index.html',
         'marken.py', 'polynom.py', 'kontrolle.py', 'verify.py', 'pack.py']
data = {name: (root/name).read_bytes() for name in files}
data['SHA256SUMS'] = ''.join(f'{sha256(data[n]).hexdigest()}  {n}\n'
                             for n in sorted(data)).encode()
with ZipFile('X6_N148_Nachtrag.zip', 'w') as out:
    for n in sorted(data):
        entry = ZipInfo('X6_N148_Nachtrag/' + n, (2026, 12, 27, 12, 0, 0))
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        out.writestr(entry, data[n])

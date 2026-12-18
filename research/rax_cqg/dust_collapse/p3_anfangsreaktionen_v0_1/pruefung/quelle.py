# SPDX-License-Identifier: Apache-2.0
"""Optionaler Vergleich mit dem unveränderten Originalarchiv. Kein Code aus dem Archiv wird ausgeführt."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from io import BytesIO
import sys
if not __debug__:raise SystemExit('Bitte ohne Optimierung starten')
base=Path(__file__).resolve().parent
archive=Path(sys.argv[1]).read_bytes()
assert sha256(archive).hexdigest()=='57f1d9012a455ae76d4f388b545ddce9df6380bbebcfa3face5ef60589c87ae0'
for i in [5,4,3]:
    with ZipFile(BytesIO(archive))as z:
        pre='X6_Autonomie_Schritt_'+str(i)+'/'
        for s in z.read(pre+'SHA256SUMS').decode().splitlines():
            h,name=s.split('  ',1)
            assert sha256(z.read(pre+name)).hexdigest()==h
        if i==5:
            assert z.read(pre+'Zeugen.json')==(base/'Anker.json').read_bytes()
        if i==3:
            assert z.read(pre+'Vorstudie/Eingaben/Modell.json')==(base/'Modell.json').read_bytes()
            assert z.read(pre+'intervalle.py')==(base/'intervalle.py').read_bytes()
        else:archive=z.read(pre+'X6_Autonomie_Schritt_'+str(i-1)+'_Pruefpaket.zip')
print('PASS | Herkunft aus Autonomie 5, 4 und 3. Modell, Intervallarithmetik und Anker unverändert.')

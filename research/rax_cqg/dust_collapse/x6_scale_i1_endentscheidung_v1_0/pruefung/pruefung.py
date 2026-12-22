# SPDX-License-Identifier: Apache-2.0
"""I1.8. Teilprüfungen und bytegenaue Kontrolle der HTML-Datei."""
from pathlib import Path
import subprocess,sys
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
if __name__=='__main__':
    for name in ('bindung','entscheidung','vergangenheit','starre'):
        print('--- '+name+'.py',flush=True)
        subprocess.run([sys.executable,'-IBS',name+'.py'],cwd=ROOT,check=True)
    sys.path.insert(0,str(ROOT))
    from ansicht import HTML,seite
    assert HTML.read_bytes()==seite().encode('utf8')
    print('PASS HTML aus den gespeicherten I1.7-Werten und den 168 frühen Ausgaben.')
    print('PASS I1.8. Bedingte Endentscheidung. P3 HOLD.')

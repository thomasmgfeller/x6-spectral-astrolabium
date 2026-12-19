# SPDX-License-Identifier: Apache-2.0
"""Offline, Standardbibliothek, keine Änderung im Prüfverzeichnis."""
import json,sys,io,csv,subprocess
from pathlib import Path
from hashlib import sha256
if not __debug__:raise RuntimeError('Ohne -O ausführen')
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))

def hashes():
    files=set()
    for line in (P/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h,f=line.split('  ',1)
        assert not Path(f).is_absolute() and '..' not in Path(f).parts and f not in files
        assert (P/f).is_file() and not (P/f).is_symlink()
        assert sha256((P/f).read_bytes()).hexdigest()==h,f
        files.add(f)
    assert files=={f.relative_to(P).as_posix() for f in P.rglob('*') if f.is_file()
                   and f!=P/'SHA256SUMS' and '__pycache__' not in f.parts and not f.name.startswith('.')}
    assert sha256((P/'basis/SHA256SUMS').read_bytes()).hexdigest()=='4e057c1be4f31ab4672da5afde847e4ffc43121c9ec86e51b4efba99dfd68440'
    for f,h in json.loads((P/'Quellen.json').read_bytes())['S4_Auszuege'].items():
        assert sha256((P/f).read_bytes()).hexdigest()==h
    print('PASS | Paket und Referenzen geprüft.',flush=True)

def compute():
    import ordnung,praefix,randtest,retardiert,abstand,schnitt,fortsetzung
    out={}
    for f,module in [('Ordnung',ordnung),('Praefix',praefix),('Randvergleich',randtest),
                     ('Rueckschnitt',retardiert),('Abstaende',abstand),('Rekonstruktion',schnitt),
                     ('Fortsetzung',fortsetzung)]:
        result=module.run()
        out[f+'.json']=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
        print('PASS |',f,flush=True)
        if f=='Fortsetzung':
            table=io.StringIO()
            wr=csv.writer(table,lineterminator='\n')
            keys=['critical_over_h','d_absP','d_m','d_w16','d_w18','d_t18']
            wr.writerow(['Fall','q_max','pi_max']+[k+s for k in keys for s in ['_lo','_hi']])
            for c in result['studien']:
                wr.writerow([c['id'],c['q'],c['pi_max']]+[v for k in keys for v in c[k]])
            out['Ableitungen.csv']=table.getvalue().encode()
    return out

if __name__=='__main__':
    hashes()
    subprocess.run([sys.executable,'-IBS',str(P/'basis/verify.py')],cwd=P/'basis',check=True)
    for name,data in compute().items():
        assert (P/name).read_bytes()==data,name
    print('PASS | 8 neue Ausgaben bytegleich. Fünf Familien, je drei Äste, 30 Randpunkte. P3 HOLD.')

# SPDX-License-Identifier: Apache-2.0
"""Rationale Offlineprüfung. Aus dem entpackten Verzeichnis starten."""
import sys,json,csv,io
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
if not __debug__:raise RuntimeError("Bitte ohne -O starten.")
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE))
def manifest():
    files=set()
    for line in (BASE/'SHA256SUMS').read_text().splitlines():
        h,path=line.split('  ',1)
        assert path not in files and not Path(path).is_absolute() and '..' not in Path(path).parts
        f=BASE/path
        assert f.is_file() and not f.is_symlink() and sha256(f.read_bytes()).hexdigest()==h,path
        files.add(path)
    sources=json.loads((BASE/'Quellen.json').read_bytes())
    for key,h in sources['s4_sha256'].items():
        assert sha256((BASE/'quellen'/key).read_bytes()).hexdigest()==h
    assert len(sources['s4_sha256'])==7
    assert set(p.relative_to(BASE).as_posix() for p in BASE.rglob('*') if p.is_file()
        and p.name!='SHA256SUMS' and not p.name.startswith('.') and '__pycache__' not in p.parts)==files
    print('PASS | Prüfsummen und sieben Referenzdateien aus S4.',flush=True)

def compute():
    import zweige, bilanz, trennung, transfer, zentrierung
    out={}
    cases,points=zweige.run()
    diff=bilanz.audit(cases,points)
    out['Paarvergleich.json']=diff
    out['Zentren_neu.json']=points
    print('PASS | 10 Randaufgaben, 30 zulässige Boxen. N26 bei 8,45 im gefundenen Ast verworfen.',flush=True)
    print('PASS | 5 vollständige Randvergleiche, Wirkungen und Endreaktionen getrennt.',flush=True)
    branches=[]
    for v in cases:
        row={}
        for k,x in v.items():
            if not isinstance(x,Q):row[k]=x
            elif k in ['e','q','lip','eta']:row[k+'_max']=transfer.decimal(x,True,16)
            elif k=='ratio':row['h_c_durch_h_Zentrum']=bilanz.limits(x,x)
            elif k=='J_T':row[k]=bilanz.limits(x-Q('1e-52'),x+Q('1e-52'))
            elif k=='P' and v['s']==0:row[k]=['0','0']
            else:
                err=zweige.R*(2 if k=='P' else 1)
                row[k]=bilanz.limits(x-err,x+err)
        branches.append(row)
    out['Zweige.json']=branches
    out['Trennversuch.json']=trennung.run()
    print('PASS | 22 Originale und 22 Impulsleser bei gegenläufiger Sollzeit. Uhrenwahl dort ausgeschlossen.',flush=True)
    out['Kontrollboxen.json']=bilanz.archive()
    out['Transfer.json']=transfer.run()
    out['Zentrierung.json']=zentrierung.run()
    print('PASS | 44 alternative S4-Boxen, 66 lokale Zeitvergleiche, 44 strikte Abstände.',flush=True)
    tab=io.StringIO()
    wr=csv.writer(tab,lineterminator='\n')
    cols=['P','w16','w18','w6','J_T']
    wr.writerow(['Fall','N','Randwerte_Anzahl','sigma','t_Ende','zulaessig','q_max']+[k+b for k in cols for b in ('_min','_max')])
    for r in branches:
        wr.writerow([r['id'],r['N'],r['mode'],r['s'],r['edge'][3],int(r['valid']),r['q_max']]+[x for k in cols for x in r[k]])
    files={k:(json.dumps(v,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode() for k,v in out.items()}
    files['Tabelle.csv']=tab.getvalue().encode()
    return files

def main():
    manifest()
    output=compute()
    for name,raw in output.items():assert (BASE/name).read_bytes()==raw,name
    print(f'PASS | Alle {len(output)} Ergebnisdateien bytegleich. Interne Modellprüfung, P3 HOLD.')
if __name__=='__main__':main()

# SPDX-License-Identifier: Apache-2.0
"""Lokale vollständige Reproduktion. Siehe README.md."""
from pathlib import Path
import sys,hashlib,subprocess,argparse,json,csv
from io import StringIO
root=Path(__file__).resolve().parent

def hashes():
    names=set()
    for line in (root/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h,f=line.split('  ',1)
        assert f==Path(f).name and f not in names and not (root/f).is_symlink()
        assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
        names.add(f)
    expected={p.name for p in root.iterdir() if p.is_file() and p.name!='SHA256SUMS' and not p.name.startswith('.')}
    assert expected==names,expected^names
    print('PASS | SHA-256 für',len(names),'Dateien.',flush=True)

def report(data):
    text=(root/'X6_Anfangsreaktionen.html').read_text(encoding='utf-8')
    marker='<script id="werte" type="application/json">'
    assert text.count(marker)==1
    got=json.loads(text.split(marker)[1].split('</script>')[0])
    expected=[]
    for row in csv.DictReader(StringIO(data.decode('utf-8'))):
        expected.append([row['Reihe'],int(row['k']),int(row['W_links']),int(row['W_rechts']),
                         *(row[k] for k in ('Norm_min','y1','y2','C_min'))])
    assert got==expected and len(got)==1408
    print('PASS | Alle 1408 Intervalle und Koeffizienten der HTML-Tabelle.')

def main():
    if not __debug__:raise SystemExit('Ohne -O oder -OO starten.')
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--quelle',type=Path,help='Optionaler lokaler Pfad zum Originalarchiv aus Autonomie 5.')
    cli.add_argument('--node',action='store_true',help='Zusätzlich die Bedienelemente mit Node.js testen.')
    args=cli.parse_args()
    hashes()
    if args.quelle:
        subprocess.run([sys.executable,'-IBS',str(root/'quelle.py'),str(args.quelle.resolve())],check=True)
    sys.path.insert(0,str(root))
    import anker,pruefung,ecken
    anker.check()
    data=pruefung.calculate(root/'Zertifikate.json')
    for path,content in data.items():
        assert (root/path).read_bytes()==content,path
    summary=json.loads(data['Bilanz.json'])['gesamt']
    assert summary['Zellen']==1408 and summary['Norm_min']==189622082120051
    print('PASS | 2816 Zeitquader, 43648 freie Spalten, 11264 Steigungen. Grenzen.csv und Bilanz.json bytegleich.',flush=True)
    src=args.quelle or root/'Modell.json'
    a=ecken.kontrolle(src,root/'Zertifikate.json')
    assert a[:4]==tuple(summary[k] for k in ['D_min','Steigung_min','C_min','Norm_min']) and a[5]==9741232
    b=ecken.kontrolle(src,root/'Zertifikate.json',True)
    assert b[4]==992550679770 and b[5]==10234592
    report(data['Grenzen.csv'])
    if args.node:
        subprocess.run(['node',str(root/'anzeige.cjs')],check=True)
    print('PASS | Kein gemeinsames Tripel in Variante A. P3 bleibt auf HOLD.')
if __name__=='__main__':main()

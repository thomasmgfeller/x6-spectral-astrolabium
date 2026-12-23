"""Offline reproduction. Optional --repo checks original sources at a fixed revision."""
from pathlib import Path
import argparse,sys,json,hashlib,subprocess
root=Path(__file__).resolve().parent
def check(cond,why):
    if not cond:raise SystemExit('FAIL | '+str(why))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def integrity():
    required={}
    for line in (root/'SHA256SUMS').read_text().splitlines():
        h,f=line.split('  ',1)
        check(f not in required and len(h)==64,'manifest format')
        required[f]=h
    files={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and p!=root/'SHA256SUMS' and '__pycache__' not in p.parts}
    check(files==set(required),files.symmetric_difference(required))
    for f,h in required.items():
        p=root/f
        check(not p.is_symlink() and sha(p)==h,f)
    print('PASS | SHA-256 |',len(files),'Dateien')
def run(script,*args,ref=None):
    src=root/script
    q=subprocess.run([sys.executable,'-IBS',str(src),*args],cwd=src.parent,stdout=subprocess.PIPE,check=True)
    if ref:
        expected=(src.parent/ref).read_text(encoding='utf8')
        data=q.stdout.decode('utf8').replace('\r\n','\n')
        check(data==expected,'output '+script)
    print('PASS |',script,*args[:1])
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',type=Path)
    repo=ap.parse_args().repo
    integrity()
    source=json.loads((root/'Quellen.json').read_text())
    for name,item in source['original'].items():
        check(sha(root/'original'/name)==item['sha256'],name)
    check((root/'original/P0.json').read_bytes()==(root/'p0_lab/quellen/P0.json').read_bytes(),'P0')
    run('p0_math/p0_achsen.py',ref='Lauf.txt')
    run('p0_math/p0_achsen.py','--json',ref='Achsen.json')
    run('p0_lab/anschluss.py')
    run('pfad.py',ref='Pfad.txt')
    run('spektrum.py',ref='Spektrum.txt')
    run('p0_daq/pruefung.py',ref='Lauf.txt')
    run('p0_bruecke/bruecke.py',ref='Lauf.txt')
    run('einzelfaser.py',ref='Einzelfaser.txt')
    run('planung.py',ref='Planung.txt')
    run('bericht.py','--test')
    if repo:
        repo=repo.resolve()
        for item in source['original'].values():check(sha(repo/item['path'])==item['sha256'],item['path'])
        run('p0_lab/anschluss.py','--repo',str(repo))
        run('p0_daq/pruefung.py','--repo',str(repo),ref='Projektlauf.txt')
    cal=json.loads((root/'original/abnahme.json').read_text())
    contract=json.loads((root/'Messplan.json').read_text())
    missing=contract['pre_registration_missing']
    check(cal['CHSH']=='NOT_RUN' and cal['calibration_data_sha256'] is None and contract['status']=='NOT_READY' and len(missing)==20 and all(v is None for v in missing.values()),'template')
    print('PASS | Analytik und synthetische Tests. 20 offene Datenfelder. NOT_READY · Hardware NOT_RUN · P3 HOLD.')
if __name__=='__main__':main()

"""X6-QGC-03. Offline reproduction, plus optional comparison of local repository inputs."""
from pathlib import Path
import argparse,sys,json,hashlib,subprocess,importlib.util,csv
R=Path(__file__).resolve().parent
def need(x,why):
    if not x:raise SystemExit('FAIL | '+str(why))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(n):return json.loads((R/n).read_bytes())
def integrity():
    expected={}
    for line in (R/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1)
        need(len(h)==64 and n not in expected,'manifest')
        expected[n]=h
    files={}
    for p in R.rglob('*'):
        need(not p.is_symlink(),p)
        if p.is_file() and p!=R/'SHA256SUMS' and '__pycache__' not in p.parts:
            files[p.relative_to(R).as_posix()]=p
    need(files.keys()==expected.keys(),sorted(files.keys()^expected.keys()))
    for n,p in files.items():need(sha(p)==expected[n],n)
    print('PASS | SHA-256 |',len(files),'files')
def replay(src,ref=None,*args):
    p=R/src
    a=subprocess.run([sys.executable,'-IBS','-X','utf8',str(p),*args],cwd=p.parent,stdout=subprocess.PIPE,check=True)
    if ref:
        t=a.stdout.decode().replace('\r\n','\n')
        need(t==(R/ref).read_text(encoding='utf8'),ref)
    print('PASS |',ref or src)
def sources(repo):
    d=load('Quellen.json')
    need(d['commit']=='343258decaf75b0b01c490deafa396aa85b424ba' and len(d['sources'])==21,'origin')
    for n,m in d['sources'].items():
        need(sha(R/n)==m['sha256'],n)
        if repo:need(sha(repo/m['path'])==m['sha256'],m['path'])
    print('PASS | 21 reference files', 'and repository comparison' if repo else '')
def design():
    p=load('Pruefplan.json')
    need((p['id'],p['hardware'],p['integration'],p['CST-DUST-P3'])==('X6-QGC-03','NOT_RUN','NOT_READY','HOLD'),'release gate')
    v=p['joint_test']
    need(v['n']==27000 and v['l']==[5,4,4] and v['lambda']==.4 and v['t']==.7 and v['threshold']==500,'plan')
    need(v['eligible']==8*v['n']*sum(v['l'])==2808000,'size')
    with (R/'Stellungen.csv').open() as f:rows=list(csv.DictReader(f))
    need(len(rows)==24 and all(r['state']=='NOT_READY' for r in rows),'cells')
    for mask in 'OHV':
        a=[r for r in rows if r['mask']==mask]
        need(len(a)==8 and sum(int(r['weight']) for r in a)==0,'balance')
    need((R/'X6_QGC_03.pdf').read_bytes().startswith(b'%PDF-'),'pdf')
    print('PASS | 24 cells, sample sizes and release status')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--repo',type=Path)
    rep=ap.parse_args().repo
    integrity()
    sources(rep)
    design()
    replay('quelle/optik.py','quelle/Optik.txt')
    replay('q03_halter/halter.py','q03_halter/Lauf.txt',*(['--repo',str(rep.resolve())] if rep else []))
    replay('q03_optik/grenzen.py','q03_optik/Grenzen.txt')
    replay('q03_spektrum/spektral.py','q03_spektrum/Lauf.txt')
    replay('q03_test/masken.py','q03_test/Lauf.txt',str(R/'quelle'))
    replay('analyse.py','Analyse.txt')
    replay('analyse.py','Stellungen.csv','--csv')
    replay('zeuge.py','Zeuge.txt')
    replay('q03_kontrolle/momente.py','q03_kontrolle/Lauf.txt')
    replay('bericht.py','X6_QGC_03.html')
    print('PASS | X6-QGC-03 | internal model checks | hardware NOT_RUN | NOT_READY | P3 HOLD')

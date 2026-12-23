"""X6-QGC-02. Offline reproduction, plus optional comparison of local repository inputs."""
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
    d=load('Quellen.json');v=load('q02_lab/Vorgaben.json')
    need(d['commit']==v['commit']=='b30d5e5109c87fe5e23d2bcc7ca832f6fcc5546f','revision')
    need(len(d['sources'])==17,'sources')
    for n,m in d['sources'].items():
        need(sha(R/n)==m['sha256'],n)
        if repo:need(sha(repo/m['path'])==m['sha256'],m['path'])
    print('PASS | 17 bundled reference files', 'and repository comparison' if repo else '')
    if repo:replay('q02_lab/bauraum.py',None,'--repo',str(repo.resolve()))
def contract():
    d=load('Pruefplan.json');m=load('original/Messplan.json')
    need(d['hardware']=='NOT_RUN' and d['fabrication']=='HOLD' and d['integration']==m['status']=='NOT_READY','status')
    need(d['CST-DUST-P3']=='HOLD' and not d['contains_device_commands'],'scope')
    need(d['primary_outcomes']==m['categories'] and d['denominator']==m['primary_denominator'],'outcomes')
    need(all(v is None for v in [*d['preconditions_missing'].values(),*m['pre_registration_missing'].values()]),'preconditions')
    s=importlib.util.spec_from_file_location('optik',R/'optik.py')
    op=importlib.util.module_from_spec(s);s.loader.exec_module(op)
    for key,mask in [('both',(1,1)),('H_only',(0,1)),('V_only',(1,0)),('closed',(0,0))]:
        for label,expected in zip(d['mask_test']['observables'],d['mask_test'][key],strict=True):
            result=op.through(int(label[1:]),label[0],mask=mask)
            for a,b in zip(expected,result[:2],strict=True):op.close(a,b)
    rows=list(csv.DictReader((R/d['settings']).read_text().splitlines()))
    need(len(rows)==21 and all(x['status']=='NOT_READY' for x in rows),'angle table')
    byid={int(x['id']):x for x in rows}
    ps=d['power_scenario_only']
    need(len(byid)==ps['n_settings']==15 and ps['minimum_B_minus_enrolment']==None,'power scenario')
    for a,b in ps['pure_paired_contrasts_setting_ids']:
        need(byid[a]['axis']==byid[b]['axis'] and all(byid[t]['input']=='plus' for t in [a,b]),'pair')
        need(float(byid[a]['p0_pooled'])==1 and float(byid[b]['p0_pooled'])==0,'orientation')
    refs=load('original/original/P0.json')['trial_set']
    need(len(refs)==5 and all(abs(float(r['p0_ideal'])-float(byid[j]['p0_pooled']))<1e-12 for j,r in enumerate(refs)),'original P0')
    bom=load('Stueckliste.json')
    allitems=bom['items']
    known=[x for x in allitems if x['catalogue_per_unit']!=None]
    need(len({x['id'] for x in allitems})==len(allitems)==19 and all(x['status']=='HOLD' for x in allitems),'BOM')
    need(len(known)==3 and sum(x['qty'] for x in known)==9 and bom['delivered_total']==None,'open prices')
    need(sum(x['qty']*x['catalogue_per_unit'] for x in known)==3481,'cost subtotal')
    print('PASS | masks, probes, herald denominator, 15 settings, 21 rows, 19 BOM entries')
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--repo',type=Path)
    args=cli.parse_args()
    integrity();sources(args.repo)
    replay('optik.py','Winkel.csv','--table')
    replay('optik.py','Optik.txt')
    replay('q02_math/versetzer.py','q02_math/Lauf.txt')
    replay('q02_math/versetzer.py','q02_math/Versetzer.json','--json')
    replay('q02_stabil/phase.py','q02_stabil/Lauf.txt',str(R/'original/Stellungen.csv'))
    replay('q02_lab/bauraum.py','q02_lab/Geometrie.json','--json')
    replay('Geometrie_Zusatz.py','Oeffnung.txt')
    replay('budget.py','Budget.txt')
    replay('kontrast.py','Kontrast.txt')
    replay('original/planung.py')
    contract()
    replay('bericht.py','X6_QGC_02.html')
    print('PASS | MODEL ONLY | Hardware and CHSH NOT_RUN | NOT_READY | P3 HOLD')

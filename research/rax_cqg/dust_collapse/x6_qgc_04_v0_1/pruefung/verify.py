"""X6-QGC-04. Offline reproduction, plus optional comparison of local repository inputs."""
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
    need(d['commit']=='bbb4f2bc46828e608df1803b5787520801c6fe03' and len(d['sources'])==24,'origin')
    for n,m in d['sources'].items():
        need(sha(R/n)==m['sha256'],n)
        if repo:need(sha(repo/m['path'])==m['sha256'],m['path'])
    print('PASS | 24 reference files', 'and repository comparison' if repo else '')
def design():
    p=load('Pruefplan.json')
    need((p['id'],p['stage'],p['hardware'],p['integration'],p['assembly'],p['CHSH'],p['CST-DUST-P3'])==('X6-QGC-04','DESIGN_ONLY','NOT_RUN','NOT_READY','HOLD','NOT_RUN','HOLD'),'release')
    need(not p['contains_device_commands'] and not p['preregistered'],'boundary')
    a=load('quelle/abnahme.json')
    need(a['run_id'] is None and a['fabrication']=='HOLD' and all(a[k]=='NOT_RUN' for k in ('G3','G4','G5','CHSH')),'baseline')
    def csvrows(f):
        with (R/f).open(encoding='utf8') as data:return list(csv.DictReader(data))
    g=csvrows('M2.csv')
    need(len(g)==p['geometry']['fields']==19 and all(v['release']=='HOLD' and v['beam_z_mm']=='75' for v in g),'carrier')
    need([v['station'] for v in g][4:12]==['T0','Test','Q+','Wt','Q-','BD2','D','Tap'],'order')
    s=csvrows('q04_ort/Folge.csv')
    need(len(s)==len({r['id'] for r in s})==44 and all(r['status']=='NOT_READY' for r in s),'imaging')
    import io,collections
    raw=subprocess.check_output([sys.executable,'-IBS','-X','utf8',str(R/'gruppen.py'),'--expand'],cwd=R)
    rows=list(csv.DictReader(io.StringIO(raw.decode())))
    need([int(r['group_id']) for r in rows]==list(range(1,9217)),'groups')
    need(all(r['status']=='NOT_READY' and r['external_steps_each']=='4' and r['max_pilot_each']=='1' for r in rows),'no commands')
    ref=p['reference']
    need(collections.Counter(v['role'] for v in rows)=={'SPECTRAL':ref['spectral_groups'],'SPATIAL':ref['spatial_groups'],'BLIND_ZERO_RESERVED':ref['reserved']},'groups')
    need(len({(v['phi_deg'],v['sign'],v['approach'],v['projection'],v['offset_Hz']) for v in rows[:8514]})==8514,'grid')
    need(ref['max_groups']==len(rows) and ref['reference_radius_min']==.9 and ref['phase_steps_deg']==[0,90,180,270],'reference')
    need(load('quelle/Plan03.json')['precision_scenario']['residual_scalar_phase_mrad']==p['projection']['phase_limit_mrad']==5,'phase')
    print('PASS | 19 fields, 44 spatial settings, 9216 group IDs, status locked')
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path)
    args=parser.parse_args()
    repo=args.repo.resolve() if args.repo else None
    options=('--repo',str(repo)) if repo else ()
    integrity();sources(repo)
    for folder,name,tab in [('q04_mechanik','mechanik','Layout.csv'),('q04_ort','ort','Folge.csv'),('q04_phase','referenz',None)]:
        src=folder+'/'+name+'.py'
        if tab:replay(src,folder+'/'+tab,'--csv')
        replay(src,folder+'/Lauf.txt',*options)
    for src,tab,run in [('integration','M2','M2'),('moden','Proben','Moden'),('gruppen','Gruppen',None)]:
        replay(src+'.py',tab+'.csv','--csv')
        replay(src+'.py',run+'.txt' if run else None)
    replay('messbogen.py','Messbogen.json','--template')
    replay('messbogen.py',None,'--test')
    blank=subprocess.check_output([sys.executable,'-IBS',str(R/'messbogen.py')],cwd=R)
    need(blank.strip()==b'NOT_READY | incomplete','empty')
    replay('bericht.py','X6_QGC_04.html')
    design()
    print('PASS | X6-QGC-04 DESIGN_ONLY | Hardware and CHSH NOT_RUN | NOT_READY | Assembly and P3 HOLD')
if __name__=='__main__':main()

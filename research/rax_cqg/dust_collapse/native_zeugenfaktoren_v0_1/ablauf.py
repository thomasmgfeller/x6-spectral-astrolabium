"""One-shot execution and separate read-only replay. Run from this package root."""
import sys,os,json,time,hashlib,subprocess,platform
from pathlib import Path
from datetime import datetime,timezone

ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
assert __debug__ and not os.environ.get('PYTHONOPTIMIZE')
D=Path('Arbeit')
SEALS=Path('Siegel')
PROC=Path('Prozesse')
ORD=('N25','N26')
ENG={'H':'haupt.py','U':'unabhaengig/rechnen.py'}
ENV=dict(os.environ,PYTHONHASHSEED='0',PYTHONDONTWRITEBYTECODE='1')
def now():return datetime.now(timezone.utc).isoformat()
def digest(b):return hashlib.sha256(b).hexdigest()
def sha(p):return digest(Path(p).read_bytes())
def load(p):return json.loads(Path(p).read_bytes())
def dump(p,v):
    with Path(p).open('xb') as fp:
        fp.write((json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode())
def environment():
    import sympy
    from sympy.external.gmpy import GROUND_TYPES
    return dict(python=sys.version,platform=platform.platform(),sympy=sympy.__version__,
        factor_code_sha256=sha(sympy.polys.polytools.__file__),backend=GROUND_TYPES,
        vars={'PYTHONDONTWRITEBYTECODE':'1','PYTHONHASHSEED':'0'},monomials=200000,
        symbolic_family_seconds=240,ref='dfcd2b57a24c84988b57c99839eb8de4f42dab60')
def files():
    out={}
    for p in sorted(Path('.').rglob('*')):
        assert not p.is_symlink()
        if p.is_file():
            assert '__pycache__' not in p.parts and p.suffix not in ('.pyc','.pyo')
            out[str(p)]=sha(p)
    return out
def checkseal(label):
    book=load(SEALS/(label+'.json'))
    assert book['label']==label and book['status']=='PASS' and book['count']==len(book['files'])
    for p,h in book['files'].items():assert sha(p)==h,p
    return book
def seal(label,paths):
    m={str(p):sha(p) for p in sorted(paths)}
    dump(SEALS/(label+'.json'),dict(label=label,status='PASS',time_utc=now(),count=len(m),files=m))
    checkseal(label)
def preflight():
    import subprocess
    assert not (D.exists() or SEALS.exists() or PROC.exists())
    for args in [['eingang/pruefen.py'],['haupt.py','controls'],['unabhaengig/kontrollen.py'],['vorab.py']]:
        p=subprocess.run([sys.executable,'-B',*args],check=True,capture_output=True,env=ENV,timeout=120)
        assert not p.stderr
        print(p.stdout.decode().strip()[:600])
    dump('Laufumgebung.json',environment())
    for d in (D,SEALS,PROC):d.mkdir()
    seal('00_Plan',list(files()))
    print('Plan',sha('Siegel/00_Plan.json'),checkseal('00_Plan')['count'])
def launch(label,args,previous,limit=240):
    bound={n:sha(SEALS/(n+'.json')) for n in previous}
    for n in previous:checkseal(n)
    path=D/(label+'.json')
    assert not path.exists()
    start=PROC/(label+'_Start.json')
    record=PROC/(label+'_Ende.json')
    assert not record.exists()
    cmd=[sys.executable,'-B',*args]
    dump(start,dict(label=label,utc=now(),args=args,prior_seals=bound,timeout=limit))
    t=time.monotonic()
    try:
        p=subprocess.run(cmd,env=ENV,capture_output=True,timeout=limit)
        out,err,rc,timeout=p.stdout,p.stderr,p.returncode,False
    except subprocess.TimeoutExpired as exc:
        out,err,rc,timeout=exc.stdout or b'',exc.stderr or b'',None,True
    dt=time.monotonic()-t
    success=rc==0 and not err and not timeout and dt<=limit
    try:
        data=json.loads(out)
        assert data.get('status','PASS')=='PASS'
    except Exception:success=False
    with path.open('xb') as fp:fp.write(out)
    dump(record,dict(label=label,utc=now(),status='PASS' if success else 'NOT_CERTIFIED',
        start_sha256=sha(start),stdout_sha256=sha(path),stdout_bytes=len(out),stderr=err.decode(errors='replace'),
        exit_code=rc,timed_out=timeout,elapsed_seconds=dt))
    print(label,success,round(dt,3),len(out),err.decode(errors='replace')[:400],flush=True)
    return success
def paths(labels):
    return [p for n in labels for p in (D/(n+'.json'),PROC/(n+'_Start.json'),PROC/(n+'_Ende.json'))]
def attempt():
    assert files()==dict(checkseal('00_Plan')['files'],**{'Siegel/00_Plan.json':sha('Siegel/00_Plan.json')})
    assert environment()==load('Laufumgebung.json')
    previous=['00_Plan']
    def group(name,runs):
        results=[launch(label,args,previous) for label,args in runs]
        if not all(results):
            dump('Abbruch.json',dict(status='NOT_CERTIFIED',stage=name,results=results))
            raise SystemExit(1)
        seal(name,paths([k for k,a in runs])+[SEALS/(n+'.json') for n in previous])
        previous.append(name)
    group('01_Faktoren',[('Faktor_'+f,['haupt.py','factor',f]) for f in ORD])
    for phase,i in [('symbol',2),('interval',5)]:
        for j,(code,exe) in enumerate(ENG.items()):
            group(f'0{i+j}_{code}_{phase}',[(f'{code}_{phase}_{f}',[exe,phase,f]) for f in ORD])
        group(f'0{i+2}_Vergleich_{phase}',[('Vergleich_'+phase,['abgleich.py',phase])])
        print(phase,load(D/('Vergleich_'+phase+'.json'))['counts'],flush=True)
if __name__=='__main__':
    if sys.argv[1:] == ['seal']:preflight()
    elif sys.argv[1:]==['execute']:attempt()
    else:raise SystemExit('Use python3 -B alles_pruefen.py for a read-only replay.')

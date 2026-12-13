"""Read-only verification of this final package. No fresh factor search."""
import time
from ablauf import *
def snapshot():
    return {p:(h,Path(p).stat().st_mtime_ns,Path(p).stat().st_mode,Path(p).stat().st_size) for p,h in files().items()}
def verify(book):
    lines=Path('SHA256SUMS').read_text().splitlines()
    manifest={}
    for line in lines:
        h,k=line.split('  ',1)
        assert k not in manifest and k!='SHA256SUMS'
        manifest[k]=h
    assert manifest=={k:v[0] for k,v in book.items() if k!='SHA256SUMS'}
    order=['00_Plan','01_Faktoren','02_H_symbol','03_U_symbol','04_Vergleich_symbol','05_H_interval','06_U_interval','07_Vergleich_interval']
    labels=[[],['Faktor_'+f for f in ORD]]
    for phase in ('symbol','interval'):
        for code in ENG:labels.append([code+'_'+phase+'_'+f for f in ORD])
        labels.append(['Vergleich_'+phase])
    assert set(SEALS.glob('*.json'))=={SEALS/(n+'.json') for n in order}
    for i,n in enumerate(order):
        seal=checkseal(n)
        if not i:
            assert 'eingang/Daten.json' in seal['files'] and 'alles_pruefen.py' in seal['files']
            continue
        prev={m:sha(SEALS/(m+'.json')) for m in order[:i]}
        want={str(p) for p in paths(labels[i])}|{str(SEALS/(m+'.json')) for m in prev}
        assert set(seal['files'])==want
        for label in labels[i]:
            start=PROC/(label+'_Start.json');end=PROC/(label+'_Ende.json');p=D/(label+'.json')
            a,b=load(start),load(end)
            assert a['label']==b['label']==label and a['prior_seals']==prev
            assert a['timeout']==240 and b['start_sha256']==sha(start) and b['stdout_sha256']==sha(p)
            assert b['exit_code']==0 and not b['timed_out'] and b['status']=='PASS' and not b['stderr']
            assert b['stdout_bytes']==p.stat().st_size and 0<=b['elapsed_seconds']<=240
            if i==1:assert a['args']==['haupt.py','factor',label[-3:]]
            assert load(SEALS/(order[i-1]+'.json'))['time_utc']<=a['utc']<=b['utc']<=seal['time_utc']
    assert len(list(PROC.glob('*_Start.json')))==len(list(PROC.glob('*_Ende.json')))==12

def replay():
    book=snapshot()
    verify(book)
    steps=[]
    def step(args,key=None):
        p=subprocess.run([sys.executable,'-B',*args],env=ENV,capture_output=True,timeout=240)
        assert not p.returncode and not p.stderr, (args,p.stderr.decode())
        if key is not None:
            assert args==load(PROC/(key+'_Start.json'))['args']
            assert p.stdout==(D/(key+'.json')).read_bytes(), key
        steps.append(dict(command=args,sha256=digest(p.stdout),bytes=len(p.stdout),exit_code=0,compared=key))
    for args in [['eingang/pruefen.py'],['vorab.py'],['haupt.py','controls'],['unabhaengig/kontrollen.py']]:
        step(args)
    for phase in ('symbol','interval'):
        for code,exe in ENG.items():
            for f in ORD:step([exe,phase,f],code+'_'+phase+'_'+f)
        step(['abgleich.py',phase],'Vergleich_'+phase)
    assert book==snapshot()
    print(json.dumps(dict(status='PASS',steps=steps,count=len(steps),unchanged_files=len(book),
          manifest_sha256=sha('SHA256SUMS'),factor_search_calls=0,stored_factor_sources_verified=2,
          comparison=load(D/'Vergleich_interval.json')['counts'],phase_seals=8),sort_keys=True))
if __name__=='__main__':replay()

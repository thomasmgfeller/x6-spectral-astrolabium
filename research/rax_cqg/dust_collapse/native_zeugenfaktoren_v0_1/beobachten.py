"""Run from the final study. Start and end evidence are recorded exclusively outside the package."""
import sys,subprocess,time
from pathlib import Path
from ablauf import *
from alles_pruefen import snapshot
def observe(location,tag):
    out=Path(location).resolve()
    assert not out.is_relative_to(ROOT)
    out.mkdir(exist_ok=True,parents=True)
    a=out/(tag+'_Start.json')
    b=out/(tag+'_Ende.json')
    assert not b.exists()
    book=snapshot()
    cmd=[sys.executable,'-B','alles_pruefen.py']
    dump(a,dict(tag=tag,utc=now(),manifest=sha('SHA256SUMS'),observer=sha('beobachten.py'),command=cmd))
    t=time.monotonic()
    p=subprocess.run(cmd,env=ENV,capture_output=True,timeout=1800)
    dt=time.monotonic()-t
    after=snapshot()
    status='PASS' if book==after and p.returncode==0 and not p.stderr and json.loads(p.stdout)['status']=='PASS' else 'FAIL'
    doc=dict(tag=tag,start=load(a),start_sha256=sha(a),utc=now(),exit_code=p.returncode,elapsed_seconds=dt,
       stdout=p.stdout.decode(),stdout_sha256=digest(p.stdout),stderr=p.stderr.decode(),before=book,after=after,status=status)
    dump(b,doc)
    print(tag,dt,status,len(book),sha(b),doc['stdout_sha256'],doc['stderr'][:500])
    assert status=='PASS'
if __name__=='__main__':observe(*sys.argv[1:])

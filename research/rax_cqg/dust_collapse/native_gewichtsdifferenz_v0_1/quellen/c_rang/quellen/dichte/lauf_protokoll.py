#!/usr/bin/env python3
"""Record an actually observed child process. Never invent success from fixtures."""
import argparse, datetime, hashlib, json, os
from pathlib import Path
import subprocess, time

p=argparse.ArgumentParser()
p.add_argument('--record',type=Path,required=True)
p.add_argument('--cwd',type=Path,required=True)
p.add_argument('--timeout',type=int,default=540)
p.add_argument('command',nargs=argparse.REMAINDER)
a=p.parse_args()
assert not a.record.exists(), 'never overwrite an observed record'
cmd=a.command[1:] if a.command[:1]==['--'] else a.command
assert cmd
env=os.environ.copy()
env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
t=time.perf_counter()
try:
    r=subprocess.run(cmd,cwd=a.cwd,env=env,capture_output=True,timeout=a.timeout)
    exitcode,stdout,stderr,timedout=r.returncode,r.stdout,r.stderr,False
except subprocess.TimeoutExpired as e:
    exitcode,stdout,stderr,timedout=None,e.stdout or b'',e.stderr or b'',True
elapsed=time.perf_counter()-t
record={'schema':'observed_child_process_v0_1','start_utc':start,
        'finish_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'elapsed_seconds':elapsed,'command':cmd,'working_directory':str(a.cwd.resolve()),
        'environment_overrides':{'PYTHONDONTWRITEBYTECODE':'1','PYTHONHASHSEED':'0'},
        'exit_code':exitcode,'timed_out':timedout,
        'stdout':stdout.decode('utf-8',errors='replace'),'stderr':stderr.decode('utf-8',errors='replace'),
        'stdout_sha256':hashlib.sha256(stdout).hexdigest(),'stderr_sha256':hashlib.sha256(stderr).hexdigest(),
        'observer_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
a.record.parent.mkdir(parents=True,exist_ok=True)
with a.record.open('x') as f:json.dump(record,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
print(json.dumps({'exit_code':exitcode,'timed_out':timedout,'elapsed_seconds':elapsed,
                  'record':str(a.record),'stdout':record['stdout'],'stderr':record['stderr']},sort_keys=True))
raise SystemExit(exitcode if exitcode is not None else 124)

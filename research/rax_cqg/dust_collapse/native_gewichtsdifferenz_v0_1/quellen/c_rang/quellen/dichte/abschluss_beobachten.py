#!/usr/bin/env python3
"""Observe a real final replay, storing its record outside the tested package."""
import argparse, datetime, hashlib, json, os
from pathlib import Path
import subprocess, sys, time


def snapshot(root):
    result={}
    for f in sorted(root.rglob('*')):
        assert not f.is_symlink()
        if f.is_file():
            st=f.stat()
            result[f.relative_to(root).as_posix()]={'bytes':st.st_size,'mtime_ns':st.st_mtime_ns,
                'mode':st.st_mode,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--package',type=Path,required=True)
    p.add_argument('--record',type=Path,required=True)
    a=p.parse_args();root=a.package.resolve();target=a.record.resolve()
    assert root.is_dir() and not target.is_relative_to(root) and not target.exists()
    before=snapshot(root)
    start=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.perf_counter()
    env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
    command=[sys.executable,'-B','alles_pruefen.py']
    try:
        r=subprocess.run(command,cwd=root,env=env,capture_output=True,timeout=1800)
        code,stdout,stderr,timedout=r.returncode,r.stdout,r.stderr,False
    except subprocess.TimeoutExpired as e:
        code,stdout,stderr,timedout=None,e.stdout or b'',e.stderr or b'',True
    elapsed=time.perf_counter()-t
    after=snapshot(root)
    parsed=None
    try:parsed=json.loads(stdout)
    except (ValueError,UnicodeDecodeError):pass
    passed=(code==0 and not timedout and not stderr and before==after
            and isinstance(parsed,dict) and parsed.get('execution_status')=='PASS'
            and parsed.get('stages_passed')==12)
    result={'schema':'density_delta45_observed_final_replay_v0_1','execution_status':'PASS' if passed else 'FAIL',
        'start_utc':start,'finish_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'elapsed_seconds':elapsed,'package_path':str(root),'command':command,
        'environment_overrides':{'PYTHONDONTWRITEBYTECODE':'1','PYTHONHASHSEED':'0'},
        'exit_code':code,'timed_out':timedout,
        'stdout':stdout.decode('utf-8',errors='replace'),'stderr':stderr.decode('utf-8',errors='replace'),
        'stdout_sha256':hashlib.sha256(stdout).hexdigest(),'stderr_sha256':hashlib.sha256(stderr).hexdigest(),
        'observer_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'snapshot_before':before,'snapshot_after':after,
        'package_membership_bytes_mtimes_modes_unchanged':before==after,'replay_summary':parsed}
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('x') as f:json.dump(result,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
    print(json.dumps({'execution_status':result['execution_status'],'elapsed_seconds':elapsed,
                      'exit_code':code,'files':len(before),'record':str(target)},sort_keys=True),flush=True)
    raise SystemExit(0 if passed else 1)


if __name__=='__main__':main()

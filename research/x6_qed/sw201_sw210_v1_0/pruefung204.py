"""Compare the extended reports with the previous reader and rerun controls."""
from pathlib import Path
import sys
import json
import subprocess

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'sw191_sw200_v1_0'


def check(name, run=True):
    data=(HERE/(name+'.json')).read_bytes()
    if run:
        out=subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=HERE)
        assert out.replace(b'\r\n',b'\n')==data,name
    return json.loads(data)


def replay(quick=False):
    if not __debug__:
        raise RuntimeError('Enable assertions')
    subprocess.run([sys.executable,'-IBS','verify.py']+(['--quick'] if quick else []),
                   cwd=OLD,check=True)
    for name in ('gegenprobe','messung203','veto','pfade202'):
        check(name)
    rows=check('serien204',not quick)
    old=json.loads((HERE.parent/'sw181_sw190_v1_0/serien184.json').read_bytes())
    assert len(rows)==len(old)==4
    for r,s in zip(rows,old):
        assert r['samples']==14400300 and r['ids']==s['ids']==36000
        assert r['epoch']==[s['run'],s['all5']] and r['SW16'] is s['decision']
        assert len(r['cases'])==len(s.get('cases',[]))
    cases=rows[0]['cases']
    assert len(cases)==16
    for c,p in zip(cases,old[0]['cases']):
        assert (c['index'],c['profile'])==(p['index'],p['name'])
        assert c['prior_clear']==bool(p['results']['C']['released_ids'])
        failed=c['profile'] in ('narrow','SW155_short')
        assert c['wrong_bit_released']==c['identical']==failed
        assert c['ids']==(36000 if failed else 0)
        assert c['SW16'] is (True if failed else None)
    assert sum(r['wrong_bit_released'] for r in cases)==4
    print('SW204 OK | 4 controls | 16 cases | 4 false releases in model')


if __name__=='__main__':
    replay('--quick' in sys.argv)

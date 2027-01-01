"""Reproduce H211 with Python 3.12. --quick reads archived series."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

P=Path(__file__).resolve().parent
O=P.parent/'sw201_sw210_v1_0'
if not __debug__:
    raise RuntimeError('Assertions required')
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--quick',action='store_true')
quick=parser.parse_args().quick

def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def read(name):
    return json.loads((P/(name+'.json')).read_bytes())

def check(name,target=None,*args):
    target=target or name
    data=(P/(target+'.json')).read_bytes()
    actual=subprocess.check_output([sys.executable,'-IBS',name+'.py',*args],cwd=P)
    assert actual.replace(b'\r\n',b'\n')==data,name

assert sorted((P/'SHA256SUMS').read_text().splitlines())==sorted(
    digest(f)+'  '+f.name for f in P.iterdir() if f.is_file() and f.name!='SHA256SUMS')
refs=read('reference')
assert json.loads((O/'reference.json').read_bytes()).items()<=refs.items()
for path,h in refs.items():
    assert digest(P.parents[2]/path)==h,path
subprocess.run([sys.executable,'-IBS','verify.py']+(['--quick'] if quick else []),cwd=O,check=True)
for name in ('regular212','ladung213','zeit214','gegen214','grenzen217','regression218'):
    check(name)
if not quick:
    check('serie211','controls212','--controls')
    check('serie211')
s=read('status')
a=read('serie211')
assert [dict(row,cases=[]) for row in a]==read('controls212')
assert s['SW215']==s['SW205']==s['SW185']=='STOP' and s['SW195']=='PASS_IN_F'
assert s['SW220']==s['SW210']=='HOLD' and s['SW220_report']=='COMPLETE'
assert s['synthetic_only'] and not s['photon_release'] and not s['qkd_release']
assert s['hardware']==s['lab']==s['fpga']=='NOT_RUN'
assert len(a)==s['intact_series']==4 and [r['SW16'] for r in a]==[True,True,False,True]
assert all(r['negative_tests']==10 and r['endpoint_clear'] for r in a)
cases=a[0]['cases']
assert cases==read('regression218')['cases'] and len(cases)==s['variants']==16
assert sum(c['wrong_bit_released'] for c in cases)==s['false_releases']==4
print('SW211–220 OK | H211 STOP | 4/16 | preparation HOLD')

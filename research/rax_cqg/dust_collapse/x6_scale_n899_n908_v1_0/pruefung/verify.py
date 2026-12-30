# SPDX-License-Identifier: Apache-2.0
"""Offline replay of the N899–908 calculations."""
from pathlib import Path
import sys
import json
from hashlib import sha256

if not __debug__:
    raise SystemExit("Run without -O")
root = Path(__file__).resolve().parent
hashes = {}
for line in (root/'SHA256SUMS').read_text('utf8').splitlines():
    digest, name = line.split('  ', 1)
    p = root/name
    assert name == p.name and name not in hashes and p.is_file() and not p.is_symlink(), name
    assert sha256(p.read_bytes()).hexdigest() == digest, name
    hashes[name] = digest
assert set(hashes) == {p.name for p in root.iterdir() if p.name not in ('SHA256SUMS','__pycache__')}
assert hashes['kern.py']=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
assert hashes['Pruefplan.md']=='f987c634745fd52df76a8c07fcfd3911e6ee6255d86cf7073fc5e270cc4130b1'
assert hashes['N903.md']=='e6a692c4cd3d8d4a5aea5abb26566055c3e2c47bfe6993e1efb90e9c992a463b'
from concurrent.futures import ThreadPoolExecutor
import subprocess

gate=(root/'N903.md').read_text('utf8')
before=('paar','motor','fehler','probe','kontrolle','impuls','integral','zeuge')
after=('start','messung','kette','bilanz')
for name in ['Pruefplan.md','Fachpruefung.md','Algebra.md','Integral.md','Einschluss.md','Zeuge.md','kern.py','abgleich.py']+[n+ext for n in before for ext in ('.py','.json')]:
    assert hashes[name]+'  '+name in gate
m=json.loads((root/'lauf.json').read_bytes())
assert m['files']=={n:d for n,d in hashes.items() if n not in ('lauf.json','Entscheidung.md')}
assert (m['base'],m['plan'],m['decision'])==('dc34f617db8a864d9abd87ef29c45b16b04c6611','39244b99d34bc7e5ee0785a0cc10fdf1f069baea','5d358dcbba1d860fbaf703d146d3603974fa8a65')
assert (m['gate'],m['P3'],m['Lambda'],m['variant'])==('N903 PASS','HOLD',0,'II')
status=(root/'Entscheidung.md').read_text('utf8')
assert hashes['lauf.json'] in status
for n,flag in enumerate('DONE DONE DONE PASS PASS CONDITIONAL OPEN NEGATIVE PARTIAL DONE'.split(),899):
    assert f'| N{n} | {flag} |' in status and m['steps']['N'+str(n)]==flag

def replay(name):
    value=json.loads(subprocess.check_output([sys.executable,'-IBS',str(root/(name+'.py'))]))
    assert value==json.loads((root/(name+'.json')).read_bytes()), name
    print(name,'OK',flush=True)
    return value

sys.path.insert(0,str(root))
import abgleich
with ThreadPoolExecutor(max_workers=3) as pool:
    assert abgleich.check(dict(zip(before,pool.map(replay,before))))==48
    tested=dict(zip(after,pool.map(replay,after)))
assert tested['messung']['zero_reading_admissible']
assert [v['sign'] for v in tested['kette']['zero_end']]==[0,0,1]
print('PASS N899–N908 replay | N903 PASS ideal | 296 inputs | N906 NEGATIVE | P3 HOLD')

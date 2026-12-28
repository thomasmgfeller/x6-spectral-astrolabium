#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from hashlib import sha256
import json,sys,re,subprocess,math
if not __debug__:raise SystemExit('Ohne -O ausführen')
base=Path(__file__).resolve().parent
def sha(p):return sha256(p.read_bytes()).hexdigest()
files=set()
for row in (base/'SHA256SUMS').read_text('utf8').splitlines():
    key,rel=row.split('  ',1)
    p=base/rel
    assert p.resolve().is_relative_to(base) and not p.is_symlink() and p not in files and sha(p)==key,rel
    files.add(p)
assert files=={p for p in base.rglob('*') if p.is_file() and p!=base/'SHA256SUMS' and '__pycache__' not in p.parts}
assert sha(base/'kern.py')=='a656777168dd235df423f585f568bbaaddc5784ebd7603f4a845a5b6ee23dade'
assert sha(base/'bilanz/signal.js')=='6e9f959750e8d33ecbf5c9b9a876ab9c57c74bb1fdc9d913cd6e8727b4bccd9c'
print('PASS SHA-256',len(files))
for i,doc in enumerate(['zugang','transport','abschluss','bilanz']):
    hd=(base/doc/'Herleitung.md').read_text('utf8')
    assert list(map(int,re.findall(r'^## N(\d+)\b',hd,re.M)))==list(range(379+10*i,389+10*i))
def run(doc,cmd='test',name='Lauf'):
    wd=base/doc
    out=subprocess.check_output([sys.executable,'-IBS','-X','utf8',cmd+'.py'],cwd=wd).decode().splitlines()
    assert out==(wd/(name+'.txt')).read_text('utf8').splitlines(),doc
    print('PASS',doc,cmd,len(out))
    return [s.split() for s in out if s]
a,b,c,d=[run(k) for k in ['zugang','transport','abschluss','bilanz']]
for k in range(2,7):
    ar=next(r for r in a if r[0]==str(k))
    br=next(r for r in b if r[0]==str(k))
    cr=next(r for r in c if r[0]==str(k))
    assert int(ar[4])==int(br[1])==int(cr[1])==k**(k-2)
    if k<6:assert br[4]==cr[5]
for row in b:
    if len(row)==7 and row[1] in ('binary','path','star'):
        k=int(row[0])
        dr=next(r for r in d if r[1:5]==[row[1],row[0],'-','0'])
        assert int(row[2])==2*k-2 and int(row[3])==k*(k-1)
        assert int(dr[7])==116*k-9 and int(dr[10])==int(row[-1])+6
wd=base/'bilanz'
out=subprocess.check_output(['node','sicht.js'],cwd=wd).decode()
for obs,ref in zip(out.splitlines(),(wd/'Sicht.txt').read_text('utf8').splitlines(),strict=True):
    x,y=obs.split(' ',1)
    u,v=ref.split(' ',1)
    assert x==u
    for f,g in zip(json.loads(y),json.loads(v),strict=True):
        assert math.isclose(f.pop('score'),g.pop('score'),rel_tol=1e-10) and f==g
print('PASS NS · 5 synthetische Reihen')
print('PASS N379–N418 · interne Reproduktion · P3 HOLD')

# SPDX-License-Identifier: Apache-2.0
"""Abgleich der früheren Prüfwerte mit dem eingebetteten Referenzpaket."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import runpy
import sys

if not __debug__:
    raise SystemExit('Ohne Optimierung ausführen.')
here=Path(__file__).resolve().parent
root=here.parent/'ref/ref'
path=here/'vorprobe.py'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='e110eee61d038b11b658931ea11d46761377dc61423f8d9b41f3124caa629442'
# Capture inputs of the unmodified earlier calculation.
data={}
def collect(frame,event,value):
    if event=='return' and frame.f_code.co_name in ('benchmark','radial') and frame.f_code.co_filename==str(path):
        for name in ('ends','profiles','ticks','digests'):
            if name in frame.f_locals:
                data[name]=frame.f_locals[name]
old=sys.getprofile()
try:
    sys.setprofile(collect)
    probe=runpy.run_path(str(path),run_name='__main__')
finally:
    sys.setprofile(old)
a=runpy.run_path(str(root/'ref/a36/test.py'))
log=(root/'ref/a36/Lauf.txt').read_text().splitlines()
for s in (-1,1):
    e,c,f,t,w,*_=a['system'](s,a['schalte']('L',1941,s,0)[:3],F(1941),F(0),2049,a['sym'](-3))
    n=e+1
    V=set(range(n+2))
    pre={x:{i for i,j in c if j==x} for x in V}
    post={x:{j for i,j in c if i==x} for x in V}
    edges=sorted((i,j) for i,j in c if not (post[i]&pre[j]))
    assert edges==list(map(tuple,probe['LINKS'][str(n)]))
    assert probe['closure'](n+2,edges)==set(c)
    assert pre[3]==pre[15]=={0,1,2}
    for i in (3,15):
        assert [c[k,i] for k in (0,1,2)]==[16,-9,1]
    assert {i for i in V if not w[i]}=={15,17,20,22}
    assert w[3]==a['Poly'](F(1,8)) and not w[15]
    assert t[15]==a['Poly'](F(196609,65536))
    assert t[3]==a['Poly'](F(19,6))+a['sym'](-3)/2**21
    assert c[15,16]==F(99999999999,10**11)
    def swap(p):
        return {(p.get(i,i),p.get(j,j)):v for (i,j),v in c.items()}
    mirrored=swap({17:20,20:17,n:n+1,n+1:n})
    assert mirrored.keys()==c.keys() and mirrored!=c
    assert c[20,18]-c[17,18]==F(1,10**11)
    assert t[20]-t[17]==a['Poly'](F(1941,2**22*10**17))
    if n==26:
        assert swap({23:24,24:23})==c
    start=next(j for j,row in enumerate(log) if row.startswith('N'+str(n)+' |'))
    left,right=log[start+1],log[start+5]
    assert 'eta=-1 w16' in left and 'eta=+1 w16' in right
    assert (int(left.split()[-1]),int(right.split()[-2]))==data['ends'][n]
    print('PASS N'+str(n),'I1.36 | Hasse, fields, symmetries, endpoints')
history=runpy.run_path(str(root/'n6/praeparieren.py'))['history']
def profile(u,v):
    return 3+F(u,65536),F(1,4)+F(v,262144)
seed=hashlib.sha256((root/'n6/Plan.md').read_bytes()).digest()
o=json.loads((root/'n6/Oeffnung.json').read_text())
profiles=[(F(0),F(0)),(F(1),F(0)),profile(o['U'],o['V'])]
for i in range(3):
    u,v=[int.from_bytes(seed[k:k+2],'big') for k in (4*i,4*i+2)]
    profiles.append(profile(u,v))
assert profiles==data['profiles']
for n in (16,32):
    for (A,b),expected in zip(profiles,data['ticks'],strict=True):
        H=history(n,A,b)
        edges=sorted((int(i[1:]),int(j[1:])) for i,j in H['causal_edges'])
        digest=hashlib.sha256(json.dumps(edges).encode()).hexdigest()
        last=next(z['radius_tick'] for z in H['events'] if z['tick']==8 and z['track']==n)
        assert digest==data['digests'][n] and last==expected
        assert len(H['outer_material_boundary'])==(9 if A else 0)
    print('PASS N6',n,'| six profiles, edges and radius ticks',*data['ticks'])
print('PASS | previous controls reproduced | P3 HOLD')

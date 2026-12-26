# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO
from subprocess import check_output
from sys import executable


if not __debug__:
    raise SystemExit("assertions required")
root = Path(__file__).resolve().parent
old = check_output([executable,'-IBS','test.py'],cwd=root/'n26')
assert old.splitlines() == (root/'n26/Lauf.txt').read_bytes().splitlines()
print(old.decode().strip())
with redirect_stdout(StringIO()):
    m = run_path(str(root.parent/'n32/test.py'))
p = run_path(str(root.parent/'n33/test.py'))['p']
P, U, W = [m[key] for key in ('P','U','W')]
base = m['field'](P,U,W)
profiles = {}
checks = 0
for a,b in [(1,2),(2,1)]:
    parents = P+(4,)*a+(9,)*b
    u = U+(64,)*3
    w = W+(Q(1,4*a),)*a+(Q(1,4*b),)*b
    d,val,f,r,past = m['field'](parents,u,w)
    assert d==11 and val==base[1] and f[10:]==r[10:]==[0]*3
    assert r[:10] == [z+y for z,y in zip(base[3],m['LOAD'])]
    sig = tuple(sorted(len(z) for z in past[10:]))
    assert sig == (5,)*a+(6,)*b
    for offset in range(13):
        perm = [(5*j+offset)%13 for j in range(13)]
        renamed = {perm[j]:perm[i] for j,i in enumerate(parents) if i is not None}
        inv = {v:i for i,v in enumerate(perm)}
        assert sorted(inv[renamed[perm[j]]] for j in range(10,13))==[4]*a+[9]*b
    cuts = [set()]
    for j,i in enumerate(parents):
        cuts += [s|{j} for s in cuts if i is None or i in s]
    for charge in (1,Q(1,7)):
        for j in range(17):
            x=Q(j,16)
            A,B=x*charge,(1-x)*charge
            q=[charge]+[A]*4+[B]*5+[A/a]*a+[B/b]*b
            for s in cuts:
                flux=sum(q[j] for j,i in enumerate(parents) if i in s and j not in s)
                assert flux+sum(q[j] for j in s if j>=10)==charge*(0 in s)
                checks+=1
            for k in (None,0,1):
                y=Q(1,2) if k is None else p(x,k)
                law=profiles.setdefault((charge,j,k),{})
                law[sig] = y if a==2 else 1-y
                assert min(law.values())>=0
assert all(sum(law.values())==1 for law in profiles.values())
for (charge,j,k),law in profiles.items():
    assert law==profiles[1,j,k]
    assert sum(law[s]*len(s) for s in law)==3
for k,expected in [(None,0),(0,Q(1,2)),(1,Q(11,16))]:
    left,right=(profiles[1,j,k] for j in (4,12))
    tv=sum(abs(left[s]-right[s]) for s in left)/2
    assert tv==expected
    print("k",k,"P(5,5,6)",left[5,5,6],right[5,5,6],"TV",tv)
assert checks==3808 and len(profiles)==102
print("PASS N34 | 3808 cuts | 102 laws | source token only | P3 HOLD")

# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from hashlib import sha256
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parents[1]/'n62'
out = StringIO()
with redirect_stdout(out):
    one = run_path(str(base/'test.py'))['one']
assert out.getvalue().splitlines() == (base/'Lauf.txt').read_text().splitlines()
commit = '35a5f672f4dc07af32fc91d3d23e7502bba4d7b9'
design = dict(A=(2,2,'231210'), B=(2,4,'221210'), C=(8,8,'23120'),
              D=(16,16,'0'), E=(3,3,'23120'))
seen = {(F(i,4),F(j,4)) for i in range(1,9) for j in range(1,9)}
print('Controls N62 PASS | seed',commit)
for group,(u,v,forecast) in design.items():
    hits,miss = 0,0
    for j in range(8):
        name = group+str(j)
        b = sha256((commit+name).encode('ascii')).digest()
        r,s = [F(x,8)+F(int.from_bytes(b[h:h+4],'big')%10001-5000,1000000)
               for x,h in [(u,0),(v,4)]]
        result = 'OPEN'
        if (r,s) not in seen:
            seen.add((r,s))
            try:
                a,_ = one(4*r,4*s)
            except ArithmeticError:
                a = []
            except AssertionError:
                a = []
            if a and a[-1]==0:
                result = 'HIT' if a == list(map(int,forecast)) else 'MISS'
                hits += int(result=='HIT')
                miss += int(result=='MISS')
        else:
            a = []
        print(name,r,s,forecast,result,'|',*a)
    print(group, 'hits',hits,'miss',miss,'open',8-hits-miss)
print('PASS N65 | scoring finished')

# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    Order=run_path(str(Path(__file__).resolve().parents[1]/'n68'/'test.py'))['Order']

def run(mode):
    o=Order(F(1062,137))
    z=None
    for x in [-F(5,4),0,1,2,3]:
        z=o.add(x, [] if z is None else [z],fixed=x!=3)
    a=b=z
    for x in range(4,12):
        a=o.add(x,[a])
        b=o.add(x,[b])
        if x==4 and mode:
            y=o.add(5,[a if mode==1 else z])
    if mode:
        assert all(y not in past for past in o.past)
        return [value for i,value in enumerate(o.p) if i!=y],o.w[y],o.p[y]
    return o.p

ref=run(0)
assert ref[4]==ref[5]==0
for mode in [1,2]:
    now,w,res=run(mode)
    times=[-F(5,4),0,1,2,3,4]
    coeff=[0,0,-8,16,-9,1] if mode==1 else [0,-8,16,-9,1,0]
    expected=[c*(5-x) for c,x in zip(coeff,times)]
    delta=[(x-y)/w for x,y in zip(now,ref)]
    assert delta[:6]==expected and all(x==0 for x in delta[6:])
    assert sum(delta)+res/w==0
    D=sum(c*(5-x)**2 for c,x in zip(coeff,times))
    assert D==(-19 if mode==1 else -21)
    assert w==(531+F(1062,137)*D)/4096
    assert now[4]!=0
    print('case',mode,'D',D,'weight',w,'changes / w',*delta[:6],'Y / w',res/w)
print('PASS N72 | full order through 11 | sum and first moment | both probes disturb release')

# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from fractions import Fraction as F
import runpy, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    ref=runpy.run_path(str(Path(__file__).resolve().parents[1]/'ref/n6/test.py'))
for n in (16,32):
    acc=[]
    for name,(amp,shape) in ref['profiles'].items():
        if not amp: continue
        h=ref['history'](n,amp,shape)
        d=F(h['radius_tick'])
        ticks={e['id']:e['radius_tick'] for e in h['events']}
        r=[ticks[u]*d for u in h['outer_material_boundary']]
        skeleton=h['causal_edges'],h['proper_tick'],h['outer_material_boundary']
        if not acc: first=skeleton
        assert first==skeleton
        speed=(r[0]-r[1])*8
        assert 0<speed<1
        # conservative enclosure for 8R1 - 7R0 - R8
        residual=8*r[1]-7*r[0]-r[8]
        lo,hi=(residual-16*d)/(r[0]-r[8]+2*d),(residual+16*d)/(r[0]-r[8]-2*d)
        print(n,name,'hold % 100, linear %',float(100*lo),float(100*hi))
        second=2*r[1]-r[0]-r[2]
        acc.append(((second-4*d)*64,(second+4*d)*64))
        for k in [2,8]:
            signal=k*r[1]-(k-1)*r[0]-r[k]
            assert signal>0
            print(' k',k,'D %.10f budget %.10f'%(signal,signal/(2*k)),
                  'resolved 1e-6,1e-5',*(signal>2*k*(d+2*F(1,q)) for q in [10**6,10**5]))
        print(' inward second difference/h^2',ref['pair'](acc[-1]))
    print('disjoint pairs / 10',sum(x[1]<y[0] for x in acc for y in acc))
    assert len(acc)==5 and max(x[0] for x in acc)>min(x[1] for x in acc)
print('PASS N10 | retrospective diagnostics')

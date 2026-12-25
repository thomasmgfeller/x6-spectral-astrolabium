# SPDX-License-Identifier: Apache-2.0
"""Diagnostic on classical data after the main run."""
from contextlib import redirect_stdout
from io import StringIO
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit("Use Python without -O")
with redirect_stdout(StringIO()):
    r = run_path(str(Path(__file__).with_name('test.py')))

def power(R):
    s=10**24
    a=R**3*s*s
    k=isqrt(a.numerator//a.denominator)
    assert k*k<=a<(k+1)**2
    return Q(k,s),Q(k+1,s)

def forecast(initial,next_reading,d,h):
    a,b=initial*d,next_reading*d
    p,q=power(a)[0],power(a+d)[1]
    v,w=power(b)[0],power(b+d)[1]
    assert h==Q(1,8) and 0<w<p
    mass=Q(2,9)*((p-w)/h)**2,Q(2,9)*((q-v)/h)**2
    lo,hi=8*v-7*q,8*w-7*p
    assert lo>0
    return mass,(lo*lo,hi*hi),8*b-7*(a+d)

for n in (16,32):
    seen=set()
    for label,(amp,shape) in r['profiles'].items():
        if not amp:
            continue
        hist=r['history'](n,amp,shape)
        d=Q(hist['radius_tick'])
        edge=hist['outer_material_boundary']
        def read(j):
            return next(e['radius_tick'] for e in hist['events'] if e['id']==edge[j])
        a,b=read(0),read(1)
        mass,cube,straight=forecast(a,b,d,Q(hist['proper_tick']))
        assert b not in seen
        seen.add(b)
        target=read(8)*d
        lower,upper=r['exterior'](hist)
        assert lower<=mass[0]<=mass[1]<=upper
        assert cube[0]<=target**3<(target+d)**3<=cube[1]
        assert straight>target+d
        print(n,label,'M',r['pair'](mass),'straight line excess >',int((straight-target-d)*10**6),'x 10^-6')
    assert len(seen)==5
print('PASS | classical first two readings only | retrospective')

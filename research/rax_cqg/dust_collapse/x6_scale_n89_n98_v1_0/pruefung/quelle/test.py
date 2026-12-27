# SPDX-License-Identifier: Apache-2.0
"""Threshold emission on three identically prepared pulse trains."""
from fractions import Fraction as Q

assert __debug__
for s in (-1,0,1):
    for m in range(1,4):
        v = [17536-4384*m,17537-4100*m,17501-2744*m,17654]+[17782]*14
        for memory in (False,True):
            def clock():
                readings = [Q(0)]
                for i,current in enumerate(v[1:],1):
                    if i==1:
                        enabled = (current != 9337) if memory else True
                    r=1+Q(s,3)*enabled
                    dt = {17654:2-r,17782:r}.get(current,Q(1))
                    assert dt>0
                    readings.append(readings[-1]+dt)
                return readings
            A,B=clock(),clock()
            assert A==B
            pulse=[next(i for i,a in enumerate(A) if a>=level) for level in (0,2,4)]
            assert pulse==[0,2,4] and [A[i] for i in pulse]==[0,2,4]
            arrivals=[B[i+3] for i in pulse]
            z=[(b-a)/2 for a,b in zip(arrivals,arrivals[1:])]
            r=1+Q(s,3)*(m!=2 or not memory)
            assert z==[r,r]
            assert all((B[i+5]-B[i+3])==(A[i+2]-A[i]) for i in range(3,12))
            print('s',s,'m',m,'memory',int(memory),'send',*pulse,'receive times',*arrivals,'Z',*z)
print('PASS N93/95 | 18 three-pulse trains | thresholds 0,2,4 | conditional clocks')

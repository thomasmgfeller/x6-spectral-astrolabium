# SPDX-License-Identifier: Apache-2.0
"""N911/12. Exact kinetic scales and joint test against the two enclosures."""
from fractions import Fraction as Q
from math import isqrt
import json
from pathlib import Path
root=Path(__file__).resolve().parent

def read(name):
    return json.loads((root/(name+'.json')).read_bytes())

def bounds(x):
    a,b=map(Q,x)
    assert a<=b
    return a,b

def lower(x):
    i=x*10**12//1
    return ('-' if i<0 else '')+f'{abs(i)//10**12}.{abs(i)%10**12:012d}'

def upper(x):
    return lower(Q(-(-x*10**12//1),10**12))

def scale(i):
    s=Q(1601,1000)
    A=[[-1,0,0,1,0],[-1600,-1,0,1600,1],[0,-1600,0,0,1600],[s,0,0,-s,0],[0,s,0,0,-s]]
    rows=[[int(i==j) for j in range(5)],A[i],
          [sum(A[i][l]*A[l][j] for l in range(5))*Q(1,2) for j in range(5)]]
    sq=sum(v*w*Q(1,m*(a+b+1)*100**(a+b))
           for a,x in enumerate(rows) for b,y in enumerate(rows)
           for v,w,m in zip(x,y,[1,1,1,1000,1000]))
    r=isqrt(sq*10**30//1)
    lo,hi=Q(r,10**15),Q(r+1,10**15)
    assert lo**2<=sq<hi**2
    return sq,lo,hi

def check():
    if not __debug__:raise SystemExit('Run without -O')
    t,b,w=map(read,('taylor','integral','zeuge'))
    def overlap(x,y):
        a,b=bounds(x)
        c,d=bounds(y)
        assert max(a,c)<=min(b,d),(x,y)
    z=t['N909']
    for x,y in zip(z['C1']+[z['zero']],[w['yes_left'],w['yes_right'],w['zero_end']]):overlap(x,y)
    result={}
    for i,pol in enumerate((-1,1,-1)):
        sq,g,h=scale(i)
        low=g*Q(199,10**6)
        high=h*Q(201,10**6)
        data=dict(g2=str(sq),g=[lower(g),upper(h)],threshold=[lower(low),upper(high)])
        n=sig=0
        for name,trial in [('taylor',t),('integral',b)]:
            yes=[]; null=[]
            for j,p in enumerate(trial['profiles']):
                ref=t['profiles'][j]
                assert p['ns']==ref['ns']
                assert set(p['modes'])=={'0','-50','50','100','C'}
                for d,row in p['modes'].items():
                    other=ref['modes'][d]
                    overlap(row['raw'][i],other['raw'][i])
                    if name=='integral':
                        for r,win in zip(other['rotors'],row['times'],strict=True):overlap(r['window'],win)
                    a,c=bounds(row['read'][i])
                    if d=='0':
                        assert a<=0<=c
                        null.append(max(-a,c))
                    else:
                        direction=pol*(-1 if d=='-50' or (d=='C' and j==0) else 1)
                        yes.append(min(direction*a,direction*c))
                assert Q(p["gap_lower"][i])>0
                assert Q(p['gap_lower'][i] if name=='taylor' else p['gap'][i][0])>0
            N,S=max(null),min(yes)
            data[name]=dict(null_max=upper(N),signal_min=lower(S),margin_min=lower(min(low-N,S-high)))
            n=max(n,N)
            sig=min(sig,S) if sig else S
        m=Q(1,10**6)
        assert n+m<low and sig-m>high
        data['k_interval_inward']=[upper((n+m)*20/low),lower((sig-m)*20/high)]
        result['WYL'[i]]=data
    return result

if __name__=='__main__':print(json.dumps(check(),indent=2,sort_keys=True))

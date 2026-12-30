# SPDX-License-Identifier: Apache-2.0
"""N899–902. Exact threshold comparisons and simultaneous Taylor differences."""
from math import isqrt
from pathlib import Path
from fractions import Fraction as F
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import paar as p

def dec(x,up=False):
    d=10**15
    n=-((-x*d)//1) if up else (x*d)//1
    return ('-' if n<0 else '')+str(abs(n)//d)+'.'+str(abs(n)%d).zfill(15)

def run():
    raw=json.loads(Path(__file__).with_name('paar.json').read_bytes())
    H=F('.01')
    mu=F('1.001')
    eta=F('1e-5')
    error=2*eta+24*F('3e-7')+3*F('1e-8')
    scales=[1-H+mu*H**2/3,1+mu*(1600*H)**2/3]
    out={}
    for j,name in enumerate('WY'):
        n=isqrt(scales[j]*10**36//1)
        gl,gh=F(n,10**18),F(n+1,10**18)
        assert gl**2<=scales[j]<gh**2
        old=F(['.0005','.00132'][j])
        data=dict(g2=str(scales[j]),g=[dec(gl),dec(gh,True)],error=str(error))
        for tag in ('nominal','shared','box'):
            d=raw[tag]
            assert max(map(lambda x:abs(F(x)),d['tube'][32+3*j]))<24
            vals={}
            for i,group in enumerate(d['groups']):
                for mode in ('0','-50','50','100','C'):
                    a,b=map(F,group[mode][2+j])
                    s=(1 if j else -1)*((1 if i else -1) if mode=='C' else (1 if int(mode)>0 else -1))
                    if mode=='0':
                        s=0
                        v=max(abs(a),abs(b))+error
                    else:
                        v=min(s*a,s*b)-error
                    row=dict(sign=s,bound=dec(v,not s))
                    for key,lo,hi in [('common',14*eta*gl,14*eta*gh),('legacy',old,old)]:
                        margin=v-hi*F('1.005') if s else lo*F('.995')-v
                        assert margin>F('1e-6'),(name,tag,i,mode,key,margin)
                        row[key]=dec(margin)
                    vals[str(i)+'/'+mode]=row
            data[tag]=vals
        out[name]=data
    B=p.pair('box')[0]
    gap=[]
    for profile in p.profiles:
        small,large=[p.drive(profile,b,'box') for b in (50,100)]
        rows=[]
        for a,b,c in zip(large[p.N//2:],small[p.N//2:],B[p.N//2:]):
            rows.append([p.ev(p.add(p.add(a[j],b[j],-1),p.add(c[h],c[h],-1),-1))*s
                         for j,h,s in [(12,8,-1),(15,11,1)]])
        gap.append([dec(min(F(x.a,p.k.D) for x in col)-2*error) for col in zip(*rows)])
    out['amplitude_after_errors']=gap
    return out

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(run(),indent=2,sort_keys=True))

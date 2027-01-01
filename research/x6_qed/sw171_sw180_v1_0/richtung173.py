"""Two triangular net-current gates. Sample generation only, no reader access."""
from math import copysign
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sw161_sw170_v1_0'))
import schutz163 as s

NAMES=('SW155','SW155_short','smooth155','small','smooth','narrow','central','triple')


def profile(name):
    if name in NAMES[:6]:
        return s.profile(name)
    assert name in NAMES[6:]
    return dict(name=name,height=.53,d_ps=.10,shape=1,
                width_ps=.2*(1-.5/.53),area_ps=.106 if name=='triple' else .053,
                W_max=.19875 if name=='triple' else .1325)


def primitive(p,x):
    # Integral of the voltage disturbance, up to an additive constant.
    def part(h,d,c=0,shape=1):
        r=min(abs(x-c)/d,1)
        y=r-r*r/2 if shape==1 else r-r**3+3*r**5/5-r**7/7
        return copysign(h*d*y,x-c)
    ans=part(p['height'],p['d_ps'],shape=p['shape'])
    if p['name']=='triple':
        ans+=sum(part(.33125,.08,c) for c in (-.37,.37))
    return ans


def values(p,sign,a=.25,delta=0):
    # Integration by parts. Raw values up to the exponentially small plateau tail.
    F=lambda x:primitive(p,x)
    return tuple(round(sign*(F(c+a)-2*F(c)+F(c-a))/a,12)
                 for c in (delta-a,delta+a))


def code(pair):
    # 0 quiet, 1 positive, 2 negative, two ternary digits above ready=1.
    def digit(x):
        return 0 if abs(x)<.10 else (1 if x>0 else 2)
    return 1+3*digit(pair[0])+digit(pair[1])


def test():
    assert code((.1,0))!=1 and code((0,-.1))!=1
    epoch=(6901,'test')
    clean=s.pack(epoch,'R',1)
    assert s.reader(epoch,'R',1,clean)
    for value in (0,*range(2,10)):
        assert not s.reader(epoch,'R',1,s.pack(epoch,'R',1,(0,23,value)))
    assert not s.reader(epoch,'R',1,s.pack(epoch,'R',1,end_alarm=True))
    assert not s.reader(epoch,'R',1,clean[:2])
    for changes in [dict(epoch='old'),dict(times=(-100,211,350,600)),
                    dict(lane=2),dict(alarm=True),dict(origin=1),dict(sensor='B')]:
        bad=(clean[0][0]._replace(**changes),)+clean[0][1:]
        assert not s.reader(epoch,'R',1,(bad,)*3)
        assert not s.reader(epoch,'R',1,(bad,*clean[1:]))
    data=[]
    for name in NAMES:
        p=profile(name)
        assert abs(primitive(p,1)-primitive(p,-1)-p['area_ps'])<1e-14
        for sign in (-1,1):
            peaks=[max(map(abs,values(p,sign,i/1000,j/1000)))
                   for i in range(240,261) for j in range(-20,21)]
            data.append(dict(name=name,sign=sign,nominal=values(p,sign),
                             min_peak=min(peaks),max_peak=max(peaks),grid=len(peaks),
                             guaranteed_alert_on_grid=sum(v-.005>=.10 for v in peaks),
                             possible_alert_on_grid=sum(v+.005>=.10 for v in peaks)))
    return data


if __name__=='__main__':
    print(json.dumps(test(),indent=2,sort_keys=True))

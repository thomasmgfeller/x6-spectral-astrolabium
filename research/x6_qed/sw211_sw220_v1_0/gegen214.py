"""Rational local comparison at H211. Time in fs, voltage divided by U."""
from fractions import Fraction as F
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def read(block, file):
    return json.loads((BASE / block / file).read_bytes())[0]


def hundredths(x):
    return (100*x+F(1,2))//1


def positive_integral(f, points):
    # Piecewise linear interpolant. Insert the zero of each sign-changing piece.
    total = F(0)
    for a,b in zip(points, points[1:]):
        x,y = f(a),f(b)
        if min(x,y) < 0 < max(x,y):
            total += (b-a)*max(x,y)**2/(2*abs(x-y))
        else:
            total += (b-a)*(max(x,0)+max(y,0))/F(2)
    return total


def trial(i, bit, old, later):
    sign = 1-2*bit
    h = F(3,4)
    def d(t):
        return bit+sign*h*max(0,1-abs(t))
    assert int(d(0)>F(1,2)) != bit and d(-1)==d(1)==bit
    assert -500 < -1 < 1 < 500  # local injection strictly inside open interval
    area = positive_integral(lambda t: abs(d(t)-bit), [-1,0,1])
    assert area==h
    assert area/8000+F(2,100)<F(1,4)   # V
    assert area/32000+F(1,100)<F(1,16) # L and matching M
    assert area/400<F(1,5)             # W
    excursion = 2*(1-F(1,2)/h)
    assert excursion<2000<40000         # F, J
    r = [sign*h/500,-sign*h/500]
    assert max(map(abs,r))<F(1,10)
    # Charge before sign separation. Both support intervals fit in +/-4 ps.
    def j(t):
        return (d(t)-d(t-200))*5
    knots = [-4000,-1,0,1,199,200,201,4000]
    assert max(abs(j(t)) for t in knots)<5
    q = [positive_integral(lambda t: s*j(t)-F(1,1000),knots)/1000
         for s in (1,-1)]
    assert q[0]==q[1]==(h*5-F(1,1000))**2/(h*5000) and q[0]<F(1,200)
    p,n = [(hundredths(x)+3) for x in q]
    lo = max(0,bit*100-2-n,bit*100-2-p)
    hi = min(100,bit*100+2+p,bit*100+2+n)
    assert lo<=hi and (lo>50 if bit else hi<50)
    mean = positive_integral(d,[-130,-1,0])/130
    code = hundredths(mean)
    dwell = 2*(1-F(1,4)/h)
    assert code==100*bit and dwell<40
    match = []
    for name in ('SW155_short','narrow'):
        prev, = [a for a in old['cases'] if a['index']==i and a['name']==name]
        hist, = [a for a in later['cases'] if a['index']==i and a['profile']==name]
        assert prev['legacy_clear'] and prev['R_code']==1 and prev['stored']==bit
        assert prev['D']==1-bit
        c = prev['results']['C']
        assert c['codes']==[hundredths(x) for x in q]+[100*bit]*2
        assert c['visible_equal'] and c['SW16'] and c['released_ids']==36000
        assert hist['code']==code and not hist['dwell_veto'] and hist['identical']
        assert hist['SW16'] and hist['ids']==36000 and hist['wrong_bit_released']
        match.append(name)
    return dict(index=i, stored=bit, D_at_P=d(0), area_fs=area,
                opposite_fs=excursion, R=r, C_q=q, C_interval_percent=[lo,hi],
                mean=mean, code=code, dwell_fs=dwell, matched_legacy_codes=match)


def run():
    old = read('sw181_sw190_v1_0','serien184.json')
    later = read('sw201_sw210_v1_0','serien204.json')
    assert old['all5'] and old['run']==6901
    b = old['bounds']
    assert b['XY'] > max(v for k,v in b.items() if k!='XY')
    return [trial(i,bit,old,later) for i,bit in ((23,0),(26,1))]


if __name__=='__main__':
    print(json.dumps(run(),default=str,sort_keys=True,indent=2))

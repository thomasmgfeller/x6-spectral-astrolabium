"""Conditional prefix bounds. Exact decimal inputs in fF, ps, mA/V, fC/V."""
from fractions import Fraction as F
import json

def main():
    cases=[]
    for c in map(F,['21.35','22.33','140']):
        for m in map(F,['0.25','0.5']):
            for t in (450,500,550,570,620,1100):
                q=c*m
                limit=q*1000/t
                assert limit*t/1000==q
                cases.append(dict(C=str(c),margin=str(m),fs=t,
                    strict_current_limit=str(limit),at_53_reserve=str(q-53*F(t,1000))))
    assert F('22.33')/4*1000/550==F('10.15')
    # Simple independent interval certificate for a series monitor.
    offsets=[i for i in range(-150,151)]
    pairs=[(x,y) for x in offsets for y in offsets if abs(x-y)<=10]
    accepted=[x for x,y in pairs if abs(y)<=60]
    assert max(map(abs,accepted))==70 and all(abs(y)<=60 for x,y in pairs if abs(x)<=50)
    print(json.dumps(dict(cases=cases,accepted_fs=[min(accepted),max(accepted)]),
                     sort_keys=True,indent=2))
if __name__=='__main__':
    main()

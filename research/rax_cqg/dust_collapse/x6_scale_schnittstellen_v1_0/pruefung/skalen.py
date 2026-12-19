# SPDX-License-Identifier: Apache-2.0
"""Nach aussen gerundete Trefferwahrscheinlichkeit im 1+1-Diamanten."""
from pathlib import Path
import json
from fractions import Fraction as Q
from math import factorial
from motiv2d import motiv

D = 10**32
STEPS = (8, 9, 25, 26, 100, 1000, 4096, 10000, 100000)

def run(exact):
    good, kernel, weights = motiv.automatik()
    assert len(good)==3 and len(kernel)==16 and sum(weights.values())==factorial(7)
    for h, out in kernel.values():
        assert h in (0,1) and sum(out.values())==7 and min(out.values())>0
    # Jede Zeile wirkt auf die unbedingte Masse ohne bisherigen Treffer.
    edges = [(a,b,m) for a,(h,out) in kernel.items() for b,m in out.items()]
    keys = range(len(kernel))
    loss = [7+kernel[a][0] for a in keys]
    def directed(up):
        def div(x,d):
            return (x + (d-1 if up else 0))//d
        v = [div(D*weights[a],5040) for a in keys]
        expected = 0
        results = {}
        for i in range(8,max(STEPS)+1):
            w = [(i-loss[a])*v[a] for a in keys]
            for a,b,m in edges:
                w[b] += v[a]*m
            v = [div(x,i) for x in w]
            expected += div(D,1680*i)
            if i in STEPS:
                results[i] = (sum(v),expected)
        return results
    lo,hi = directed(False),directed(True)
    rows={}
    for i in STEPS:
        p=[D-hi[i][0],D-lo[i][0]]
        e=[lo[i][1],hi[i][1]]
        assert 0 < p[0] <= p[1] < D and 0 < e[0] <= e[1] < D
        if i>8: assert p[1] <= e[0]
        assert p[1]-p[0] <= (i-6)*16 and e[1]-e[0] <= i-7
        if str(i) in exact['N']:
            old=exact['N'][str(i)]
            for prefix,pair,title in [('p',p,'mindestens_ein_Treffer'),('E',e,'Erwartungswert')]:
                a,b=old[title]
                assert a*D<=pair[0]*exact['Intervallnenner']<=pair[1]*exact['Intervallnenner']<=b*D
                if prefix+'_exakt' in old:
                    assert pair[0] <= Q(old[prefix+'_exakt'])*D <= pair[1]
        rows[i]={'p_mindestens_ein_Treffer':p,'Erwartung':e}
    return {'Nenner':D,'Grenzen':rows}

if __name__=='__main__':
    ref=json.loads((Path(__file__).parent/'motiv2d/test.json').read_bytes())['Diamant']
    print(json.dumps(run(ref),indent=2))

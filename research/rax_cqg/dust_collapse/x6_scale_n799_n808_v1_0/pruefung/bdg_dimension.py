# SPDX-License-Identifier: Apache-2.0
"""Supplementary N794 check. Open intervals, all comparable pairs and formal MM inversion."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, gamma
from pathlib import Path
import sys
import json
root = Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from testfeld import core


def mm(d):
    return gamma(d+1)*gamma(d/2)/(2*gamma(1.5*d))


def diagnostic(data):
    ratio = Q(data['R'],comb(data['N'],2))
    lo,hi = 1.,8.
    assert mm(lo)>ratio>mm(hi)
    for _ in range(55):
        mid = (lo+hi)/2
        if mm(mid)>ratio:
            lo = mid
        else:
            hi = mid
    assert abs(mm(mid)-float(ratio))<1e-12
    return dict(fraction=str(ratio),formal_dimension=format(mid,'.7f'))


def count(p,subset):
    h = Counter()
    for y in subset:
        assert p[y]<=subset
        for x in p[y]:
            h[sum(x in p[z] for z in p[y])] += 1
    n = len(subset)
    return dict(N=n,R=sum(h.values()),N0=h[0],N1=h[1],N2=h[2],N3=h[3],
                BDG=n-h[0]+9*h[1]-16*h[2]+8*h[3],
                histogram=[h[i] for i in range(max(h)+1)])


def main():
    data = json.loads((root/'n794.json').read_bytes())
    results = dict(classes={})
    contacts = range(198,207)
    moments = {}
    all_stats = {}
    for name in data['extensions']:
        g = [e for e,n in enumerate(name) for _ in range(int(n))]
        p = core(g).past
        assert len(p)==207
        assert len(set(range(207)).difference(*p))==35
        for a in (0,99):
            s = count(p,set(range(a,a+99)))
            assert results.setdefault('stem',s)==s
        for i in contacts:
            past = count(p,p[i])
            assert results.setdefault('past',past)==past
            h = Counter(sum(x in p[z] for z in p[i]) for x in p[i])
            assert [h[j] for j in range(4)]==[2,2,4,4]
        t = count(p,set(range(207)))
        assert all_stats.setdefault('full',t)==t
        common = Counter(len(p[i]&p[j]) for i,j in combinations(contacts,2))
        d = sum(p[i]==p[j] for i,j in combinations(contacts,2))
        assert d==sum(comb(int(n),2) for n in name)
        results['classes'][name] = dict(t,D=d,common={str(i):v for i,v in common.items()})
    for law,weights in data['laws'].items():
        mean = sum(Q(w)*results['classes'][c]['D'] for c,w in weights.items())
        assert mean==Q(data['mean_D'][law])
        moments[law] = mean
    assert abs(mm(4)-0.1)<1e-14
    output = dict(exact=results,MM={k:diagnostic(t) for k,t in
                  dict(all_stats,stem=s,past=past).items()},
                  gaps={k:str(moments['X6']-m) for k,m in moments.items() if k!='X6'})
    print(json.dumps(output,sort_keys=True,indent=2))


if __name__=='__main__':
    main()

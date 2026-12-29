# SPDX-License-Identifier: Apache-2.0
"""N789–792. Integrate the order polytope. Only the J decision and its normalizer."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial as fac, lcm, prod
from functools import lru_cache
import json
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent))
import kern

R = range(3)
PERM = list(permutations(R))
J = (1,)*9


def geometry():
    o = kern.Order()
    o.stem(6)
    assert len(o.past)==99 and max(map(len,o.past))==31
    assert [i for i,p in enumerate(o.past) if len(p)==31]==o.pins[0][1:]
    assert sum(map(len,o.past))==1853
    covers = [p.difference(*(o.past[j] for j in p)) for p in o.past]
    assert sum(map(len,covers))==127
    return dict(stem=99, tips=o.pins[0][1:],relations=2*1853+9*64,links=2*127+18)


def release():
    # Density of w = 1-max(A7,B7), integrating the 58 other base vertices.
    patterns = Counter()
    for slots in combinations(range(18),9):
        ranks = [slots,tuple(i for i in range(18) if i not in slots)]
        powers = [0]*23   # five common sites and two ordered arms
        for i,j in [(5,2),(4,4),(4,1),(2,5),(2,2),(1,4)]:
            powers[5+max(ranks[0][9-i], ranks[1][9-j])] += 6
        patterns[tuple(powers),5+max(a[6] for a in ranks)] += 1
    r = Counter()
    for (powers,h),n in patterns.items():
        # Integrate earlier births from w to 1, later ones from 0 to w.
        p = {0:F(n,6**12)}
        for b in powers[:h]:
            p = {k+b+1:-v/(k+b+1) for k,v in p.items()}
            p[0] = -sum(p.values())
        d,f = 0,F(1)
        for b in reversed(powers[h+1:]):
            d += 1+b
            f /= d
        for a,v in p.items():
            r[a+d+powers[h]] += f*v
    assert max(r)==58
    return r


def tail():
    # Density of the three r tips, excluding (120/12!)^3.
    # v_i=w-z_i with z0<z1<z2. Integrate p at distance d from the release.
    bad = Counter()
    for l,q in enumerate([F(1),F(1),F(2,5),F(1,10)]):
        for k in range(13-l):
            bad[l+k] -= q*comb(12,l)*comb(12-l,k)*(-1)**k
    out = Counter()
    for choice in product([None]+[k for k,v in bad.items() if v],repeat=3):
        used = [i for i,t in enumerate(choice) if t is not None]
        if not used:
            continue
        b = [12-(k or 0) for k in choice]
        d = 1+sum(choice[i] for i in used)
        b[max(used)] += d
        out[tuple(b)] += prod(bad[choice[i]] for i in used)/d
    # Empty subset contributes w times v0^12 v1^12 v2^12.
    out[12,12,12] += 1
    return {k:v for k,v in out.items() if v}


def density():
    # Integral over w from z2 to 1. Store by (a,b) and total degree t.
    r = release()
    tail_poly = tail()
    den = lcm(*(v.denominator for v in tail_poly.values()))
    coeff = Counter()
    for (a,b,c),v in tail_poly.items():
        k = int(v*den)
        for i in range(a+1):
            u = k*comb(a,i)
            for j in range(b+1):
                y = u*comb(b,j)
                for l in range(c+1):
                    coeff[i,j,l] += y*comb(c,l)*(-1)**(i+j+l)
    scale = lcm(*(v.denominator for v in r.values()))*lcm(*range(1,98))
    scaled = [(m,int(v*scale)) for m,v in r.items() if v]
    poly = defaultdict(Counter)
    weights = {t:[(m+38,v//(m+38-t)) for m,v in scaled] for t in range(38)}
    for (a,b,c),k in coeff.items():
        if k:
            t = a+b+c
            for s,v in weights[t]:
                poly[a,b][t] += k*v
                poly[a,b][s] -= k*v
    p = {ab:[(t,v) for t,v in q.items() if v] for ab,q in poly.items() if any(q.values())}
    unit = F(120,fac(12))**3/(den*scale)
    one = 6*unit*sum(F(v,(a+1)*(a+b+2)*(t+3)) for (a,b),q in p.items() for t,v in q)
    assert one>0 and (one*fac(99)).denominator==1
    return p,unit,int(one*fac(99))


def matrices():
    # Every margin-three table, constructed without choosing a first matching.
    for a,b,c,d in product(range(4),repeat=4):
        m=(a,b,3-a-b,c,d,3-c-d,3-a-c,3-b-d,a+b+c+d-3)
        if min(m)>=0:
            yield m


def orbit(m):
    return {tuple(m[3*i+j if not swap else 3*j+i] for i in a for j in b)
            for a,b,swap in product(PERM,PERM,range(2))}


def chambers(m):
    # z sorted increasingly. Orient L as the side completed first in this order.
    result = Counter()
    for p in permutations(range(6)):
        left = p[-1]>=3
        bits = tuple(int((i<3)!=left) for i in p)
        d = []
        for t,i in enumerate(p):
            d.append(sum(m[3*min(i,j)+max(i,j)-3] for j in p[t+1:] if (i<3)!=(j<3)))
        assert sum(d)==9
        stop = 1+max(i for i,x in enumerate(bits) if x==0)
        result[stop,bits[:stop-1],tuple(d[:stop-1])] += 1
    assert sum(result.values())==720
    return result


def counts():
    poly,unit,stem_count = density()
    reps = sorted({min(orbit(m)) for m in matrices()})
    assert len(reps)==5 and sum(len(orbit(m)) for m in reps)==55
    ch = {m:chambers(m) for m in reps}
    # Six simplex divisions are performed with one common multiplier per step.
    D = lcm(*range(1,208))
    inv = [0]+[D//i for i in range(1,208)]
    degs = sorted({s for q in poly.values() for s,v in q})
    last = {ij:{s:sum(v*inv[s+t+15] for t,v in q) for s in degs}
            for ij,q in poly.items()}
    raw = Counter()
    for h in (3,4,5):
        # At L3 all nine contact powers have entered. Contract all suffixes here.
        keys = {key for m in reps for key in ch[m] if key[0]==h}
        tally = Counter()
        for (i,j),u in last.items():
            z = {s:v*inv[s+i+j+14]*(inv[s+i+13] if h<=4 else 1)*
                 (inv[s+12] if h==3 else 1) for s,v in u.items()}
            for (a,b),q in poly.items():
                val = sum(v*z[s] for s,v in q)
                if val:
                    tally[a,b,i if h>=4 else 0,j if h==5 else 0] += val
        for key in keys:
            _,bits,d = key
            left,right = 0,2
            idx = []
            for bit in bits:
                if bit:
                    idx.append(right)
                    right+=1
                else:
                    idx.append(left)
                    left+=1
            a,b = idx[:2]
            c = idx[2] if h>=4 else None
            f,g = d[0]+1,sum(d[:2])+2
            k = sum(d[:3])+3
            l = sum(d)+4
            v = 0
            for powers,mult in tally.items():
                t = powers[a]+powers[b]
                y = inv[powers[a]+f]*inv[t+g]
                if h>=4:
                    y *= inv[t+powers[c]+k]
                if h==5:
                    y *= inv[sum(powers)+l]
                v += mult*y
            for m in reps:
                raw[m] += v*ch[m][key]
    out = {}
    for m in reps:
        e = raw[m]*unit**2*fac(207)/D**6
        assert e>0 and e.denominator==1
        stab = 72//len(orbit(m))
        aut = 2**26*stab*prod(map(fac,m))
        assert int(e)%aut==0
        out[m] = (int(e),aut)
    return stem_count,out


def main():
    g = geometry()
    stem,weights = counts()
    total = sum(e//a for e,a in weights.values())
    ex,ax = weights[J]
    csg = F(ex//ax,total)
    rounds = sum(len(set(enumerate(a))|set(enumerate(b))|set(enumerate(c)))==9
                 for a,b,c in product(PERM,repeat=3))
    print(json.dumps(dict(geometry=g,stem_extensions=stem,J_extensions=ex,J_aut=ax,
                          labelled_total=total,J_csg=str(csg),J_x6=str(F(rounds,216)),
                          J_hits=rounds,classes=[''.join(map(str,m)) for m in weights],
                          percolation_half_exponent=comb(207,2)-g['relations']+g['links']),
                     indent=2,sort_keys=True))


if __name__=='__main__':
    main()

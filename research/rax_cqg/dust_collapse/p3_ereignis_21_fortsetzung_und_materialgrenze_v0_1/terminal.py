"""Exact terminal moment tests and old-row witnesses for two successive births."""
from fractions import Fraction as F
from itertools import combinations
from brueche import I
from ordnung import coefficients, FREE


def square(z):
    minimum = 0 if z.l <= 0 <= z.h else min(z.l*z.l, z.h*z.h)
    return I(minimum, z.mag()**2)


def moments(k, clocks, extra):
    total = sum(k.values())
    assert total != 0
    y = {i: clocks[i] + I(-extra, extra) for i in k if k[i]}
    origin = sum(k[i]*v.mid() for i, v in y.items()) / total
    centred = {i: v - origin for i, v in y.items()}
    first = sum((k[i]*v for i, v in centred.items()), I())
    stationary_time = origin + first / total
    density = 19 + sum((k[i]*square(v) for i,v in centred.items()), I()) - square(first)/total
    latest = max((clocks[i].l-extra for i in k))
    return stationary_time, density, latest


def classify(sets, edges, states, expansion, crosscheck=False):
    result = {}
    for name, y in states.items():
        rows = []
        for idx, past in enumerate(sets):
            k = coefficients(edges, past)
            time, density, latest = moments(k, y, expansion)
            if crosscheck:
                total = sum(k.values())
                pairwise = I(19)
                for i, j in combinations(sorted(past), 2):
                    if k[i]*k[j]:
                        a = y[i] - y[j] + I(-2*expansion,2*expansion)
                        pairwise += square(a)*F(k[i]*k[j], total)
                assert pairwise.l <= density.h and density.l <= pairwise.h
                if expansion == 0:
                    assert pairwise.h < 0 or pairwise.l > 0 or time.h <= latest
            reason = ('UHR_ZU_FRUEH' if time.h <= latest else
                      'DICHTEZEILE' if density.h < 0 or density.l > 0 else 'OFFEN')
            rows.append(dict(Ideal=idx,Grund=reason,Uhr=time.data(),D_am_Uhroptimum=density.data(),
                             groesste_Vorgaengeruhr_unten=str(latest)))
        result[name] = rows
    return result


def chains(sets, edges, states):
    result = []
    for a, first in enumerate(sets):
        k = coefficients(edges, first)
        for b, second in enumerate(sets):
            if not first <= second:
                continue
            ell = coefficients(edges, second, first)
            assert k[21] == 1 and ell[21] == -9
            witness = next((i for i in sorted(FREE & second) if
                            k.get(i, 0)*ell[i] >= 0 and (k.get(i, 0) or ell[i])), None)
            if witness is not None:
                result.append(dict(P=a,Q=b,Grund='GLEICHES_VORZEICHEN',i=witness,
                                   Koeffizienten=[k.get(witness,0),ell[witness]]))
                continue
            # The first new event's density equation uses only its old past,
            # even though it now has a successor. A positive quadratic with a
            # positive minimum cannot vanish at any real time.
            assert first == second == frozenset(range(23)) and sum(k.values()) == 1
            minima = {side:moments(k, y, F(0))[1] for side,y in states.items()}
            assert all(x.l > 0 for x in minima.values())
            result.append(dict(P=a,Q=b,Grund='POSITIVES_QUADRATISCHES_MINIMUM',
                               Minima={name:v.data() for name,v in minima.items()}))
    return result


def sqrt_enclosure(value):
    from math import isqrt
    grid = 10**13
    def lower(z):
        return F(isqrt((max(F(0),z)*grid**2)//1), grid)
    return I(lower(value.l),lower(value.h)+F(1,grid))


def density_roots(past, kernel, clocks, extra):
    """All causal times at which a positive first birth may satisfy D_a=0."""
    t, density, latest = moments(kernel,clocks,extra)
    radicand = -density/sum(kernel.values())
    if radicand.h<0:
        return []
    r=sqrt_enclosure(radicand)
    return [v for v in (t-r,t+r) if v.h>latest]


def refitted_chains(sets,edges,states,extra):
    output={}
    for name,clocks in states.items():
        y=[v+I(-extra,extra) for v in clocks]
        table=[]
        for i,p in enumerate(sets):
            roots=density_roots(p,coefficients(edges,p),clocks,extra)
            for j,q in enumerate(sets):
                if not p<=q:
                    continue
                k=coefficients(edges,q,p)
                k[23]=1
                row=[]
                for a in roots:
                    values=y+[a]
                    if sum(k.values())==0:
                        first=sum((val*values[ix] for ix,val in k.items()),I())
                        row.append('UHRMOMENT' if first.l>0 or first.h<0 else 'OFFEN')
                    else:
                        ts,d,last=moments(k,values,0)
                        row.append('UHR_ZU_FRUEH' if ts.h<=last else 'DICHTEZEILE'
                                   if d.l>0 or d.h<0 else 'OFFEN')
                table.append(dict(P=i,Q=j,erste_Uhren=[v.data() for v in roots],Endtests=row))
        output[name]=table
    return output

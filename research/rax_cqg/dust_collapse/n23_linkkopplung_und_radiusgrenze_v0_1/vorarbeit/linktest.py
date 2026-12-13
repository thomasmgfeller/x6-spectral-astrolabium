"""Seitenmessung in einem flachen Kontrollmodell. Python >= 3.10."""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMES = tuple(F(n,64) for n in (30,31,32,33,34))

def load(name):
    return json.loads((ROOT/'eingaben'/name).read_bytes())

def hasse(relation):
    return sorted((i,j) for i,j in relation
                  if not any((i,k) in relation and (k,j) in relation for k in range(22)))

def select_links(links, clocks, t):
    selected = []
    for i,j in links:
        a,b = clocks[i],clocks[j]
        if a[1] < t < b[0]:
            selected.append((i,j))
        elif not (t <= a[0] or b[1] <= t):
            raise ValueError(f'Unsichere Schnitteignung von {(i,j)} bei {t}')
    return selected

def sample_side(points, clocks, edge, t, center, half_radius):
    i,j = edge
    # Alle zulässigen Positionen liegen auf einem Geradenstück.
    us = [(t-a)/(b-a) for a,b in product(clocks[i],clocks[j])]
    lo,hi = min(us),max(us)
    radius = half_radius - (t-F(1,2))/8
    start = [x-y for x,y in zip(points[i],(0,0,center))]
    step = [y-x for x,y in zip(points[i],points[j])]
    def distance_margin(u):
        return sum((x+u*dx)**2 for x,dx in zip(start,step))-radius**2
    den = sum(dx*dx for dx in step)
    closest = max(lo,min(hi,-sum(x*dx for x,dx in zip(start,step))/den)) if den else lo
    low,high = distance_margin(closest),max(distance_margin(lo),distance_margin(hi))
    if low > 0:
        return 1, low
    if high < 0:
        return 0, -high
    raise ValueError(f'Seitenzeichen unbestimmt an {edge}, {t}')

def main():
    pair = load('Vergleichspaar.json')
    spheres = load('Kugelzeuge.json')
    coords = [tuple(map(F,xyz)) for xyz in load('Ortskoordinaten.json')]
    relation = set(map(tuple,pair['relation']))
    links = hasse(relation)
    rows = []
    for prep in ('heavy','light'):
        field = pair[prep]
        clocks = [tuple(map(F,x)) for x in field['normalized_clocks']]
        positive = [F(w[0])>0 for w in field['weight_box']]
        assert len(coords)==len(clocks)==22 and len(relation)==152
        for t in TIMES:
            edges = select_links(links,clocks,t)
            cases = []
            for sphere in (s for s in spheres['faelle'] if s['praeparation']==prep):
                z,r = map(F,(sphere['zentrum_z'],sphere['radius_bei_halb']))
                for point,(lo,hi),inside in zip(coords,clocks,positive,strict=True):
                    d2=sum((x-c)**2 for x,c in zip(point,(0,0,z)))
                    rmin,rmax=r-(hi-F(1,2))/8,r-(lo-F(1,2))/8
                    assert rmin>0
                    assert d2<rmin*rmin if inside else d2>rmax*rmax
                values = [sample_side(coords,clocks,e,t,z,r) for e in edges]
                bits = [b for b,m in values]
                cases.append({'center_z':str(z),'half_radius':str(r),'bits':bits,
                              'negative_X_probability':str(F(sum(bits),len(bits))),
                              'dephased_probability':'1/2',
                              'min_abs_squared_margin':str(min(m for b,m in values))})
            different = [e for e,a,b in zip(edges,cases[0]['bits'],cases[1]['bits'],strict=True) if a!=b]
            baseline = [(positive[i],positive[j]) for i,j in edges]
            rows.append({'preparation':prep,'clock':str(t),'links':edges,'spheres':cases,
                         'mixed_endpoint_count':sum(a!=b for a,b in baseline),
                         'different_bits':different})
    return {'n_relations':len(relation),'n_links':len(links),'rows':rows,
            'scope':'kinematic flat interpolation with supplied local material-side response',
            'physical_pilot_radii':{'count':8,'status':'NOT_RUN'},'physical_P3':{'count':60,'status':'NOT_RUN'}}

if __name__ == '__main__':
    print(json.dumps(main(),indent=2,ensure_ascii=False))

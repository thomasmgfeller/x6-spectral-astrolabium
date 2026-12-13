"""Unabhängige Intervallrechnung für Uhrzellen, Kontrollbits und eingefügte Sonde."""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ZERO=(F(0),F(0))

def wrap(x):
    return (x,x)

def add(a,b):
    return (a[0]+b[0],a[1]+b[1])

def sub(a,b):
    return (a[0]-b[1],a[1]-b[0])

def mul(a,b):
    v=[x*y for x,y in product(a,b)]
    return (min(v),max(v))

def sq(a):
    v=[x*x for x in a]
    return (0 if a[0]<=0<=a[1] else min(v),max(v))

def plus(seq):
    v=ZERO
    for term in seq:
        v=add(v,term)
    return v

def sign(v):
    return 1 if v[0]>0 else -1 if v[1]<0 else 0

def ranges(values):
    return [tuple(map(F,ab)) for ab in values]

def read(name):
    return json.loads((HERE/'eingaben'/name).read_bytes())

def trajectory(i,j,coords,clocks,t):
    # Im Innern: Anteil steigt in t und fällt in beiden Enduhren.
    a,b=clocks[i],clocks[j]
    assert a[1]<t[0]<=t[1]<b[0]
    u=((t[0]-a[1])/(b[1]-a[1]),(t[1]-a[0])/(b[0]-a[0]))
    return [add(wrap(x),mul(u,wrap(y-x))) for x,y in zip(coords[i],coords[j])]

def intervals(u,clocks,empty,positive):
    a=tuple(max(clocks[i][k] for i in empty) for k in (0,1))
    b=tuple(min(clocks[j][k] for j in positive) for k in (0,1))
    assert a[1]<b[0] and 0<=u[0]<=u[1]<=1
    return tuple((1-u[k])*a[k]+u[k]*b[k] for k in (0,1))

def records(t,edges,coords,clocks,spheres):
    bits=[{},{}]
    for e in edges:
        i,j=e
        if clocks[j][1]<=t[0] or clocks[i][0]>=t[1]:
            continue
        if clocks[i][1]>=t[0] or t[1]>=clocks[j][0]:
            return None
        pos=trajectory(i,j,coords,clocks,t)
        for dest,(z,r) in zip(bits,spheres):
            dist=plus(sq(sub(x,wrap(c))) for x,c in zip(pos,(0,0,z)))
            radius=sub(wrap(r),mul(wrap(F(1,8)),sub(t,wrap(F(1,2)))))
            assert radius[0]>0
            side=sign(sub(dist,sq(radius)))
            if not side: return None
            dest[e]=int(side>0)
    assert bits[0] and bits[0].keys()==bits[1].keys()
    rates=[F(sum(s.values()),len(s)) for s in bits]
    differing=[e for e in bits[0] if bits[0][e]!=bits[1][e]]
    return {'straddling_links':len(bits[0]),'outside':[sum(s.values()) for s in bits],
            'p_minus':list(map(str,rates)),'different_links':differing,'different_rates':rates[0]!=rates[1]}

def field_check(edge,t,coords,clocks,raw_clocks,weights,relation):
    point=trajectory(*edge,coords,clocks,t)
    future=[]
    past=[]
    for n,(v,tm) in enumerate(zip(coords,clocks)):
        dt=sub(tm,t)
        spatial=plus(sq(sub(x,wrap(c))) for x,c in zip(point,v))
        sigma=sub(sq(dt),spatial)
        if sign(sigma)<0: continue
        if sign(sigma)==0 or sign(dt)==0:
            return {'edge':edge,'status':'UNRESOLVED_CAUSAL_CLASS','event':n}
        (future if sign(dt)>0 else past).append(n)
    assert edge[0] in past and edge[1] in future
    assert all((i,j) in relation for i in past for j in future)
    y=add(raw_clocks[3],mul(t,sub(raw_clocks[7],raw_clocks[3])))
    g=ZERO
    for j in future:
        middle=sum((k,j) in relation for k in future)
        k=(1,-9,16,-8,0)[min(4,middle)]
        g=add(g,mul(wrap(k),mul(weights[j],sub(raw_clocks[j],y))))
    return {'edge':edge,'future':future,'past':past,'G22':list(map(str,g)),
            'status':'EXCLUDED_EMPTY_FIXED_FIELDS' if sign(g) else 'UNRESOLVED_CLOCK_EQUATION'}

def main():
    pair=read('Vergleichspaar.json')
    coords=[tuple(map(F,p)) for p in read('Ortskoordinaten.json')]
    relation=set(map(tuple,pair['relation']))
    # Boolean matrix square finds exactly those strict relations with an intermediate event.
    through={(i,j) for i,k in relation for h,j in relation if h==k}
    edges=sorted(relation-through)
    assert len(edges)==32
    out={}
    for prep in ('heavy','light'):
        f=pair[prep]
        clocks=ranges(f['normalized_clocks'])
        raw=ranges(f['clock_box'])
        weights=ranges(f['weight_box'])
        spheres=[(F(x['zentrum_z']),F(x['radius_bei_halb'])) for x in read('Kugelzeuge.json')['faelle'] if x['praeparation']==prep]
        def time(u):
            return intervals(u,clocks,f['zero_in_window'],f['positive_in_window'])
        def calc(t):
            return records(t,edges,coords,clocks,spheres)
        def tested(t):
            row=calc(t)
            return {'time_box':list(map(str,t)),'reading':row,'field_checks':[
                field_check(e,t,coords,clocks,raw,weights,relation) for e in row['different_links']
            ] if row else []}
        points={str(u):tested(time(wrap(u))) for u in (F(1,4),F(1,2),F(3,4))}
        cells=[calc(time((F(i,64),F(i+1,64)))) for i in range(64)]
        absolute={str(F(n,64)):tested(wrap(F(n,64))) for n in range(30,35)}
        out[prep]={'points':points,'cells':cells,'absolute':absolute}
    both=[i for i in range(64) if all(out[p]['cells'][i] and out[p]['cells'][i]['different_rates'] for p in out)]
    return {'cells_denominator':64,'common_separating_cells':both,'preparations':out}

if __name__=='__main__':
    print(json.dumps(main(),indent=2,ensure_ascii=False))

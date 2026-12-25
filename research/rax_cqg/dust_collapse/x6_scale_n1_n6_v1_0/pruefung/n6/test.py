# SPDX-License-Identifier: Apache-2.0
"""N6. Exakter Transfer und Gegenprobe ohne Zugriff des Prädiktors auf Zielradien."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import runpy

base = Path(__file__).resolve().parent
assert __debug__
def read(name, key):
    data = (base/name).read_bytes()
    assert sha256(data).hexdigest() == key
    return data

seed = sha256(read("Plan.md","3edacd839758d341d726b2e9693eda7c955811e5b76171d3604c22547b6d23f9")).digest()
read('praeparieren.py','0e02439df58bb0ae9ef1825acc4a14c461954d839fbe058c5a16fb4253e48a00')
history = runpy.run_path(str(base/'praeparieren.py'))['history']
opening = json.loads(read('Oeffnung.json','708f9e21dc483fe18467142f7fb624fdd3290e6f987ac45bae424ed32bf7ecb4'))
seal = json.loads(read('Eichsiegel.json',opening['calibration_sha256']))
fingerprints = {
    'Vakuum': ('cd23b134bbcca62db6fdd8475ecd849c5ee02ccbe600ba976a1ce21c5aa21ed8',
               '0470a3a9221e3bcedefde046fc46ad74b04bd39c5db860820ae752f54de8aeec'),
    'Eichung': ('4239df297f9c7ce9990ca665ad874c92f5920942b96cfc0fcb7c5392b70580ce',
                '4a229887ab64c5d06f44cec963b6b0b2c4b4d2b762feb22ad50001592069742e'),
    'Transfer': ('3a541828e62e5a3e5c0f092da17ec9f417fed144947111f054776ae9c4ebfc35',
                 '6a9fee7e26ee682cc4e9b2248a25df8a81139ec81340fa7653bfb7e7c1978c4e')}
def quotient(a,b):
    return a[0]/b[1], a[1]/b[0]

def charge(h):
    charges = [s['charge_ticks'] for s in h['material_cells']]
    n = h['shells']
    assert len(charges)==n and all(x[0]>=0 for x in charges)
    a = sum(x[0] for x in charges)
    tick = Q(h['charge_tick'])
    return tick*a, tick*(a+n)

def exterior(h):
    d = Q(h['radius_tick'])
    t = Q(h['proper_tick'])
    events = {e['id']:e for e in h['events']}
    bounds = []
    for station in h['vacuum_probes']:
        data = [events[i] for i in station['events']]
        assert [e['tick'] for e in data]==[3,4,5]
        a,b,c = [e['radius_tick'] for e in data]
        assert a>=b>=c and c*d>10
        x = 2*b-a-c
        bounds.append((max(0,x-2)*d*(c*d/t)**2,(x+2)*d*((a+1)*d/t)**2))
    assert len(bounds)==2
    lo,hi = max(a for a,b in bounds),min(b for a,b in bounds)
    assert lo<=hi
    return lo,hi

def radius(m,t):
    # R³ = 1000 + (9/2)t²m − 3t sqrt(2000 m). Strictly before collapse.
    h = Q(9,2)*t*t*m
    assert 0 < h < 1000
    def inside(r):
        z = 1000+h-r**3
        return z>=0 and z*z>=4000*h
    a,b = Q(0),Q(10)
    for _ in range(43):
        mid = (a+b)/2
        if inside(mid):
            a = mid
        else:
            b = mid
    assert inside(a) and not inside(b)
    return a,b

def predict(q,gain,tick):
    m = (q[0]*gain[0],q[1]*gain[1])
    return m,[(radius(m[1],k*tick)[0],radius(m[0],k*tick)[1]) for k in range(1,9)]

def green(h):
    # Bitset closure, interval counts, one forward substitution per unit source.
    order = sorted((e['tick'],e['id']) for e in h['events'])
    ids = [x for _,x in order]
    ix = {x:i for i,x in enumerate(ids)}
    count = len(ids)
    past = [0]*count
    forward = [0]*count
    for x,y in sorted(h['causal_edges'],key=lambda xy:ix[xy[1]]):
        i,j=ix[x],ix[y]
        assert i<j
        past[j] |= past[i] | (1<<i)
    for j,mask in enumerate(past):
        for i in range(j):
            if mask>>i&1:
                forward[i] |= 1<<j
    cols = [[] for _ in ids]
    for j,mask in enumerate(past):
        for i in range(j):
            if mask>>i&1:
                k = (forward[i]&mask).bit_count()
                if k<4:
                    cols[i].append((j,(1,-9,16,-8)[k]))
    entries = []
    for src in range(count):
        v = [0]*count
        v[src]=1
        for i in range(src,count):
            if v[i]:
                entries.append((ids[src],ids[i],str(v[i])))
                for j,c in cols[i]:
                    v[j]+=v[i]*c
    key = sha256(json.dumps(sorted(entries,key=lambda e:(e[1],e[0])),separators=(',',':')).encode()).hexdigest()
    assert key == {16:'3f000338584e7fabcfc9b443e5eaf6fb197e3c25fcce92035d7fdf64c36d12f4',
                   32:'71f5e1f952acccaf6e351ebac787791263885f245a0c60284107bea62fd3e653'}[h['shells']]
    return order, past, entries, h['vacuum_probes'],h['proper_tick']

def fmt(value):
    return f'{float(value):.10f}'
def pair(p):
    return ' '.join(map(fmt,p))
def gap(hi_small,lo_large):
    assert 0<hi_small<lo_large
    return (lo_large-hi_small)/(lo_large+hi_small)
def profile(u,v):
    return 3+Q(u,65536), Q(1,4)+Q(v,262144)

gain = quotient(exterior(history(16,Q(1),Q(0))),charge(history(16,Q(1),Q(0))))
assert gain==tuple(map(Q,seal['gain']))
print('K',pair(gain))
profiles = {'Eichung':(Q(1),Q(0)), 'Vakuum':(Q(0),Q(0)), 'Transfer':profile(opening['U'],opening['V'])}
for i in range(3):
    u,v = [int.from_bytes(seed[k:k+2],'big') for k in (4*i,4*i+2)]
    profiles[f'Neu{i+1}'] = profile(u,v)
assert len(set(profiles.values()))==6
for n in (16,32):
    certs = {}
    widths = []
    static = []
    for name,(A,b) in profiles.items():
        h = history(n,A,b)
        q = charge(h)
        if name!='Vakuum':
            m,preds = predict(q,gain,Q(h['proper_tick']))
        assert all(len(cell["charge_ticks"])==8 and len(set(cell["charge_ticks"]))==1
                   for cell in h["material_cells"])
        # State-level comparisons and geometric channels only after prediction.
        sha = sha256((json.dumps(h,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()).hexdigest()
        if name in fingerprints:
            assert sha==fingerprints[name][n//16-1]
        if name=='Eichung':
            reference = green(h)
        else:
            assert green(h)==reference
        ref = exterior(h)
        if name=='Vakuum':
            assert q[0]==ref[0]==0 and max(gain[1]*q[1],ref[1]) < Q(1,10**4)
            continue
        ratio = quotient(m,ref)
        assert Q(98,100)<=ratio[0]<=ratio[1]<=Q(102,100)
        events = {e['id']:e for e in h['events']}
        boundary = [events[x] for x in h['outer_material_boundary']]
        assert [(e['track'],e['tick']) for e in boundary]==[(n,k) for k in range(9)]
        d = Q(h['radius_tick'])
        assert boundary[0]['radius_tick']*d==10
        for event,(lo,hi) in zip(boundary[1:],preds,strict=True):
            target = d*event['radius_tick']
            static.append((10-target)/target)
            assert lo<=target<target+d<=hi<10
            rel = (hi-lo)/(10-hi)
            assert rel < Q(1,100)
            if name!='Eichung':
                widths.append(rel)
        certs[name] = ref,(target,target+d)
        print(n,name,'A,b',A,b,'M(Q)',pair(m),'M(ref)',pair(ref),'ratio',pair(ratio),'R(1)',pair(preds[-1]),'state',sha)
    (ma,ra),(mb,rb) = certs['Eichung'],certs['Transfer']
    eps = gap(ma[1],mb[0]),gap(rb[1],ra[0]),gap(10-ra[0],10-rb[1])
    assert eps[0]>Q(2,100)
    print(n,"R=10 worst upper bound",fmt(max(static)),"within isolated 5% band",max(static)<=Q(1,20))
    print(n,'G entries per comparison',len(reference[0])**2,'max relative width',fmt(max(widths)),'transfer radii',len(widths))
    print(n,'relative error lower bounds M,R(1),10-R(1)',*(fmt(x) for x in eps))
print('PASS N6 | classical controls and restricted exclusion | native P3 HOLD')

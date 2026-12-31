"""SW54. Independent single-lead falsification screen. Units ps and mV."""
from functools import lru_cache
from math import exp, log, floor
from collections import Counter
import json

U, T, R = 2000000/4022, 1000000/4022, 50
NOM = ((250,)*5, 0)
PROFILES = (NOM, ((225,275,225,275,225),1), ((275,225,275,225,275),-1),
            ((225,)*5,-1), ((275,)*5,1))


def union(starts):
    out = []
    for s in starts:
        if out and out[-1][1] >= s:
            s0, _ = out.pop()
            out.append((s0, s+3000))
        else:
            out.append((s, s+3000))
    return out


@lru_cache(32768)
def step(t):
    if t <= 0:
        return 0.
    return U*(1-(T*exp(-t/T)-R*exp(-t/R))/(T-R))


def high(parts, q):
    last, peak = 0, 0
    out = []
    for s, e in parts:
        base = peak*exp((last-s)/T)
        peak = U-(U-base)*exp((s-e)/T)
        if base < q:
            up = s + T*log((U-base)/(U-q))
        else:
            up, _ = out.pop()
        last = e
        out.append((up, e + T*log(peak/q)))
    return out


def timestamp(edges, lock, error):
    out, ready = [], 0
    for t, _ in edges:
        if t >= ready:
            out.append(1000*floor((t+error+500)/1000))
            ready = t+lock
    return out


def counter(edges):
    prev, ready, n = -1000, 0, 0
    for t, end in edges:
        if t >= ready and t-prev >= 250:
            n += 1
            ready = t+2000
        prev = end
    return n


def pairs(edges, sign):
    accepted = []
    for up, down in edges:
        assert down-up >= 300
        if accepted and up-accepted[-1][1] < 500:
            up, _ = accepted.pop()
        accepted.append((up, down))
    return [[100*floor((u+50*sign+50)/100), 100*floor((v-50*sign+50)/100)]
            for u,v in accepted]


def capture(parts, profile=NOM):
    qs, sign = profile
    h,w,z1,z2,b = (high(parts,q) for q in qs)
    codes = []
    # Same quiet extension for all members of a substitution test.
    for at in range(250, 200000 if parts[-1][1] > 40000 else 40000, 500):
        t = at + 20*sign
        y = sum(step(t-s)-step(t-e) for s,e in parts)
        codes.append(max(0,min(63,floor((y+5*sign+5)/10))))
    return dict(H=timestamp(h,8000,500*sign), W=timestamp(w,9000,-500*sign),
                Z1=counter(z1), Z2=counter(z2), B=pairs(b,sign), A=codes)


def inspect_a(codes):
    runs = []
    deadline, dip, alarm, prev = -1, False, False, False
    for i,c in enumerate(codes):
        if c >= 40:
            if not prev:
                runs.append([250+i*500,0])
            runs[-1][1] += 1
            if i > deadline:
                deadline, dip = i+18, False
            elif dip:
                alarm = True
        elif c <= 35 and i <= deadline:
            dip = True
        prev = c >= 40
    return runs, alarm


def screen(raw, start, drop=None, decoded=None):
    """Necessary conditions only. Missing constraints deliberately favour release."""
    clocks = [raw[k] for k in ('H','W') if k != drop]
    slots = [m//10000 for m in clocks[0]]
    n = len(slots)
    for marks in clocks:
        if start:
            if len(marks) != 1 or not 4000 <= marks[0] <= 6000:
                return None
        elif ([m//10000 for m in marks] != slots or len(set(slots)) != n
              or any(not 2000 <= m%10000 <= 8000 for m in marks)):
            return None
    for k in ('Z1','Z2'):
        if k != drop and raw[k] != n:
            return None
    if drop != 'A':
        runs, alarm = decoded or inspect_a(raw["A"])
        if alarm or len(runs) != n or any(not 4 <= l <= 7 for _,l in runs):
            return None
        if any(abs(t-m)>2500 for clock in clocks for (t,_),m in zip(runs,clock)):
            return None
    if drop != 'B':
        p = raw['B']
        if len(p) != n or any(not 2500 <= y-x <= 3500 for x,y in p):
            return None
        if any(abs(x-m)>1500 for clock in clocks for (x,_),m in zip(p,clock)):
            return None
    return slots


def vectors():
    for s in range(4000,4500,40):
        for d in (0,1100,2999,3000,3001,3150,3169,3170,3171,3175,3180,3200,
                  3250,3300,3500,3600,3700,3900,4200,6000,7999,8001,8999,9001):
            yield [s,s+d] if d else [s]
        for ds in ((2999,5998,8001),(3150,6350),(3200,9600),(3171,6342,9513)):
            yield [s]+[s+d for d in ds]
    yield [4500,7750]
    yield [4250,7450]
    for boundary in (2000,8000,10000,80000):
        for dt in (-1000,-500,-200,-175,-174,-173,-172,-150,0,500,1000):
            yield [boundary+dt]
            yield [boundary+dt,boundary+dt+3200]
    for s in (72000,74000,77000,78000,79000):
        for d in (3150,3200,6000,7999,8001,8999,9001,10000):
            yield [s,s+d]


def search():
    stats, passed, suspect = Counter(), Counter(), []
    for starts in vectors():
        parts = union(starts)
        truth = [u for u,_ in high(parts,250)]
        for spec in PROFILES:
            raw = capture(parts,spec)
            decoded = inspect_a(raw["A"])
            for start in ([True,False] if starts[0]<10000 else [False]):
                kind = 'START' if start else 'data'
                stats[kind] += 1
                for mask in ('none',*raw):
                    prediction = screen(raw,start,mask,decoded)
                    if prediction is None:
                        continue
                    passed[mask] += 1
                    ok = (len(truth)==1 and 2000<=truth[0]<8000 if start
                          else [int(t//10000) for t in truth]==prediction)
                    if not ok:
                        suspect.append([starts,spec,kind,mask,prediction,truth])
    return dict(cases=stats,survive=passed,suspect=suspect)


def replace(s):
    single = capture(union([s]))
    double = capture(union([s,s+3200]))
    runs, alarm = inspect_a(double['A'])
    out = {}
    for mask in ('','A','B','AB'):
        altered = {k:single[k] if k in mask else v for k,v in double.items()}
        out[mask or 'none'] = screen(altered,True) is not None
    assert screen(single,True) == [0]
    assert out == dict(none=False,A=False,B=False,AB=True)
    return dict(double_survives=out, double_A_runs=runs, alarm=alarm,
                records={k:v for k,v in double.items() if k!='A'})


def collision(d):
    parts = union([4000,4000+d])
    raw = capture(parts)
    return dict(delta_ps=d, rises_ps=[round(u,3) for u,_ in high(parts,250)],
                B_ps=raw['B'], survives=screen(raw,True) is not None)


if __name__ == '__main__':
    a,b = collision(3170),collision(3175)
    assert a['B_ps']==b['B_ps'] and len(a['rises_ps'])==1 and len(b['rises_ps'])==2
    assert not a['survives'] and not b['survives']
    print(json.dumps(dict(scan=search(),same_B=[a,b],replacement_4250_ps=replace(4250)),
                     sort_keys=True,indent=2))

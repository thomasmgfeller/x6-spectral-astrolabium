"""SW184. Independent local quadrature, load corners and clock grids. Python 3.12."""
from itertools import product
from math import exp, floor, fsum, log
import json

# Each lobe: position (ps), half duration (ps), magnitude (hub), polynomial power
CENTER = ((0., .10, .53, 1),)
PULSES = {
    "SW155": ((0., .09375, .75, 1),),
    "SW155_short": ((0., .0000015, .75, 1),),
    "smooth155": ((0., .1, .75, 3),),
    "small": ((0., .06, .52, 1),),
    "smooth": ((0., .06, .52, 3),),
    "narrow": ((0., .000001, .52, 3),),
    "central": CENTER,
    "triple": CENTER + ((-.37, .08, .33125, 1), (.37, .08, .33125, 1))
}


def measure(lobes, tau, cut, steps):
    """Direct quadrature on constant plateaux. Input polarity 0 -> 1."""
    def v(t):
        for x, width, height, power in lobes:
            r = abs((t-x)/width)
            if r < 1:
                return height*(1-r if power == 1 else (1-r*r)**3)
        return 0.

    knots = {cut-4, cut, cut+4}
    for x, d, _, _ in lobes:
        for u in (x-d, x, x+d):
            knots.update([u, u+tau])
    times = sorted(knots)
    parts = [[], [], [], []]
    peak = 0.
    for a, b in zip(times, times[1:]):
        dt = (b-a)/steps
        offset = 2 if a >= cut else 0
        if all(b <= x-d or a >= x+d+tau for x, d, _, _ in lobes):
            continue
        for k in range(steps):
            t = a + (k+.5)*dt
            rate = (v(t)-v(t-tau))/tau
            peak = max(peak, abs(rate))
            parts[offset+(rate < 0)].append(max(0., abs(rate)-.001)*dt)
    assert peak < 5
    return tuple(map(fsum, parts))


def codes(values, error=0):
    return [floor(100*max(0, x+error)+.5) for x in values]


def all_codes(w, error=0):
    full = (w[0]+w[2], w[1]+w[3])
    assert max(full) < 2
    return codes(full, error)+codes(w, error)


def checks():
    results = {}
    for name, shape in PULSES.items():
        ideal = fsum(h for _, _, h, _ in shape)
        ranges = []
        differences = []
        for tau, split in product((.18, .20, .22), (-.02, 0., .02)):
            w = measure(shape, tau, split, 1024)
            coarse = measure(shape, tau, split, 256)
            differences.extend(abs(x-y) for x, y in zip(w, coarse))
            if tau == .20 and split == 0.:
                nominal = w
            # Each sign channel is nonnegative and nondecreasing with its own error.
            for err in (-.002, 0., .002):
                for s in (w, (w[1], w[0], w[3], w[2])):
                    ranges.append(all_codes(s, err))
                    if name in ('SW155_short', 'narrow'):
                        assert max(all_codes(s, err)) == 0
        assert max(differences) < .00001
        if name != 'triple':
            # At tau=.20 the shifted copies do not overlap in their interiors.
            d, h, power = shape[0][1:]
            area = d*h*(1 if power == 1 else 32/35)
            for measured in (nominal[0]+nominal[2], nominal[1]+nominal[3]):
                assert area/.2 - .002*d - 1e-7 < measured < area/.2 + 1e-7
        results[name] = dict(ideal_each=ideal,
                             filtered_parts_23=[round(x, 8) for x in nominal],
                             codes_23=all_codes(nominal),
                             codes_26=all_codes((nominal[1], nominal[0], nominal[3], nominal[2])),
                             grid_samples=len(ranges), largest_grid_byte=max(map(max, ranges)),
                             delta_resolution_max=round(max(differences), 10))
    return results


def sweep(n, spacing, local):
    # Work in 10^-6 ps for phase and in ps for distance.
    length = 80000*n + 60000
    count = 0
    maxima = [0]*((length+spacing-1)//spacing)
    for t in range(750, length, 1000):
        segment, age = divmod(t, spacing)
        nearest = min(age, spacing-age, length-t)
        bound = min(t + 16000000, nearest + 22000000) + local*1000000
        maxima[segment] = max(maxima[segment], bound)
        count += bound > 50000000
    return dict(points=length//1000, marks=len(maxima)+1, violations=count,
                first_ps=maxima[0]/1e6, last_ps=maxima[-1]/1e6, max_ps=max(maxima)/1e6)


def loads():
    # Capacitances are in hundredths of fF. The coupling is already included.
    fields = [(0,10000),(1000,2000),(500,1000),(200,300),(200,300),(200,300),
              (10,25),(20,60),(5,15)]
    rows = []
    for cs in product(*fields):
        for r, ck, skew in product((20,30),(5,10),(-.01,.01)):
            cap = sum(cs)/100
            tau = cap*r/1000
            delta = sum(cs[-3:])*r*log(2)/100000 + skew
            rows.append((cap,tau,ck/sum(cs),delta,cs[-1]*r*log(2)/100000))
    keys = ['fF','tau_rc_ps','coupling','since_131_ps','since_171_load_ps']
    out = {k:[round(min(v),11),round(max(v),11)] for k,v in zip(keys, zip(*rows))}
    out['corners'] = len(rows)
    out['step_bound_ps'] = round(49.95+max(abs(x[3]) for x in rows),11)
    out['gap_2_891_before_after'] = [round(exp(-2.891/t),10) for t in (4.17,4.2)]
    assert out['gap_2_891_before_after'][0] < .5 < out['gap_2_891_before_after'][1]
    return out


def main():
    assert __debug__
    grid = dict(short=sweep(1,32000000,12), full=sweep(36000,32000000,12),
                old=sweep(36000,40000000,9))
    assert [r['violations'] for r in grid.values()] == [0,0,142000]
    assert grid['full']['max_ps']==49.99975
    # Causal ramp ending at L. v(L)=1 but its trailing .20 ps average is .975.
    reference = fsum(.95+.05*(i+.5)/1000 for i in range(1000))/1000
    assert abs(1-reference)>.02
    result = dict(charge=checks(), clock=grid, loads=loads(),
                  reference_ramp_mean=round(reference,6))
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__=='__main__':
    main()

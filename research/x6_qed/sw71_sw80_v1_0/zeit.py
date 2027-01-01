"""SW72. Time coordinates in ps, phase errors in as (1 ppm = 1 as/ps)."""
import json

PS = 10**6
STEP = 40 * PS
END = 2_880 * PS
WAIT = 2 * PS
N = 36_000


def duration(n):
    if type(n) != int or not 1 <= n <= N:
        raise ValueError(n)
    return 80_000*n + 60_000


def marks(n):
    stop = duration(n)
    return [*range(0, stop, STEP), stop]


def phase_as(t):
    # All sampling and reference instants are multiples of 5 ps.
    if t < STEP:
        return 16*PS + min(t//5, 6*PS)
    if t >= END:
        return 22*PS
    x = t % STEP
    return 22*PS + min(x, STEP-x)


def error_as(i):
    return phase_as(1000*i + 750) + (2 + 3 + 4)*PS


def reports(n=N):
    """Observation stream for the witness with r=4 ps and m=-2 ps."""
    return [(k, (phase_as(t)-6*PS)/PS, 0, 1000, False)
            for k, t in enumerate(marks(n))]


def accepted(rows, n=N):
    """Time veto at release barrier. No true phase input."""
    return len(rows) == len(marks(n)) and all(
        k == j and -16 <= value <= 16 and 0 <= latency <= WAIT
        and 950 <= power <= 1050 and reset is False
        for j, (k, value, latency, power, reset) in enumerate(rows))


def controls():
    rows = reports()
    assert accepted(rows)
    assert accepted([(i, -x, WAIT, 950, False) for i,x,*_ in rows])
    assert accepted([(i, 0, 0, 1050, False) for i in range(len(rows))])
    bad = dict(first=rows[1:], middle=rows[:4]+rows[5:], last=rows[:-1],
               extra=rows+[rows[-1]], swapped=rows[1::-1]+rows[2:])
    for label, field, value in [('index',0,5), ('positive',1,17),
                                ('negative',1,-17), ('late',2,WAIT+1),
                                ('low',3,949), ('high',3,1051), ('reset',4,True)]:
        row = list(rows[2])
        row[field] = value
        bad[label] = rows[:2]+[tuple(row)]+rows[3:]
    bad['free_1ppm'] = [(k,t/PS,0,1000,False) for k,t in enumerate(marks(N))]
    assert not any(accepted(v) for v in bad.values())
    # Both phases equal +100 ps, outside contract. Same readout as nominal.
    common = [(k,100-100,0,1000,False) for k in range(len(rows))]
    assert accepted(common)
    return sorted(bad)


def bounds():
    # For each interval intersect the two Lipschitz cones. Check
    # the continuous maximum and both nearest available sample points.
    # Also enumerate all real grid positions against the explicit witness.
    checkpoints = marks(N)
    groups = {}
    first_bad = peak_index = None
    peak = count = length = 0
    for j,(a,b) in enumerate(zip(checkpoints,checkpoints[1:])):
        left = (16 if j == 0 else 22)*PS
        right = 22*PS
        half = (a+b+right-left)//2
        def cone(t):
            return 9*PS + min(left+t-a,right+b-t)
        k = (half-750)//1000
        upper = max(cone(i*1000+750) for i in (k,k+1))
        block_peak = failures = 0
        for i in range(a//1000,b//1000):
            e = error_as(i)
            assert e <= cone(1000*i+750) <= upper
            if e > 50*PS:
                failures += 1
                if first_bad is None:
                    first_bad = i
            if e > peak:
                peak, peak_index = e, i
            block_peak = max(block_peak,e)
            length += 1
        count += failures
        key = (b-a,cone(half),upper,block_peak,failures)
        groups[key] = groups.get(key,0) + 1
    assert (length,peak,peak_index,first_bad,count) == (
        2_880_060,50_999_750,59_999,59_000,142_000)
    return dict(marks=len(checkpoints),samples=length,over_50ps=count,
                first_peak_index=peak_index,peak_as=peak,first_bad_index=first_bad,
                intervals=[dict(repeats=v,width_ps=w,continuous_bound_as=c,
                                grid_bound_as=g,witness_max_as=p,over_50ps_each=f)
                           for (w,c,g,p,f),v in groups.items()])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without optimisation')
    print(json.dumps(dict(result=bounds(),alarms_rejected=controls(),
                          outside_common_100ps='time monitor accepts',
                          drift_1ppm_as=[80_000*N,duration(N)],
                          deadline_ps=duration(N)+WAIT,
                          witness_readings_ps=[r[1] for r in reports()]),
                     indent=2,sort_keys=True))

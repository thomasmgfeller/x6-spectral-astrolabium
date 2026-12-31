"""SW34. Independent two-pulse search at the loaded node, in ns and mV."""
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
from functools import lru_cache
import json


@lru_cache(None)
def crossings(sep, threshold):
    # Two 3 ns rectangular drives from rest. sep=None for the one-pulse control.
    # A falling crossing is only credited if the trajectory actually goes below.
    tau = D(8) / D('40.2')                # pF / mS
    end = D(20000) / D('40.2')           # mV
    q = D(threshold)
    first = -tau * (1 - q/end).ln()
    if sep is None or sep <= 3:
        return (first,), None
    peak = end * (1 - (-3/tau).exp())
    minimum = peak * ((3-sep)/tau).exp()
    if minimum >= q:
        return (first,), None
    down = 3 + tau * (peak/q).ln()
    second = sep + tau * ((end-minimum)/(end-q)).ln()
    return (first, second), second-down


def marks(edges, dead, shift):
    keep = [edges[0]]
    if len(edges) == 2 and edges[1]-edges[0] >= dead:
        keep.append(edges[1])
    return [int((t+shift).to_integral_value(rounding=ROUND_HALF_UP)) for t in keep]


def counter(edges, low):
    return 1 + int(len(edges) == 2 and low >= D('.25') and edges[1]-edges[0] >= 2)


def decision(raw, start):
    """Only the affected line. Other lines and protocol checks are held valid."""
    h, w, z1, z2 = raw
    return (len(h) == len(w) == z1 == z2
            and all(abs(i-j) <= 2 and i//10 == j//10 for i,j in zip(h,w))
            and (not start or (len(h) == 1 and 2 <= h[0] < 8 and 2 <= w[0] < 8)))


def ns(x):
    return None if x is None else format(x, '.9f')


def case(offset, gap, z=(225,275), start=True, errors=('0','0'), fault=False):
    off = D(offset)
    sep = D(gap) if gap is not None else None
    reference = [off+t for t in crossings(sep,250)[0]]
    # H and W independently use their nominal 250 mV comparator.
    branches = [marks([off+t for t in crossings(sep,250)[0]], dead, D(err))
                for dead, err in zip((8,9),errors)]
    samples = [crossings(sep,v) for v in z]
    raw = branches + [counter(es, low) for es,low in samples]
    if fault:
        assert raw[3] == 2
        raw[3] = 1   # stable undercount in Z2 before both snapshots
    return dict(source_ns=[offset] if sep is None else [offset,str(off+sep)],
                line='START' if start else 'data', errors_ns=errors, Z_mV=z,
                reference_ns=list(map(ns,reference)), Z_low_ns=[ns(x[1]) for x in samples],
                Z2_fault=fault, HWZ1Z2=raw, local_agreement=decision(raw,start))


def verify():
    pairs = {}
    for label,off,start in [('start','4.5',True),('port','22.5',False),
                            ('tick_disturbance','28.5',False),('id_disturbance','78.5',False)]:
        pair = case(off,'3.24',start=start)
        one = case(off,None,start=start)
        assert pair['HWZ1Z2'] == one['HWZ1Z2'] and pair['local_agreement']
        assert len(pair['reference_ns']) == 2 and len(one['reference_ns']) == 1
        pairs[label] = [one,pair]
    assert all(2 <= D(v) < 8 for v in pairs['start'][1]['reference_ns'])
    controls = {
        'overlap':case('4.5','2'),
        'six_ns':case('37','6',start=False),
        'skew':case('4.5','3.24',errors=('-.5','.5')),
        'detected':case('4.5','3.30'),
        'Z2_undercount':case('4.5','3.30',fault=True),
        'both_rearmed':case('4.5','3.34'),
        'no_dip_at_lower_Z_thresholds':case('4.5','3.15',z=(225,230)),
        'early_start':case('1.70',None),
        'in_window':case('2.05',None),
    }
    assert len(controls['overlap']['reference_ns']) == 1
    assert controls['six_ns']['HWZ1Z2'] == [[37],[37],2,2]
    assert controls['skew']['local_agreement']
    assert controls['detected']['HWZ1Z2'] == [[5],[5],1,2]
    assert not controls['detected']['local_agreement']
    assert controls['Z2_undercount']['local_agreement']
    assert controls['both_rearmed']['HWZ1Z2'] == [[5],[5],2,2]
    weak = controls['no_dip_at_lower_Z_thresholds']
    assert weak['Z_low_ns'] == [None,None] and len(weak['reference_ns']) == 2
    assert controls['early_start']['HWZ1Z2'] == controls['in_window']['HWZ1Z2']
    assert D(controls['early_start']['reference_ns'][0]) < 2
    grid = []
    for z in [(225,225),(250,250),(275,275),(225,275)]:
        silent = []
        for ps in range(3100,3381):
            row = case('4.5',str(D(ps)/1000),z=z)
            if len(row['reference_ns']) == 2 and row['local_agreement']:
                assert row['HWZ1Z2'] == [[5],[5],1,1]
                silent.append(ps)
        assert silent == list(range(min(silent),max(silent)+1))
        grid.append(dict(Z_mV=z,first_ps=min(silent),last_ps=max(silent),count=len(silent)))
    return dict(collision_pairs=pairs, controls=controls, start_scan_ps=[3100,3380,1],
                undetected_double_START=grid)


if __name__ == '__main__':
    with localcontext() as context:
        context.prec = 48
        print(json.dumps(verify(),sort_keys=True,indent=2))

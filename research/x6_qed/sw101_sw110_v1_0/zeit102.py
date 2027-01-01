"""Independent timing and one-pole checks for SW102. No input from old scripts."""
from decimal import Decimal as D, getcontext
import json

getcontext().prec = 80
U = 1_000_000  # as per ps. At 1 ppm each ps adds at most one as.
END = 36_000*80_000+60_000  # ps


def grid(period_us, allowance_as, end=END):
    period = period_us*U
    marks = list(range(0, end, period))+[end]
    result = {}
    for reg, extra in allowance_as.items():
        result[reg] = dict(peak_as=0, over_50ps=0, first_peak_index=None)
    sampled = 0
    phase_maxima = []
    for left, right in zip(marks, marks[1:]):
        a = (16 if left == 0 else 22)*U
        b = 22*U
        duration = right-left
        summit = (duration+b-a)//2
        assert 2*summit == duration+b-a
        peak = 0
        for x in range(750, duration, 1000):
            # Explicit 1 ppm, then -1 ppm. Check against both elapsed times.
            p = a+summit-abs(x-summit)
            assert p == min(a+x, b+duration-x)
            if p > peak:
                peak = p
                where = sampled
            sampled += 1
        phase_maxima.append(peak)
        for reg, extra in allowance_as.items():
            row = result[reg]
            if peak+extra > row['peak_as']:
                row.update(peak_as=peak+extra, first_peak_index=where)
            # Strict open interval giving more than 50 ps, integer grid.
            threshold = 50*U-extra
            low = max(0, threshold-a+1)
            high = min(duration-1, b+duration-threshold-1)
            row['over_50ps'] += max(0, (high-750)//1000-(low-751)//1000)
    assert sampled*1000 == end
    return dict(marks=len(marks), samples=sampled, registers=result,
                phase_first_as=phase_maxima[0], phase_last_as=phase_maxima[-1],
                release_no_earlier_ps=end+2*U)


def display(x):
    return format(x, '.12f')


def load():
    # Time constants in ps. Frequencies in GHz.
    pi = D('3.14159265358979323846264338327950288419716939937510')
    ln2 = D(2).ln()
    tau_min = D(20)*10/1000
    tau_max = D(30)*120/1000
    tau_old = D(30)*100/1000
    assert (tau_max-tau_old)*ln2 < D('0.5')
    assert tau_old*ln2-1 < 2
    traces = {}
    for w in map(D, ('2.3', '3', '20', '40', '40.00005', '40.00006', '41', '200')):
        durations = {}
        for tau in (tau_old, tau_max):
            # Output is below half for this duration after an isolated low.
            width = max(D(0), w+tau*(1-(-w/tau).exp()).ln())
            durations[str(tau)] = display(width)
            assert (width >= 40) == (w >= 40+tau*(1+(-40/tau).exp()).ln())
        traces[str(w)] = durations
    limit = 40+tau_max*(1+(-40/tau_max).exp()).ln()
    assert D('40.00005') < limit < D('40.00006')
    assert tau_old*ln2 < D('2.3') < tau_max*ln2
    return dict(tau_ps=list(map(str,(tau_min, tau_max))),
                pole_GHz=[display(500/(pi*t)) for t in (tau_max,tau_min)],
                min_driver_ps_for_40ps_D_worst_tau=display(limit),
                half_step_minus_1_ps=[display(t*ln2-1) for t in (tau_min,tau_max)],
                max_added_step_ps=display((tau_max-tau_old)*ln2),
                D_duration_ps_by_drive_ps_then_tau_ps=traces)


def edges():
    # Probe and J timestamp share a 10 ps grid. Check both signs with 0.5 ps steps.
    offsets = {10*((h+10)//20) for h in range(-185, 186)}
    assert max(map(abs,offsets)) == 90
    # Short dip between J samples at index 26, J phase +16, P at nominal.
    widths = [d for d in range(1, 60)
              if d < 40 and 2*16 > d]
    assert widths == list(range(1,32))
    return dict(max_stamp_distance_ps=max(map(abs,offsets)),
                centered_low_ps_missed_at_J_plus16_strict=widths,
                min_sample_gap_as={k:1000*U-1000-2*t for k,t in
                                   [('P',11_500_000),('Q',11*U),('J',5*U)]},
                min_confirm_gap_ps=40, min_stamp_gap_ps=10*((20*U-40+10*U-1)//(10*U)),
                max_control_edges=2*(1+2_880_000//23))


def main():
    margins = dict(P=11_500_000, Q=11*U, J=5*U)
    old = grid(40,dict(P=9*U))
    current = grid(32,margins)
    short = grid(32,margins,140_000)
    assert old['registers']['P']==dict(peak_as=50_999_750, over_50ps=142_000,
                                     first_peak_index=59_999)
    for name, cost in margins.items():
        assert current['registers'][name]==dict(peak_as=37_999_750+cost,
                                               over_50ps=0,first_peak_index=47_999)
    print(json.dumps(dict(I=current,F=old,one_ID=short,load=load(),edges=edges()),
                     indent=2,sort_keys=True))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()

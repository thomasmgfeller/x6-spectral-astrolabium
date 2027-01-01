"""SW82. Independent time audit. Coordinates: ps. Errors: as, 1 ppm = 1 as/ps."""
import json

U = 1_000_000  # ps per microsecond, also as per ps
N = 36_000
WAIT = 2*U
STEP = 32*U
LIMIT = 50*U


def duration(n):
    if type(n) is not int or not 1 <= n <= N:
        raise ValueError(n)
    return 80_000*n + 60_000


def marks(n, step=STEP):
    end = duration(n)
    return [*range(0, end, step), end]


def reports(n=N):
    """Witness for the full series. Shorter series use a capped initial ramp."""
    return [(k, min(10+t/U, 16), 0, 1000, False)
            for k, t in enumerate(marks(n))]


def accepted(n, rows):
    """Terminal veto on observed reports only, after the SW71 wait barrier."""
    if not isinstance(rows, (list, tuple)) or len(rows) != len(marks(n)):
        return False
    for j, row in enumerate(rows):
        if not isinstance(row, (list, tuple)) or len(row) != 5:
            return False
        index, value, delay, supply, reset = row
        if not (type(index) is int and j == index
                and type(value) in (int, float) and -16 <= value <= 16
                and type(delay) in (int, float) and 0 <= delay <= WAIT
                and type(supply) in (int, float) and 950 <= supply <= 1050
                and reset is False):
            return False
    return True


def error_as(i, step=STEP, extra=2):
    """Admissible, reversing drift for N IDs and 32 or 40 us spacing only."""
    t = i*1000 + 750
    if not (0 <= t < duration(N) and step in (32*U, 40*U)):
        raise ValueError((i, step))
    j, x = divmod(t, step)
    width = min(step, duration(N)-j*step)
    # Turn exactly when it takes all remaining time to return to 22 ps.
    phase = (16 if j == 0 else 22)*U + x
    if phase > 22*U + width-x:
        phase = 22*U + width-x
    return phase + (9+extra)*U


def scan(step):
    """Propagate the actual discrete grid in each direction, no extremum search."""
    grid = marks(N, step)
    peak = -1
    counts = [0, 0]
    first = [None, None]
    segment_peaks = []
    for j, (a, b) in enumerate(zip(grid, grid[1:])):
        # Worst allowed absolute phase reaching a sample from the left.
        forward = []
        prev, phase = a, (16 if j == 0 else 22)*U
        for t in range(a+750, b, 1000):
            phase += t-prev
            forward.append(phase)
            prev = t
        prev, phase = b, 22*U
        local = -1
        for k in reversed(range(len(forward))):
            t = a+750+k*1000
            phase += prev-t
            prev = t
            bound = min(phase, forward[k]) + 9*U
            i = a//1000+k
            assert error_as(i, step, 2) == bound + 2*U
            local = max(local, bound)
            if bound > peak or (bound == peak and i < idx):
                peak, idx = bound, i
            for q in (0, 1):
                if bound+2*q*U > LIMIT:
                    counts[q] += 1
                    if first[q] is None or i < first[q]:
                        first[q] = i
        segment_peaks.append(local)
    assert len(set(segment_peaks[1:-1])) == 1
    return [dict(spacing_us=step//U, extra_ps=2*q, marks=len(grid),
                 samples=grid[-1]//1000, peak_as=peak+2*q*U, first_peak_index=idx,
                 first_bad_index=first[q], over_50ps=counts[q],
                 grid_peak_as_by_section=[segment_peaks[k]+2*q*U for k in (0,1,-1)],
                 full_inner_intervals=len(grid)-3) for q in (0, 1)]


def controls():
    rows = reports()
    assert accepted(N, rows)
    assert accepted(N, [(k, -x, WAIT, 950, False) for k, x, *_ in rows])
    assert accepted(N, [(k, x, 0, 1050, False) for k, x, *_ in rows])
    for n in (1, 74, 75, 76, 399, 400, 401, N-1, N):
        assert accepted(n, reports(n))
        assert marks(n)[-1] == duration(n)
        assert all(0 < b-a <= STEP for a,b in zip(marks(n), marks(n)[1:]))
        assert not accepted(n, reports(n)[:-1])
    bad = dict(start=rows[1:], middle=rows[:5]+rows[6:], end=rows[:-1],
               extra=rows+[rows[-1]], swap=rows[1::-1]+rows[2:],
               drift=[(k,t/U,0,1000,False) for k,t in enumerate(marks(N))])
    for key, pos, val in [('index',0,10), ('late',2,WAIT+1), ('early',2,-1),
                          ('small',1,-16.000001), ('large',1,16.000001),
                          ('low',3,949), ('high',3,1051), ('reset',4,True),
                          ('invalid',1,float('nan'))]:
        item = list(rows[1])
        item[pos] = val
        bad[key] = [rows[0], tuple(item), *rows[2:]]
    assert not any(accepted(N, seq) for seq in bad.values())
    # Common phase and reference shift outside the predeclared model.
    assert accepted(N, [(k, 100-100, 0, 1000, False) for k in range(len(rows))])
    return sorted(bad)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    data = scan(40*U) + scan(STEP)
    assert [d['peak_as'] for d in data] == [50999750,52999750,46999750,48999750]
    assert [d['over_50ps'] for d in data] == [142000,426000,0,0]
    assert data[0]['first_peak_index'] == 59999 and data[-1]['first_peak_index'] == 47999
    print(json.dumps(dict(grid=data, blocked=controls(), deadline_ps=duration(N)+WAIT,
                          outside_common_100ps='time monitor accepts',
                          min_spacing_as=1000*U-1000-22*U,
                          witness_readings_ps=[x for _,x,*_ in reports()]),
                     indent=2, sort_keys=True))

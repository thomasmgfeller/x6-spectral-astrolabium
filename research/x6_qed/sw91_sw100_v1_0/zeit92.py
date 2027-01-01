"""SW92. Integer grids, rational enclosures. All times in ps unless labelled as."""
from fractions import Fraction as F
from math import ceil, floor
import json

A = 10**6                         # attoseconds per picosecond
END = 36000*80000+60000
U, T = F(2000000, 4023), F(1100000, 4023)  # mV, ps


def log_enclose(x):
    assert 1 <= x <= 3
    z = (x-1)/(x+1)
    lower = 2*sum(z**i/i for i in range(1, 48, 2))
    return lower, lower + 2*z**49/(49*(1-z*z))


def upper_decay(t):
    # Truncate the *positive* exponential from below and invert.
    term = s = F(1)
    for j in range(1, 161):
        term *= t / T / j
        s += term
    return 1/s


def bracket(x, factor=T):
    low, high = log_enclose(x)
    return [floor(A*factor*low), ceil(A*factor*high)]


def analogue():
    u225 = bracket(U/(U-225))
    u275 = bracket(U/(U-275))
    dr = bracket((U-225)/(U-275))
    df = bracket(F(275,225))
    low_v = U*(1-upper_decay(3000))
    falling = [bracket(low_v/275)[0],bracket(U/225)[1]]
    pre = U*upper_decay(3400)
    earlier = bracket(U/(U-pre))[1]
    assert pre < F(2,1000) and earlier < 1200
    rising = [u225[0]-earlier,u275[1]]
    assert 161*A < min(*rising,*falling) and max(*rising,*falling) < 221*A
    # C/R share the starting voltage on the same slope.
    assert df[1] < dr[1] < 56*A
    sep = max(dr[1],df[1]) + (49+43)*A
    h = 10*((sep+5*A)//(10*A))
    assert h == 150
    r_out = [x-A for x in bracket(F(2),F(2))]
    assert 0 < min(r_out) and max(r_out) < A
    return dict(rise_delta_as=dr,fall_delta_as=df,rise_as=rising,fall_as=falling,
                precharge_upper_nV=ceil(pre*10**6),rise_advance_max_as=earlier,
                R_step_residual_as=r_out,uncertainty_before_rounding_as=sep,
                paired_edge_radius_ps=h,extra_window_ps=180-h,
                control_nearest_R_mark_min_ps=min(161+250,750-221)-48,
                confirmation_spacing_min_ps=100,stamp_spacing_min_ps=80)


def phase(t, period):
    # Exact upper envelope from the nearest regular mark, plus end constraints.
    assert 0 <= t <= END
    center = max(1,(t+period//2)//period)
    return min(16*A+t,22*A+abs(t-center*period),22*A+END-t)


def rnd(x):
    return 10*A*((x+5*A)//(10*A))


def grid(period_us):
    d = period_us*A
    count,rem = divmod(END,d)
    assert rem == 60000
    # Interior full periods have identical bounds and identical 10-ps residues.
    cases = [(0,d,1),(d,2*d,count-1),(count*d,END,1)]
    peak, over, first, all_samples = -1, 0, None, 0
    per_section = []
    for start,end,multiplicity in cases:
        best, r_unrounded, r_rounded, p_over = -1,-1,-1,0
        for s in range(start+750,end,1000):
            c = phase(s,d)+(9 if period_us == 40 else 11)*A
            if c>peak:
                first,peak = s//1000,c
            best = max(best,c)
            p_over += int(c>50*A)
            if period_us == 32:
                # A test edge at s would be confirmed at s+100. Actual edges
                # need not sit on this grid. This is a control, not a proof.
                r = phase(s+100,d)+5*A
                r_unrounded = max(r_unrounded,r)
                r_rounded = max(r_rounded,rnd(s*A+r)-s*A,s*A-rnd(s*A-r))
        over += p_over*multiplicity
        all_samples += (end-start)//1000*multiplicity
        row = dict(multiplicity=multiplicity,P_peak_as=best)
        if period_us == 32:
            row.update(R_test_peak_as=r_unrounded,R_test_rounded_as=r_rounded)
        per_section.append(row)
    assert all_samples==2880060
    return dict(sections=per_section,first_peak_index=first,peak_as=peak,
                over_50ps=over,samples=all_samples,marks=count+2)


def controls():
    # Nominal C sample 4.75 ns into ID 601. Independent signs are allowed.
    s = 48024750
    p = phase(s,32*A)
    # A single 3000 ps pulse from rest at offset 4632. Thresholds 225/275.
    c = [v-118*A for v in bracket(U/(U-225))]
    r = [v-118*A for v in bracket(U/(U-275))]
    assert p-9*A < c[0] < c[1] < p+9*A
    stamps = [rnd(v+phase(s+100+dt,32*A)+5*A) for v in r for dt in (102,103)]
    assert set(stamps)=={150*A}
    # R test edges at every 1 ps residue around maximum phase, both signs.
    around = []
    for t in range(48*A-10,48*A+11):
        for sign in (-1,1):
            mark = rnd((t-100)*A+sign*(phase(t,32*A)+5*A))
            around.append(abs(mark-(t-100)*A))
    assert max(around)==47*A
    assert [rnd(x*A)//A for x in (174,175,184,185)]==[170,180,180,190]
    return dict(edge_grid_peak_as=max(around),start_ps=4632,sample_from_guard_ps=s,
                C_edge_offset_as=c,R_edge_offset_as=r,P_offset_as=p+9*A,
                Q_offset_as=p-9*A,R_mark_offset_ps=stamps[0]//A)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    f,g = grid(40),grid(32)
    assert (f['first_peak_index'],f['peak_as'],f['over_50ps'])==(59999,50999750,142000)
    assert (g['first_peak_index'],g['peak_as'],g['over_50ps'])==(47999,48999750,0)
    out = dict(F=f,G_and_H=g,edges=analogue(),controls=controls(),
               continuous_ps=dict(phase=38,P=49,Q=49,R_unrounded=43,R_rounded=48),
               earliest_full_release_ps=END+2*A)
    print(json.dumps(out,indent=2,sort_keys=True))

"""Independent interval checks for H211. Time in fs unless noted."""
import json
from fractions import Fraction


def main():
    # The largest and smallest readings occur at the corners.
    read = [x + e for x in (-50, 50) for e in (-10, 10)]
    true = [y - e for y in (-60, 60) for e in (-10, 10)]
    assert max(map(abs, read)) == 60
    a = max(map(abs, true))
    assert a == 70 < 120
    cover = 500 - a
    assert cover > 160 + 20 and cover > 20
    # Independent local clock errors with no correlation guarantee.
    blind = dict(true_shift=130, reference_shift=130)
    assert blind['true_shift'] - blind['reference_shift'] == 0
    assert blind['true_shift'] > 120  # outside bounded error case
    # Worst-case schedule of the additional records
    margins = dict(ready=190000-64000-4020,
                   arrival_to_ack=340000-210000-64000,
                   ack_arrival_to_reset=590000-360000-64000,
                   recovery=900000-110000-610000-150000)
    assert min(margins.values()) == 30000
    # Held response of an ideal first-order circuit, half-time = 1000 fs.
    # Verify thresholds using integer times and monotonicity of exp.
    start, stop = -500, 500
    step = -1250
    assert 0 < start-step < -step
    uninterrupted_crossing = step+1000
    held_crossing = stop+1000-(start-step)
    assert uninterrupted_crossing < 0 < held_crossing
    gap_start, gap_end = -750, 750
    gap_drive = start-gap_start + gap_end-stop
    assert gap_drive < 1000 < gap_end-gap_start
    # At least 100 ps from regular transitions, at most one open
    # interval in the last 100 ps. Use conservative 1.24 ps duration.
    quiet = Fraction(100000-4240-1240, 1000)
    assert quiet > 94
    return {'max_good_read_error_from_target_fs': max(map(abs, read)),
            'max_accepted_actual_error_from_target_fs': a,
            'guaranteed_open_about_P_fs': [-cover,cover],
            'mean_union_fs': [-180,20],
            'conditional_common_mode_example_fs': blind,
            'additional_frame_reserves_fs': margins,
            'falling_half_crossings_fs': [uninterrupted_crossing, held_crossing],
            'gap_total_and_conducting_fs': [gap_end-gap_start, gap_drive],
            'quiet_half_lives_lower_bound': str(quiet)}


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))

"""SW124. Independent local RC and distinguishability checks, exact fractions."""
from fractions import Fraction as F
import json


def switches(rho, k, left, right):
    """X = 2 ** (time in ps relative to P). Check the continuous segments."""
    a = rho + left/2
    b = (left + right)/2
    h = k - rho + right/2
    regular = 2*(k-rho)
    assert 2*rho < a < left < b < right < k < h < regular
    # Continuity of v(X) at each driver transition, including recovery.
    assert 1-rho/k == (k-rho)/k
    assert 1-rho/a == left/(2*a)
    assert left/(2*b) == 1-right/(2*b)
    assert 1-right/(2*h) == (k-rho)/h
    # Exact 1/2 crossings on the monotone pieces, with the same final one.
    assert (a-rho)/left == 1-(b-a+rho)/right == F(1, 2)
    assert 2*(h-b+a-rho) == regular
    assert 2*(k-b+a-rho) < regular  # omitting the adjustment shifts the edge
    # t=0 gives X=1. P lies strictly between the additional crossings.
    actual = (a-rho) if 1 <= b else 1-(b-a+rho)
    assert actual < F(1, 2) < 1-rho


def inspect():
    # Endpoint tests of guard inequalities. rho=0 at rest. K is a lower bound.
    guard = F(2)**1400
    rc_cases = 0
    for start in range(1, 41):
        for end in range(1, 41):
            for rho in (F(0), 1/guard):
                switches(rho, guard, F(2)**(-start), F(2)**end)
                rc_cases += 1
    out = []
    for address, nominal in [(23, 0), (26, 1)]:
        # Local plateau. All E fields are determined by the actual rails.
        # The same selected code and its physical times are used on both paths.
        rails = ((105, nominal+1), (565, 0))
        ack = (425, address, rails[0][1])
        for phase in (-16, 0, 16):
            clean = (rails, ack, (phase, nominal), ())
            ties = hidden = seen_by_level = seen_by_edge_only = 0
            widths = []
            for a in range(1, 41):
                for b in range(1, 41):
                    if phase in (-a, b):
                        ties += 1
                        continue
                    candidate_at_p = (-a, 1-nominal) if a < 40 else None
                    level = int(-a < phase < b) ^ nominal
                    # 40 ps at the opposite level qualifies, including equality.
                    edges = ((40-a, 1-nominal), (40+b, nominal)) if a+b >= 40 else ()
                    observed = (rails, ack, (phase, level), edges)
                    if clean == observed:
                        hidden += 1
                        assert candidate_at_p is not None
                    elif level != nominal:
                        seen_by_level += 1
                    else:
                        seen_by_edge_only += 1
                    if a == b and clean == observed:
                        widths.append(2*a)
            assert hidden + ties + seen_by_level + seen_by_edge_only == 1600
            assert hidden == (sum(39-j for j in range(1, 16)) if phase else 0)
            assert widths == (list(range(2, 32, 2)) if phase else [])
            out.append(dict(address=address, phase_ps=phase, ties=ties,
                            hidden=hidden, level_differs=seen_by_level,
                            only_edge_differs=seen_by_edge_only,
                            centered_hidden_ps=widths))
    return dict(exact_rc_cases=rc_cases, local=out)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print(json.dumps(inspect(), sort_keys=True, indent=2))

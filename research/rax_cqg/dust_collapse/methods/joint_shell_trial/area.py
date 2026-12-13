"""One-width area interval on a synchronous, spatially flat homogeneous background.

Units c=1. rho has units length^-4, duration and radar_half have units of
length, kappa is an upper bound on |d log(a)/dT| in inverse length. Both
markers are comoving. A pulse returns immediately from the second marker;
both legs fit inside the counting window. The angular acceptance is constant
in radius and time and lies in [p_min,1]. Region selection is independent of
the count. These assumptions must be established by the caller.
"""
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from math import ceil, inf, isfinite, nextafter, sqrt
from numbers import Integral

from scipy.special import chdtri

# Strict decimal bounds on pi, in place of a rounded point value.
PI_LO = Decimal("3.14159265358979323846264338327950288419716939937510")
PI_HI = Decimal("3.14159265358979323846264338327950288419716939937511")


def _tail_certified(k, mean, upper_counts, probability):
    """Prove P_mean(X >= k) or P_mean(X <= k) <= probability.

    Normalize every Poisson probability by the mass at k. All ratios of
    consecutive masses are then rational. Bound the selected tail from above
    and the complementary central sum from below with directed rounding.
    """
    if mean <= 0:
        return upper_counts and k > 0
    if (upper_counts and mean >= k) or (not upper_counts and mean <= k):
        return False
    # Cover the mode and many standard deviations on both sides. The proof
    # of the upper envelope uses a geometric bound on the discarded terms;
    # the finite sum on the opposite side is already a lower bound.
    steps = ceil(abs(k - mean) + 12*sqrt(max(k, mean) + 1) + 12)
    with localcontext() as ctx:
        ctx.prec = 46
        mu = Decimal.from_float(mean)
        target = Decimal.from_float(probability)
        tail = term = Decimal(1)
        j = k
        ctx.rounding = ROUND_CEILING
        for _ in range(steps):
            if not upper_counts and j == 0:
                break
            ratio = mu/(j+1) if upper_counts else j/mu
            term *= ratio
            tail += term
            j += 1 if upper_counts else -1
        if upper_counts or j > 0:
            ratio = mu/(j+1) if upper_counts else j/mu
            ctx.rounding = ROUND_FLOOR
            denominator = 1 - ratio
            if denominator <= 0:
                return False
            ctx.rounding = ROUND_CEILING
            tail += term*ratio/denominator

        ctx.rounding = ROUND_FLOOR
        central = Decimal(0)
        term = Decimal(1)
        j = k
        for _ in range(steps):
            if upper_counts and j == 0:
                break
            ratio = j/mu if upper_counts else mu/(j+1)
            term *= ratio
            central += term
            j += -1 if upper_counts else 1
        right = target*central
        # tail*(1-target) <= target*central implies the desired tail bound.
        ctx.rounding = ROUND_CEILING
        left = (1-target)*tail
        return left <= right


def _garwood(count, alpha):
    """Numerically enclose the equal-tailed Poisson confidence interval."""
    tail = alpha / 2
    if tail == 0:
        raise ValueError("alpha is too small for a floating-point quantile")
    # chdtri is the inverse chi-square survival function.
    low = 0.0 if count == 0 else chdtri(2*count, 1-tail) / 2
    high = chdtri(2*(count+1), tail) / 2
    if not isfinite(low) or not isfinite(high):
        raise ValueError("Nonfinite Poisson quantile")
    slack = 1e-10 * sqrt(count+1)
    for _ in range(12):
        a = max(0.0, float(low - slack))
        b = float(high + slack)
        if ((a == 0 or _tail_certified(count, a, True, tail))
                and _tail_certified(count, b, False, tail)):
            return a, b
        slack *= 10
    raise ArithmeticError("Could not certify the Poisson endpoints")


def area_interval(count, rho, duration, radar_half, kappa, p_min=1.0, alpha=0.05):
    """Return an outward absolute area interval (low,high) at the window end.

    For deterministic inputs satisfying the module's hypotheses the coverage
    is at least 1-alpha, pointwise for one sample. The interval also encloses
    every allowed constant angular fraction. Multiple-comparison adjustment,
    random clock errors and identifying the material shell are separate tasks.
    """
    if isinstance(count, bool) or not isinstance(count, Integral) or count < 0:
        raise ValueError("count must be a nonnegative integer")
    values = tuple(map(float, (rho, duration, radar_half, kappa, p_min, alpha)))
    if not all(map(isfinite, values)):
        raise ValueError("measurement inputs must be finite")
    rho, duration, radar_half, kappa, p_min, alpha = values
    if not (rho > 0 and 0 < radar_half <= duration/2 and kappa >= 0
            and 0 < p_min <= 1 and 0 < alpha < 1):
        raise ValueError("invalid density, time window, return time, drift, acceptance or alpha")
    lo, hi = _garwood(int(count), alpha)
    density, D, echo, drift, p = map(Decimal.from_float, values[:5])
    with localcontext() as ctx:
        ctx.prec = 46
        ctx.rounding = ROUND_CEILING
        # Decimal.exp and Decimal.sqrt are correctly rounded (nearest);
        # next_plus or next_minus makes the enclosure explicit.
        b = (drift*D).exp().next_plus()
        h_hi = echo*b
        b3 = b*b*b
        h_hi_sq_over_12 = h_hi*h_hi/12
        lower_denom = 4*PI_HI*density*D*b3*h_hi
        upper_numer = Decimal.from_float(hi)*b3
        ctx.rounding = ROUND_FLOOR
        h_lo = echo/b
        h_lo_sq_over_12 = h_lo*h_lo/12
        upper_denom = 4*PI_LO*density*D*p*h_lo
        # V_obs/(4*pi*p*D*s*h*)=(R*-h*/2)^2 + h*^2/12 with
        # s=< (a/a*)^3 > in [b^-3,b^3] and h* in [h_lo,h_hi].
        q_lo = Decimal.from_float(lo)/lower_denom
        radicand_lo = max(Decimal(0), q_lo - h_hi_sq_over_12)
        r_lo = max(h_lo, h_lo/2 + max(Decimal(0), radicand_lo.sqrt().next_minus()))
        area_lo = 4*PI_LO*r_lo*r_lo
        ctx.rounding = ROUND_CEILING
        q_hi = upper_numer/upper_denom
        radicand_hi = max(Decimal(0), q_hi - h_lo_sq_over_12)
        r_hi = h_hi/2 + radicand_hi.sqrt().next_plus()
        area_hi = 4*PI_HI*r_hi*r_hi
        if area_lo > area_hi:
            raise ValueError("counts incompatible with a spherical strip at this confidence level")
        return max(0., nextafter(float(area_lo), -inf)), nextafter(float(area_hi), inf)

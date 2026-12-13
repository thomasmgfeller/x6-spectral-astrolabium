"""Numerical precision check for four Poisson rings on a static round sphere.

Only counts, physical widths and the calibrated exposure enter the interval.
Fixed widths, density, clock rate, full acceptance and the quadratic mean are
part of this reference experiment. These are not inputs certified for P3.
"""
import numpy as np
from scipy.stats import chi2


def area_interval(counts, widths, exposure):
    # On h/4, h/2, 3h/4, h these fixed GLS weights reproduce the quadratic intercept.
    weights = np.array([26, 12, -42, 19]) / 15
    cumulative_coeff = weights / (widths * exposure)
    coefficients = np.cumsum(cumulative_coeff[::-1])[::-1]
    # Garwood bounds for four disjoint Poisson means. Bonferroni gives >=95%
    # joint coverage for one repetition. Use a zero lower bound for count zero.
    tail = 0.05 / (2 * len(widths))
    low = np.zeros(counts.shape)
    active = counts > 0
    low[active] = chi2.ppf(tail, 2 * counts[active]) / 2
    high = chi2.isf(tail, 2 * (counts + 1)) / 2
    lower = np.minimum(low * coefficients, high * coefficients).sum(axis=1)
    upper = np.maximum(low * coefficients, high * coefficients).sum(axis=1)
    return lower, upper


def main():
    rng = np.random.Generator(np.random.PCG64(240312))
    radius, h, duration = 20.0, 1.0, 1.0
    widths = h * np.array([0.25, 0.5, 0.75, 1.0])
    area = 4 * np.pi * radius**2
    volumes = 4*np.pi * duration * (radius**2*widths - radius*widths**2 + widths**3/3)
    for planar_count in (1024, 16384, 262144):
        rho = planar_count / (area * duration * h)
        means = rho * np.diff(volumes, prepend=0)
        counts = rng.poisson(means, size=(256, 4))
        lo, hi = area_interval(counts, widths, rho * duration)
        covered = np.count_nonzero((lo <= area) & (area <= hi))
        within = np.count_nonzero((0.95*area <= lo) & (hi <= 1.05*area))
        print(f"mean planar count {planar_count:6}, 95% intervals covering target {covered}/256, "
              f"intervals wholly in +/-5% area band {within}/256")


if __name__ == "__main__":
    main()

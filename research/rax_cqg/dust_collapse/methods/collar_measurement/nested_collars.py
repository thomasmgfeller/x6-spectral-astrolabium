"""Exact finite control for the counting part of a dust-shell area measurement.

Run: python3 -B nested_collars.py (Python standard library).
One common Poisson sample, fixed full-angle nested collars, fixed exposure time,
independently known widths and intensity. No shell or radar event is reconstructed.
Widths t_i are expressed in units of outer width h. For the planar control the
variance unit is A/(rho * delta_T * h), or 1/mu0 for relative variance, where
mu0 = rho * A * delta_T * h. In the spherical control A is the true surface area.
"""
from fractions import Fraction as F
from math import ceil


WIDTHS = tuple(F(i, 4) for i in range(1, 5))


def expect_equal(found, expected, description):
    if found != expected:
        raise ArithmeticError(f"{description}: found {found}, expected {expected}")


def solve(matrix, rhs):
    """Solve a small nonsingular square rational system by row elimination."""
    n = len(rhs)
    rows = [list(map(F, row)) + [F(b)] for row, b in zip(matrix, rhs, strict=True)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        value = rows[col][col]
        rows[col] = [entry / value for entry in rows[col]]
        for i in range(n):
            if i != col:
                value = rows[i][col]
                rows[i] = [a - value*b for a, b in zip(rows[i], rows[col], strict=True)]
    return [row[-1] for row in rows]


def covariance(cumulative):
    # Cov(N_i,N_j) equals the mean count in the common inner collar.
    return [[cumulative(min(t, s)) / (t*s) for s in WIDTHS] for t in WIDTHS]


def variance(weights, matrix):
    return sum(w*v*matrix[i][j] for i, w in enumerate(weights)
               for j, v in enumerate(weights))


def minimum_variance_weights(degree, matrix):
    """Minimize w^T K w subject to exact recovery of a polynomial intercept."""
    n = len(WIDTHS)
    design = [[t**j for j in range(degree + 1)] for t in WIDTHS]
    equations = [list(matrix[i]) + design[i] for i in range(n)]
    for j in range(degree + 1):
        equations.append([row[j] for row in design] + [0]*(degree + 1))
    solution = solve(equations, [0]*n + [1] + [0]*degree)
    return solution[:n]


def noise_and_bias():
    planar = covariance(lambda t: t)
    richardson = [F(0), F(2), F(0), F(-1)]
    linear = minimum_variance_weights(1, planar)
    quadratic = minimum_variance_weights(2, planar)
    expect_equal(linear, [F(i, 5) for i in (2, 4, 6, -7)], "linear GLS weights")
    expect_equal(quadratic, [F(i, 15) for i in (26, 12, -42, 19)], "quadratic GLS weights")
    for label, weights, exact in (
        ("two-width Richardson", richardson, F(5)),
        ("four-width linear GLS", linear, F(21, 5)),
        ("four-width quadratic GLS", quadratic, F(509, 45)),
    ):
        factor = variance(weights, planar)
        expect_equal(factor, exact, label)
        print(f"{label}: variance factor {factor}")

    # Sphere of radius R on a flat static slice. With x=h/R, the cumulative
    # shell volume divided by A*h is t*(1-x*t+x^2*t^2/3).
    for x in (F(0), F(1, 20), F(1, 3)):
        def cumulative(t):
            return t*(1 - x*t + x*x*t*t/3)

        per_width = [cumulative(t)/t for t in WIDTHS]
        rich_bias = sum(w*q for w, q in zip(richardson, per_width)) - 1
        quad_bias = sum(w*q for w, q in zip(quadratic, per_width)) - 1
        expect_equal(rich_bias, -x*x/6, "spherical Richardson relative bias")
        expect_equal(quad_bias, 0, "spherical quadratic relative bias")
        spherical = covariance(cumulative)
        expect_equal(variance(richardson, spherical), 5-3*x+2*x*x/3,
                     "spherical Richardson variance")
        expect_equal(variance(quadratic, spherical), F(509, 45)-227*x/45+763*x*x/675,
                     "spherical quadratic variance")
        if x == F(1, 20):
            expect_equal(per_width[-1]-1, F(-59, 1200), "uncorrected relative bias")
            print(f"h/R={x}: relative area biases Q(h)={per_width[-1]-1}, "
                  f"Richardson={rich_bias}, quadratic={quad_bias}")

    # Chebyshev bound ONLY for an unbiased estimator under the planar
    # assumptions above. A sufficient count for a probability guarantee,
    # not a necessary count and not a P3 threshold.
    eps = F(5, 100)
    failure = F(5, 100)
    counts = ceil(variance(richardson, planar) / (failure * eps**2))
    expect_equal(counts, 40000, "conservative Chebyshev example")
    print(f"Planar Richardson: mu0 >= {counts} suffices by Chebyshev "
          "for relative counting error <= 5% with probability >= 95%.")


def evaluate(coefficients, x):
    return sum(coefficient*x**power for power, coefficient in enumerate(coefficients))


def finite_width_counterexample():
    # Construct G(u)=u*prod_i(1-u/t_i). G vanishes at zero and all measured
    # widths, whereas G'(0)=1. Widths and area are dimensionless here.
    polynomial = [F(0), F(1)]
    for t in WIDTHS:
        product = [F(0)]*(len(polynomial) + 1)
        for power, coefficient in enumerate(polynomial):
            product[power] += coefficient
            product[power + 1] -= coefficient/t
        polynomial = product
    derivative = [k*polynomial[k] for k in range(1, len(polynomial))]
    expect_equal(derivative[0], 1, "boundary perturbation")
    # On [0,1] the sum of coefficient magnitudes bounds |G'|. Both
    # S0(u)=1 and S1(u)=1+delta*G'(u) therefore remain strictly positive.
    delta = F(1, 2)/sum(map(abs, derivative))
    earlier = F(0)
    for t in WIDTHS:
        perturbed_volume = (t-earlier) + delta*(evaluate(polynomial, t)
                                                - evaluate(polynomial, earlier))
        expect_equal(perturbed_volume, t-earlier, "identical disjoint ring volumes")
        earlier = t
    print(f"Four identical disjoint ring volumes, positive smooth profiles, "
          f"distinct boundary areas 1 and {1+delta}.")


if __name__ == "__main__":
    noise_and_bias()
    finite_width_counterexample()

# SPDX-License-Identifier: Apache-2.0
"""MTP-P0. Exact independent optical controls. No experimental input or output."""
from dataclasses import dataclass
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Start without -O.")


@dataclass(frozen=True)
class K:
    """a + b sqrt(2) + i (c + d sqrt(2)), with rational coefficients."""
    a: F = F(0)
    b: F = F(0)
    c: F = F(0)
    d: F = F(0)

    def __add__(self, v):
        if not isinstance(v, K):
            v = K(F(v))
        return K(self.a+v.a, self.b+v.b, self.c+v.c, self.d+v.d)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b, -self.c, -self.d)

    def __sub__(self, v):
        return self + (-v)

    def __mul__(self, v):
        if not isinstance(v, K):
            v = K(F(v))
        a, b, c, d = self.a, self.b, self.c, self.d
        w, x, y, z = v.a, v.b, v.c, v.d
        return K(a*w+2*b*x-c*y-2*d*z, a*x+b*w-c*z-d*y,
                 a*y+2*b*z+c*w+2*d*x, a*z+b*y+c*x+d*w)

    __rmul__ = __mul__

    def conj(self):
        return K(self.a, self.b, -self.c, -self.d)

    def real(self):
        assert self.c == self.d == 0
        return [str(self.a), str(self.b)]


O, I, h, j = K(), K(F(1)), K(b=F(1, 2)), K(c=F(1))
E = ((I, O), (O, I))
X = ((O, I), (I, O))
Y = ((O, -j), (j, O))
Z = ((I, O), (O, -I))
H = ((h, h), (h, -h))
axes = (X, Y, Z)
half = F(1, 2)


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, c, strict=True))
                       for c in zip(*b, strict=True)) for r in a)


def adj(a):
    return tuple(tuple(v.conj() for v in row) for row in zip(*a, strict=True))


def lin(a, b, p, q):
    return tuple(tuple(p*x+q*y for x, y in zip(r, s, strict=True))
                 for r, s in zip(a, b, strict=True))


def density(v, norm2):
    v = tuple((x,) for x in v)
    a = mul(v, adj(v))
    assert sum(row[k] for k, row in enumerate(a)) == K(norm2)
    return lin(a, a, F(1, norm2), 0)


def gate(u, rho):
    return mul(mul(u, rho), adj(u))


def read(a, rho):
    b = mul(a, rho)
    return b[0][0] + b[1][1]


def rank(rows):
    """Exact elimination, no pivot thresholds."""
    rows = [list(r) for r in rows]
    n = 0
    for col in range(len(rows[0])):
        k = next((k for k in range(n, len(rows)) if rows[k][col] != O), None)
        if k is None:
            continue
        rows[n], rows[k] = rows[k], rows[n]
        for i in range(n+1, len(rows)):
            a, b = rows[n][col], rows[i][col]
            rows[i] = [a*x-b*y for x, y in zip(rows[i], rows[n], strict=True)]
        n += 1
    return n


def controls():
    plus = density((I, I), 2)
    mixed = lin(E, E, half, 0)
    minus = density((I, -I), 2)
    # Singlet, signal index first. h=0/1 is the unobserved herald polarization.
    singlet = density((O, I, -I, O), 2)
    traced = tuple(tuple(sum(singlet[2*a+k][2*b+k] for k in range(2))
                         for b in range(2)) for a in range(2))
    assert traced == mixed
    for sign, target in ((1, minus), (-1, plus)):
        # Project herald onto (H + sign V)/sqrt(2).
        p = ((h, sign*h, O, O), (O, O, h, sign*h))
        out = gate(p, singlet)
        assert out == lin(target, target, half, 0)
    # Each input tested with the same channel, with control phases fixed.
    unequal = density((I, 3*I), 10)
    swapped = density((3*I, I), 10)
    yplus = density((I, j), 2)
    phases = ((I, O), (h, h), (O, I), (-h, h), (-I, O))
    rows, state_obs, post_obs = [], [], []
    for k, (c, s) in enumerate(phases):
        phase = c+j*s
        u = mul(H, ((I, O), (O, phase)))
        rev = mul(H, ((I, O), (O, phase.conj())))
        assert mul(adj(u), u) == mul(adj(rev), rev) == E

        def ideal(rho):
            return gate(u, rho)

        def inverse_sign(rho):
            return gate(rev, rho)

        def measure_prepare(rho):
            out = ideal(rho)
            return lin(out, gate(Z, out), half, half)

        channels = (ideal, inverse_sign, measure_prepare)
        for rho, p0 in ((plus, half*(I+c)), (mixed, half*I), (minus, half*(I-c)),
                        (unequal, half*(I+F(3, 5)*c)), (swapped, half*(I+F(3, 5)*c))):
            for channel in channels:
                r = channel(rho)
                assert r[0][0] == p0 and r[1][1] == I-p0
        # Real Jones fields with the same unnormalised amplitudes.
        for a, b, rho in ((1, 1, plus), (1, -1, minus), (1, 3, unequal), (3, 1, swapped)):
            vec = mul(u, ((a*I,), (b*I,)))
            for l in (0, 1):
                amp = vec[l][0]
                assert amp*amp.conj() == (a*a+b*b)*ideal(rho)[l][l]
        # Ancilla-free tomography: a known analyzer sees the transverse plane.
        effective = gate(adj(u), Z)
        assert effective == lin(X, Y, c, -s)
        state_obs.append([half*read(b, effective) for b in axes])
        for rho in (plus, mixed):
            post_obs.append([I]+[read(b, ideal(rho)) for b in axes])
        for rho in (plus, mixed, yplus, unequal):
            assert read(Z, ideal(rho)) == read(Z, measure_prepare(rho))
            # Same loss of contrast from a noisy preparation or a readout flip.
            eps = F(1, 10)
            pre = lin(rho, gate(Z, rho), 1-eps, eps)
            after = lin(ideal(rho), gate(X, ideal(rho)), 1-eps, eps)
            assert ideal(pre) == after
        assert read(Z, ideal(yplus)) == -s
        assert read(Z, inverse_sign(yplus)) == s
        y = [read(Y, ch(plus)) for ch in channels]
        assert y == [-s, s, O]
        # Average target success for six Pauli eigenstates, each tested
        # against the projector expected under U at this fixed phase.
        score = []
        for ch in channels:
            acc = O
            for axis in axes:
                for sign in (1, -1):
                    rho = lin(E, axis, half, sign*half)
                    acc += read(ideal(rho), ch(rho))
            score.append(F(1, 6)*acc)
        assert score == [I, F(1, 3)*(I+2*c*c), F(2, 3)*I]
        rows.append(dict(k=k, plus_p0=ideal(plus)[0][0].real(),
                         mixture_p0=ideal(mixed)[0][0].real(),
                         unequal_p0=ideal(unequal)[0][0].real(),
                         plus_Y=[v.real() for v in y],
                         target_success=[v.real() for v in score]))
    ranks = dict(state=rank(state_obs), with_Z=rank(state_obs+[[O, O, I]]),
                 fixed_phase_channel=rank(post_obs[:2]), shared_post_channel=rank(post_obs))
    assert ranks == dict(state=2, with_Z=3, fixed_phase_channel=2, shared_post_channel=3)
    return rows, ranks


def statistical_example():
    """Fictitious fixed-size designs, each uses alpha=1/200."""
    with localcontext() as ctx:
        ctx.prec = 50
        threshold = D(2000)+(D(1500)*D(200).ln()).sqrt()
        assert D(2089) < threshold < D(2090)
        # Conservative outward rounding instead of relying on floating point at the limit.
        delta = D('0.017885')
        assert delta > (D(600).ln()/20000).sqrt()
        ratio = (D('.01')+delta)/(D('.2')-delta)**2
        assert ratio < D('.841')
        return dict(per_test_alpha="0.005", channel_trials=3000, minimum_hits=2090,
                    synthetic_herald_trials=10000, clicks_A=2000, clicks_B=2000,
                    coincidences=100, margin=str(delta), click_ratio_upper_exclusive="0.841")


def report():
    rows, ranks = controls()
    return dict(status="SYNTHETIC_ONLY", phase_unit="pi/4", scalar_format="a + b sqrt(2)",
                channels=["U(phi)", "U(-phi)", "Z-dephasing after U(phi)"],
                phase_tests=rows, ranks=ranks, design_example=statistical_example())


if __name__ == "__main__":
    data = json.dumps(report(), indent=2, ensure_ascii=False, sort_keys=True)+"\n"
    if sys.argv[1:] == ["--json"]:
        print(data, end="")
    elif not sys.argv[1:]:
        assert data == Path(__file__).with_name("Optik.json").read_text(encoding="utf-8")
        print("PASS MTP-P0 | 5 Phasen, 3 Kanäle, 6 Testzustände, Ränge 2/3/2/3, Herald und Klickgrenzen. Keine Messdaten.")
    else:
        raise SystemExit("python3 -IBS optik.py [--json]")

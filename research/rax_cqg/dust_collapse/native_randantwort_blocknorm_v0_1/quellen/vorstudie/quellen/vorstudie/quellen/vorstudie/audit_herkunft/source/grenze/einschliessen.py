"""Certify stationary fields, preserving the archived boundary intervals."""
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from math import ceil
import sys

import mpmath as mp


def native_module(path):
    sys.path.insert(0, str(path))
    spec = spec_from_file_location('native_staubgleichungen', path / 'pruefen.py')
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def root_proposal(native, pair, side, power, start, edges, prep):
    def real(q):
        value = Q(q)
        return mp.mpf(value.numerator) / value.denominator

    centre = list(start)
    with mp.workdps(65):
        for _ in range(18):
            y, w = native.fields(pair, side, power, list(map(native.I, centre)), prep)
            f, jac = native.rows([native.I(v.mid()) for v in y],
                                 [native.I(v.mid()) for v in w], edges, prep)
            if max(v.mag() for v in f) < Q(1, 10**42):
                return centre
            delta = mp.lu_solve(mp.matrix([[real(v.mid()) for v in row] for row in jac]),
                                mp.matrix([-real(v.mid()) for v in f]))
            centre = [str(Q(mp.nstr(real(v) + step, 50))) for v, step in zip(centre, delta, strict=True)]
    raise ArithmeticError('Newtonvorschlag ohne Konvergenz')


def tighten(native, pair, side, power, centre, order, edges, prep):
    z = list(map(native.I, centre))
    f, jac = native.rows(*native.fields(pair, side, power, z, prep), edges, prep)
    pre = native.inverse_seed(jac)
    residual = [native.dot(row, f).mag() for row in pre]
    radii = [Q(1,10**7)] * len(prep.clocks) + [Q(1,10**10)] * len(prep.weights)
    start = radii.copy()
    log = []
    for step in range(5):
        domain = [v + native.I(-r,r) for v,r in zip(z,radii,strict=True)]
        _, enclosure = native.rows(*native.fields(pair, side, power, domain, prep), edges, prep)
        columns = list(zip(*enclosure, strict=True))
        norms = [sum((native.I(int(i==j))-native.dot(row,col)).mag() * radii[j]
                     for j,col in enumerate(columns)) for i,row in enumerate(pre)]
        if step == 0:
            assert max(v/r for v,r in zip(norms,radii,strict=True)) < 1
        images = [bound + noise for bound,noise in zip(norms,residual,strict=True)]
        if step == 0:
            assert all(v < r for v,r in zip(images,radii,strict=True))
        # The original unique root stays in the intersection with its image.
        # Round each radius outwards before reusing it.
        scale = 10**28
        radii = [min(r, Q(max(1,ceil(v*scale)),scale)) for r,v in zip(radii,images,strict=True)]
        log.append(list(map(str,radii)))
    y,w = native.fields(pair,side,power,[v+native.I(-r,r) for v,r in zip(z,radii,strict=True)],prep)
    assert min((y[j]-y[i]).l for i,j in order) > 0
    assert all(w[i].l>0 for i in set(range(len(w)))-set(native.ZERO))
    assert all(w[i].l==w[i].h==0 for i in native.ZERO)
    state = dict(side=side,order=[list(edge) for edge in sorted(order)],
                 coeff=[[a,b,str(k)] for (a,b),k in sorted(edges.items())],
                 y=[v.data() for v in y],w=[v.data() for v in w])
    return state, dict(anfang=list(map(str,start)),radien=log)

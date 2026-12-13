#!/usr/bin/env python3
"""Exact reduced-gradient/Jacobian enclosures for 64 frozen native archive cases.

No root solver, midpoint preparation or imported study implementation is used.
Default/--check reproduce this checker's deterministic files without writing.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import gzip
from hashlib import sha256
from math import isqrt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SNAPSHOT_SHA = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
LAYER = (1, -9, 16, -8)
SQRT_BITS = 100
OUTPUT_BITS = 96
FREE_Y = (4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
FREE_W = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21)
VARS = tuple('y'+str(i) for i in FREE_Y) + tuple('w'+str(i) for i in FREE_W)
K = (3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22)


@dataclass(frozen=True)
class Box:
    lower: F
    upper: F

    def __post_init__(self):
        assert isinstance(self.lower, F) and isinstance(self.upper, F)
        assert self.lower <= self.upper

    @classmethod
    def value(cls, x):
        x = F(x)
        return cls(x, x)

    @classmethod
    def source(cls, pair):
        assert len(pair) == 2
        return cls(F(pair[0]), F(pair[1]))

    @staticmethod
    def convert(x):
        return x if isinstance(x, Box) else Box.value(x)

    def __add__(self, x):
        x = self.convert(x)
        return Box(self.lower+x.lower, self.upper+x.upper)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.upper, -self.lower)

    def __sub__(self, x):
        return self + -self.convert(x)

    def __rsub__(self, x):
        return self.convert(x) + -self

    def __mul__(self, x):
        x = self.convert(x)
        values = tuple(a*b for a in (self.lower,self.upper) for b in (x.lower,x.upper))
        return Box(min(values), max(values))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = self.convert(x)
        assert x.lower*x.upper > 0, 'A denominator interval contains zero'
        return self * Box(1/x.upper, 1/x.lower)

    def __rtruediv__(self, x):
        return self.convert(x)/self

    def square(self):
        lo = F(0) if self.lower <= 0 <= self.upper else min(self.lower**2,self.upper**2)
        return Box(lo,max(self.lower**2,self.upper**2))

    def excludes_zero(self):
        return self.lower > 0 or self.upper < 0

    def data(self):
        return [str(self.lower),str(self.upper)]

    def outward(self):
        """A final rational outward dyadic rounding, never an input narrowing."""
        if self.lower == self.upper:
            return self
        scale = 1 << OUTPUT_BITS
        lo = F((self.lower.numerator*scale)//self.lower.denominator,scale)
        hi = F(-((-self.upper.numerator*scale)//self.upper.denominator),scale)
        assert lo <= self.lower <= self.upper <= hi
        return Box(lo,hi)


ZERO = Box.value(0)


def sqrt_box(x):
    assert x.lower > 0
    scale = 1 << SQRT_BITS
    lo_integer = isqrt((x.lower.numerator*scale*scale)//x.lower.denominator)
    hi_floor = isqrt((x.upper.numerator*scale*scale)//x.upper.denominator)
    hi_integer = hi_floor + (hi_floor*hi_floor*x.upper.denominator != x.upper.numerator*scale*scale)
    out = Box(F(lo_integer,scale),F(hi_integer,scale))
    assert out.lower**2 <= x.lower and out.upper**2 >= x.upper
    return out


def report_bounds(x):
    """Exact outer decimal grid for readable certificates; no float conversion."""
    scale = 10**8
    lo_integer = (x.lower.numerator*scale)//x.lower.denominator
    hi_integer = -((-x.upper.numerator*scale)//x.upper.denominator)
    lo,hi = F(lo_integer,scale),F(hi_integer,scale)
    assert lo <= x.lower <= x.upper <= hi
    def decimal(integer):
        sign = '-' if integer < 0 else ''
        integer = abs(integer)
        return f'{sign}{integer//scale}.{integer%scale:08d}'
    return {'exact_register_hull':x.data(),'outer_rational_grid':[str(lo),str(hi)],
            'outer_decimal_grid':[decimal(lo_integer),decimal(hi_integer)]}


def coefficient_map(snapshot, n):
    relation = set(tuple(pair) for pair in snapshot['old_orders'][str(n)])
    assert all(i != j and 0 <= i < n and 0 <= j < n for i,j in relation)
    assert all((i,k) in relation for i,j in relation for jj,k in relation if j == jj)
    pure = {}
    for i,j in sorted(relation):
        cardinality = sum((i,k) in relation and (k,j) in relation for k in range(n))
        c = F(LAYER[cardinality] if cardinality < 4 else 0)
        if c:
            pure[i,j] = c
    archived = {(i,j):F(c) for i,j,c in snapshot['old_coefficients'][str(n)] if F(c)}
    assert set(archived) <= relation
    return relation, {'pure_BD':pure,'archived_pairs':archived}


def old_gradient_hessian(coefficients, y, w):
    """Gradient/Hessian of Phi_O=19 sum w +sum c_ij w_j(y_j-y_i)^2."""
    g_y = [ZERO for _ in range(23)]
    g_w = [Box.value(19) for _ in range(23)]
    h_yy = [[ZERO for _ in range(23)] for _ in range(23)]
    h_yw = [[ZERO for _ in range(23)] for _ in range(23)]
    for (i,j),c in sorted(coefficients.items()):
        gap = y[j]-y[i]
        g_y[i] = g_y[i]-2*c*w[j]*gap
        g_y[j] = g_y[j]+2*c*w[j]*gap
        g_w[j] = g_w[j]+c*gap.square()
        h = 2*c*w[j]
        h_yy[i][i] = h_yy[i][i]+h
        h_yy[j][j] = h_yy[j][j]+h
        h_yy[i][j] = h_yy[i][j]-h
        h_yy[j][i] = h_yy[j][i]-h
        h_yw[i][j] = h_yw[i][j]-2*c*gap
        h_yw[j][j] = h_yw[j][j]+2*c*gap
    return g_y,g_w,h_yy,h_yw


def branch_data(snapshot, name, geometry):
    state = snapshot['states'][name]
    n = state['n']
    relation,coefficients = geometry[n]
    pure = coefficients['pure_BD']
    inner = tuple(range(23,n-1))
    assert inner
    predecessors = tuple(i for i in range(23) if (i,23) in relation)
    c = {i:pure.get((i,23),F(0)) for i in range(23)}
    d = {i:pure.get((i,n-1),F(0)) for i in range(23)}
    assert sum(c.values()) == 18
    assert tuple(i for i in range(23) if c[i]) == K
    assert all(pure.get((i,z),F(0)) == c[i] for z in inner for i in range(23))
    assert all(pure.get((z,n-1)) == 1 for z in inner)
    assert all((z,zz) not in relation for z in inner for zz in inner)
    y = [Box.source(v) for v in state['y']]
    w = [Box.source(v) for v in state['w']]
    m = int(name.rsplit('_',1)[1])
    assert 20 <= m <= 27
    tau, W = Box.value(2), Box.value(F(1,2**m))
    assert y[-1] == y[7] == tau and w[-1] == W
    assert all(w[i] == ZERO for i in (15,17,20,22))
    assert all(w[i].lower > 0 for i in FREE_W)
    B = sum((c[i]*y[i] for i in range(23)),ZERO)
    C = sum((c[i]*y[i].square() for i in range(23)),ZERO)
    D = B.square()-18*(C+19)
    Q = sqrt_box(D)
    r = (B+Q)/18
    u = W*(tau-r)/Q
    old_relation = geometry[23][0]
    old_gap = min((y[j]-y[i]).lower for i,j in old_relation)
    new_gap = min((r-y[i]).lower for i in predecessors)
    assert old_gap > 0 and new_gap > 0 and (tau-r).lower > 0 and u.lower > 0
    r_i = {i:c[i]*(r-y[i])/Q for i in range(23)}
    # Symmetric analytic second derivative, without substituting interval
    # midpoint values or treating the implicit root as an independent variable.
    r_ij = {}
    for i in FREE_Y:
        for j in FREE_Y:
            r_ij[i,j] = c[i]*c[j]*((r-y[i])+(r-y[j]))/Q.square() \
                -18*c[i]*c[j]*(r-y[i])*(r-y[j])/(Q.square()*Q) \
                -(c[i]/Q if i == j else ZERO)
    pi = {i:len(inner)*u*c[i]*(y[i]-r)+W*d[i]*(y[i]-tau) for i in range(23)}
    h_new = {}
    for i in FREE_Y:
        for j in FREE_Y:
            h_new[i,j] = 2*len(inner)*W*(r_i[i]*r_i[j]-(tau-r)*r_ij[i,j]) \
                +(2*W*d[i] if i == j else ZERO)
    assert all(h_new[i,j] == h_new[j,i] for i in FREE_Y for j in FREE_Y)
    return y,w,pi,h_new,{
        'n':n,'preparation':name.split('_')[1],'m':m,
        'source_state_sha256':state['source_state_sha256'],
        'terminal_clock':tau.data(),'terminal_weight':W.data(),
        'old_order_lower_gap':str(old_gap),'new_predecessor_lower_gap':str(new_gap),
        'terminal_minus_new_clock':(tau-r).outward().data(),
        'discriminant':D.outward().data(),'sqrt_discriminant':Q.data(),
        'conditional_new_clock':r.outward().data(),'conditional_new_weight':u.outward().data(),
        'uniform_conditional_domain':True,
        'held_old_clock_boxes':{str(i):y[i].data() for i in range(23) if i not in FREE_Y},
        'held_old_weight_boxes':{str(i):w[i].data() for i in range(23) if i not in FREE_W},
        'held_source_enclosure_shapes':{
            'clock_singleton_sites':[i for i in range(23) if i not in FREE_Y and y[i].lower == y[i].upper],
            'clock_nonsingleton_sites':[i for i in range(23) if i not in FREE_Y and y[i].lower != y[i].upper],
            'weight_singleton_sites':[i for i in range(23) if i not in FREE_W and w[i].lower == w[i].upper],
            'weight_nonsingleton_sites':[i for i in range(23) if i not in FREE_W and w[i].lower != w[i].upper],
            'scope':'Shape of source enclosures only. Singleton shape alone does not establish physical preparation provenance.'
        },
        'held_parameter_scope':'All archived held coordinates are kept as their source intervals; no inferred exact midpoint preparation.'
    }


def build(source_path):
    raw = Path(source_path).read_bytes()
    assert sha256(raw).hexdigest() == SNAPSHOT_SHA
    snapshot = json.loads(gzip.decompress(raw))
    assert tuple(snapshot['free_clock_sites_N23']) == FREE_Y
    assert tuple(snapshot['free_weight_sites_N23']) == FREE_W
    assert snapshot['density_constant'] == 19
    geometry = {n:coefficient_map(snapshot,n) for n in (23,25,26)}
    assert len(geometry[23][0]) == 161
    for n in (25,26):
        assert {(i,j) for i,j in geometry[n][0] if i < 23 and j < 23} == geometry[23][0]
        for variant in ('pure_BD','archived_pairs'):
            assert {(i,j):v for (i,j),v in geometry[n][1][variant].items() if i < 23 and j < 23} == geometry[23][1][variant]
        assert {(i,j):v for (i,j),v in geometry[n][1]['pure_BD'].items() if j >= 23} == \
               {(i,j):v for (i,j),v in geometry[n][1]['archived_pairs'].items() if j >= 23}
    domain_records, cases = {}, {}
    zero = ZERO.data()
    for name in sorted(snapshot['states']):
        if snapshot['states'][name]['n'] == 23:
            continue
        y,w,pi,h_new,domain = branch_data(snapshot,name,geometry)
        domain_records[name] = domain
        for variant in ('pure_BD','archived_pairs'):
            gy,gw,hyy,hyw = old_gradient_hessian(geometry[23][1][variant],y,w)
            grad = [(gy[i]+2*pi[i]).outward() for i in FREE_Y] \
                 + [gw[i].outward() for i in FREE_W]
            H = [[ZERO for _ in VARS] for _ in VARS]
            for ii,i in enumerate(FREE_Y):
                for jj,j in enumerate(FREE_Y):
                    H[ii][jj] = (hyy[i][j]+h_new[i,j]).outward()
                for jj,j in enumerate(FREE_W,start=len(FREE_Y)):
                    H[ii][jj] = H[jj][ii] = hyw[i][j].outward()
            assert all(H[i][j] == H[j][i] for i in range(26) for j in range(26))
            witnesses = [{
                'row':i,'variable':VARS[i],'interval':g.data(),
                'sign':'positive' if g.lower > 0 else 'negative',
                'absolute_separation_lower':str(g.lower if g.lower > 0 else -g.upper)
            } for i,g in enumerate(grad) if g.excludes_zero()]
            cases[name+'__'+variant] = {
                'archive_state':name,'n':domain['n'],'preparation':domain['preparation'],'m':domain['m'],
                'kernel':variant,'gradient_enclosures':[g.data() for g in grad],
                'reduced_jacobian_enclosures':[[v.data() for v in row] for row in H],
                'exclusion_witnesses':witnesses,
                'residual_status':'EXCLUDED_BY_ZERO_FREE_COMPONENT' if witnesses else 'NOT_EXCLUDED',
                'new_stationary_existence_from_residuals':'NOT_PROVED',
                'root_search':'NOT_RUN','interval_subdivision':'NOT_RUN',
            }
    assert len(domain_records) == 32 and len(cases) == 64
    difference_w21 = {(i,j):geometry[23][1]['pure_BD'].get((i,j),F(0))-geometry[23][1]['archived_pairs'].get((i,j),F(0))
                      for i,j in geometry[23][0] if j == 21}
    assert {pair:c for pair,c in difference_w21.items() if c} == {(22,21):F(-100)}
    summary = {}
    for variant in ('pure_BD','archived_pairs'):
        selected = {name:c for name,c in cases.items() if c['kernel'] == variant}
        counts = {site:sum(any(w['variable'] == site for w in c['exclusion_witnesses']) for c in selected.values()) for site in VARS}
        summary[variant] = {
            'cases':len(selected),
            'excluded':sum(bool(c['exclusion_witnesses']) for c in selected.values()),
            'not_excluded':sum(not c['exclusion_witnesses'] for c in selected.values()),
            'exclusion_counts_by_variable':counts,
            'excluded_cases':{name:[w['variable'] for w in c['exclusion_witnesses']] for name,c in selected.items() if c['exclusion_witnesses']},
        }
    row_w21 = VARS.index('w21')
    pure_cases = {name:c for name,c in cases.items() if c['kernel'] == 'pure_BD'}
    w21_bounds = {name:Box.source(c['gradient_enclosures'][row_w21]) for name,c in pure_cases.items()}
    assert all(bound.upper < 0 for bound in w21_bounds.values())
    global_w21 = Box(min(v.lower for v in w21_bounds.values()),max(v.upper for v in w21_bounds.values()))
    group_bounds = {}
    for n in (25,26):
        for preparation in ('heavy','light'):
            selected = [w21_bounds[name] for name,c in pure_cases.items() if c['n'] == n and c['preparation'] == preparation]
            assert len(selected) == 8
            group_bounds[f'N{n}_{preparation}'] = report_bounds(Box(min(v.lower for v in selected),max(v.upper for v in selected)))
    simple_witness = {
        'variable':'w21','row':row_w21,'count':32,
        'identity':'F_w21(pure_BD)-F_w21(archived_pairs)=-100*(y21-y22)^2',
        'coefficient_reason':'Only differing incoming coefficient at target21: kappa22,21 is1 in pure_BD and101 in archived_pairs.',
        'new_block_contribution':'0: reduced birth action has no dependence on old weights.',
        'global':report_bounds(global_w21),'groups':group_bounds,
        'global_strict_separation_lower':str(-F(report_bounds(global_w21)['outer_rational_grid'][1])),
        'case_intervals':{name:bound.data() for name,bound in w21_bounds.items()},
        'scope':'Excludes all stationary solutions in the original whole old-coordinate boxes and their held-coordinate parameter enclosures under pure_BD. No exclusion outside these archive boxes.'
    }
    coefficient_record = {variant:[[i,j,str(c)] for (i,j),c in sorted(geometry[23][1][variant].items())] for variant in ('pure_BD','archived_pairs')}
    register = {
        'schema':'native_reduced_gluing_intervals_v0_1','execution_status':'PASS',
        'source_sha256':SNAPSHOT_SHA,'source_publication_commit':'5edbfaad828886c1a181a6f34ce89f82b4d56d83',
        'variables':list(VARS),'free_clock_sites':list(FREE_Y),'free_weight_sites':list(FREE_W),
        'normalization':'T=s*y, s^2=2/(19*a); Phi=-38*S; F=gradient_(y_free,w_free) Phi_eff; J=Hessian Phi_eff',
        'arithmetic':{'type':'exact rational interval arithmetic','sqrt_dyadic_bits':SQRT_BITS,'final_outward_dyadic_bits':OUTPUT_BITS,
                      'input_midpoint_substitution':False,'in_interval_operation_rounding':False},
        'old_coefficients':coefficient_record,'archive_domains':domain_records,'cases':cases,
        'counts':{'original_archive_boxes':32,'kernel_cases':64,'gradient_components':64*26,'jacobian_components':64*26*26,
                  'old_order_checks':32*161,'uniform_conditional_domains':32},
        'summary':summary,
        'common_pure_BD_w21_witness':simple_witness,
        'case_statuses':{name:{'archive_state':c['archive_state'],'kernel':c['kernel'],
                              'residual_status':c['residual_status'],
                              'zero_excluding_variables':[v['variable'] for v in c['exclusion_witnesses']]}
                         for name,c in cases.items()},
        'held_source_enclosure_shapes':{name:d['held_source_enclosure_shapes'] for name,d in domain_records.items()},
        'scope':'Exact outer enclosures over original whole old-clock/weight boxes including all held-coordinate intervals. A zero-free gradient component excludes stationary gluing everywhere in that box. Residual intervals containing zero do not establish existence or uniqueness; prior certificates are a separate source audit.',
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'
    }
    compact = {k:register[k] for k in ('schema','execution_status','source_sha256','normalization','variables','free_clock_sites','free_weight_sites','arithmetic','counts','summary','common_pure_BD_w21_witness','case_statuses','held_source_enclosure_shapes','scope','P3','pilot_radii','P3_checkpoints')}
    return register,compact


def encode(data):
    return (json.dumps(data,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    assert not (args.write and args.check)
    source = args.source
    if source is None:
        source = ROOT.parent/'quellen/Stationaritaetsdaten.json.gz'
        if not source.is_file():source = ROOT/'quellen/Stationaritaetsdaten.json.gz'
    register,summary = build(source)
    for name,data in [('Intervallregister.json',register),('SUMMARY.json',summary)]:
        expected = encode(data)
        if args.write:(ROOT/name).write_bytes(expected)
        else:assert (ROOT/name).read_bytes() == expected, 'Reproduction differs: '+name
    print(json.dumps({'execution_status':'PASS','cases':64,'gradient_components':1664,'jacobian_components':43264,
                     'pure_BD':summary['summary']['pure_BD']['excluded'],
                     'archived_pairs':summary['summary']['archived_pairs']['excluded'],
                     'root_search':'NOT_RUN'},sort_keys=True))


if __name__ == '__main__':
    main()

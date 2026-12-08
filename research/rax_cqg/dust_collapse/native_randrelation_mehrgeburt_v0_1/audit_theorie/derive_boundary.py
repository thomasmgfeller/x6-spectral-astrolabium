"""Independent exact derivation of the conditional native birth-block relation.

Uses only the pinned raw stationarity snapshot, not another new implementation.
No archived box midpoint is treated as a solution and no parameter is fitted.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import gzip
import json
import sympy as s

DEFAULT = Path(__file__).resolve().parent.parent / 'quellen/Stationaritaetsdaten.json.gz'
SOURCE_SHA256 = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
K = (3,4,5,6,15,16,17,19,20,21,22)


def derive(source):
    data = source.read_bytes()
    assert sha256(data).hexdigest() == SOURCE_SHA256
    raw = json.loads(gzip.decompress(data))
    old = set(map(tuple, raw['old_orders']['23']))
    assert len(old) == 161 and all(i != j for i,j in old)
    assert all((i,k) in old for i,j in old for j2,k in old if j == j2)
    coeffs = (1,-9,16,-8)
    Ts = s.symbols('T0:26', real=True)
    ws = s.symbols('w0:26', real=True)
    a = s.Symbol('a', positive=True)
    source_cases = {}
    direct_actions = {}
    common = None
    comparison_count = 0
    for n in (25,26):
        rel = set(map(tuple, raw['old_orders'][str(n)]))
        assert {(i,j) for i,j in rel if i<23 and j<23} == old
        assert not any(i>=23 and j<23 for i,j in rel)
        archived = {(i,j):s.Rational(v) for i,j,v in raw['old_coefficients'][str(n)]}
        rows = {}
        predecessors = {}
        for j in range(23,n):
            predecessors[j] = sorted(i for i,j2 in rel if j2 == j)
            row = {}
            for i in predecessors[j]:
                count = sum((i,k) in rel and (k,j) in rel for k in range(n))
                c = coeffs[count] if count<4 else 0
                assert s.Rational(c) == archived.get((i,j),0)
                row[i] = c
                comparison_count += 1
            rows[j] = row
        c = {i:rows[23].get(i,0) for i in K}
        assert sum(c.values()) == 18
        if common is None:
            common = c
        assert c == common
        if n == 26:
            assert rows[23] == rows[24]
            assert (23,24) not in rel and (24,23) not in rel
        P = set(predecessors[23])
        maxima = sorted(i for i in P if not any((i,j) in old for j in P))
        assert maxima == [4,5,6,21]
        r = {i:rows[n-1].get(i,0) for i in K}
        Q = lambda t: sum(c[i]*(t-Ts[i])**2 for i in K)
        R = sum(r[i]*(Ts[n-1]-Ts[i])**2 for i in K)
        # Direct sum over every new relation, including zero coefficients and
        # all new-new links, compared with the compact whole-block action.
        direct = -sum(ws[j] for j in range(23,n))/2
        direct -= a*sum(ws[j]*v*(Ts[j]-Ts[i])**2 for j,row in rows.items() for i,v in row.items())/4
        compact = -ws[n-1]/2-a*ws[n-1]*R/4
        for j in range(23,n-1):
            compact -= ws[j]*(1+a*Q(Ts[j])/2)/2
            compact -= a*ws[n-1]*(Ts[n-1]-Ts[j])**2/4
        assert s.expand(direct-compact) == 0
        direct_actions[n] = direct
        p = {}
        for i in K:
            proposed = -a*(sum(ws[j]*c[i]*(Ts[j]-Ts[i]) for j in range(23,n-1))
                            +ws[n-1]*r[i]*(Ts[n-1]-Ts[i]))/2
            assert s.expand(-s.diff(direct,Ts[i])-proposed) == 0
            p[str(i)] = str(proposed)
        assert all(s.diff(direct,Ts[i]) == 0 for i in set(range(23))-set(K))
        assert all(s.diff(direct,ws[i]) == 0 for i in range(23))
        translation = -sum(s.diff(direct,Ts[i]) for i in K)
        translation -= s.diff(direct,Ts[n-1])
        translation -= sum(s.diff(direct,Ts[j]) for j in range(23,n-1))
        assert s.expand(translation) == 0
        source_cases[str(n)] = {
            'new_relations':sum(len(row) for row in rows.values()),
            'intermediate_coefficient_sum':sum(c.values()),
            'terminal_old_coefficient_sum':sum(r.values()),
            'intermediate_old_coefficients':{str(i):v for i,v in c.items()},
            'terminal_old_coefficients':{str(i):v for i,v in r.items()},
            'all_old_predecessors':sorted(P),
            'maximal_old_predecessors':maxima,
            'new_new_pairs':[[i,j] for i,j in sorted(rel) if i>=23],
            'full_old_covector':p,
            'action_identity':'PASS',
            'covector_identity':'PASS',
            'translation_orientation_identity':'PASS',
        }

    # Solve the common inner problem without inserting archived states.
    B,C,t,w,tau,W,d = s.symbols('B C t w tau W d', real=True)
    A = s.Integer(18)
    Q = A*t*t-2*B*t+C
    phi = -w*(1+a*Q/2)/2-a*W*(tau-t)**2/4
    F = s.Matrix([s.diff(phi,t),s.diff(phi,w)])
    H = s.hessian(phi,(t,w))
    expected_F = s.Matrix([-a*(w*(A*t-B)+W*(t-tau))/2,
                          -(1+a*Q/2)/2])
    assert s.simplify(F-expected_F) == s.zeros(2,1)
    assert s.factor(H.det()) == -a*a*(18*t-B)**2/4
    t2,w2 = s.symbols('t2 w2',real=True)
    phi26 = phi + phi.subs({t:t2,w:w2},simultaneous=True)
    H26 = s.hessian(phi26,(t,w,t2,w2))
    assert H26 == s.diag(H,H.subs({t:t2,w:w2},simultaneous=True))
    assert s.factor(H26.det()-a**4*(18*t-B)**2*(18*t2-B)**2/16) == 0
    D = B*B-A*(C+2/a)
    roots = {}
    for epsilon in (-1,1):
        x = (B+epsilon*d)/A
        v = W*(tau-x)/(epsilon*d)
        assert s.expand((Q+2/a).subs(t,x)-(d*d-D)/A) == 0
        assert s.simplify(F[0].subs({t:x,w:v},simultaneous=True)) == 0
        assert s.simplify(H.det().subs(t,x)+a*a*d*d/4) == 0
        roots[str(epsilon)] = {'t':str(x),'w':str(v),
                              'denominator_sign_for_d_positive':epsilon,
                              'admissible_if_tau_gt_t_and_W_positive':epsilon == 1}
    # Double root cannot solve the original clock equation on the strict domain.
    assert s.simplify(F[0].subs(t,B/A)-a*W*(tau-B/A)/2) == 0
    # Weight-zero and clock-gap-zero boundaries are not silently included.
    assert s.simplify(F[0].subs(w,0)-a*W*(tau-t)/2) == 0
    assert s.simplify(F[1].subs(a,0)+s.Rational(1,2)) == 0

    # Post-derivation algebraic corollary: identical complete old data and
    # identical held terminal data cannot glue to both geometries with the
    # same old kernel. No isolated stationarity of the old action is assumed.
    paired = {}
    sub25 = {Ts[23]:t,ws[23]:w,Ts[24]:tau,ws[24]:W}
    sub26 = {Ts[23]:t,ws[23]:w,Ts[24]:t,ws[24]:w,Ts[25]:tau,ws[25]:W}
    for k in (3,15):
        p25 = -s.diff(direct_actions[25],Ts[k]).subs(sub25,simultaneous=True)
        p26 = -s.diff(direct_actions[26],Ts[k]).subs(sub26,simultaneous=True)
        assert s.expand(p25-4*a*w*(t-Ts[k])) == 0
        assert s.expand(p26-2*p25) == 0
        assert s.expand(p26-p25-4*a*w*(t-Ts[k])) == 0
        paired[str(k)] = {'p25':str(s.factor(p25)),
                          'p26':str(s.factor(p26)),
                          'p26_minus_p25':str(s.factor(p26-p25)),
                          'strict_positive_on_domain':True,
                          'old_variation_role':'free_clock' if k==15 else 'held_clock'}

    # Stronger post-derivation corollary across the entire symbolic terminal
    # family. Both old sites are genuinely free in the original clock mask.
    assert {15,16} <= set(raw['free_clock_sites_N23'])
    u25,u26,tau25,W25,tau26,W26 = s.symbols('u25 u26 tau25 W25 tau26 W26',real=True)
    general25 = {Ts[23]:t,ws[23]:u25,Ts[24]:tau25,ws[24]:W25}
    general26 = {Ts[23]:t,ws[23]:u26,Ts[24]:t,ws[24]:u26,Ts[25]:tau26,ws[25]:W26}
    delta = {}
    for k in (15,16):
        p25 = -s.diff(direct_actions[25],Ts[k]).subs(general25,simultaneous=True)
        p26 = -s.diff(direct_actions[26],Ts[k]).subs(general26,simultaneous=True)
        delta[k] = s.expand(p25-p26)
    assert s.expand(delta[15]-4*a*(u25-2*u26)*(t-Ts[15])) == 0
    assert s.expand(delta[16]+8*a*(u25-2*u26)*(t-Ts[16])-4*a*W25*(tau25-Ts[16])) == 0
    residual16 = s.factor(delta[16].subs(u25,2*u26))
    assert s.expand(residual16-4*a*W25*(tau25-Ts[16])) == 0
    certificate = (t-Ts[15])*delta[16]+2*(t-Ts[16])*delta[15]
    positive_rhs = 4*a*W25*(t-Ts[15])*(tau25-Ts[16])
    assert s.expand(certificate-positive_rhs) == 0

    # Differentiate the upper root from its defining polynomial. This verifies
    # the full one-form graph, without relying on a generic Morse-family claim.
    bi,bj,ci,cj,ri,rj = s.symbols('bi bj ci cj ri rj',real=True)
    dt_i = ci*(t-bi)/d
    assert s.expand(2*d*dt_i-2*ci*(t-bi)) == 0
    vi,vj = ci*(t-bi),cj*(t-bj)
    dd_j = A*vj/d-cj
    dd_i = A*vi/d-ci
    # Off-diagonal mixed derivative of (tau-t)*ci*(t-bi)/d.
    mixed_ij = -vj*vi/d**2+(tau-t)*(ci*vj/d**2-vi*dd_j/d**2)
    mixed_ji = -vi*vj/d**2+(tau-t)*(cj*vi/d**2-vj*dd_i/d**2)
    assert s.factor(mixed_ij-mixed_ji) == 0

    return {
        'status':'PASS',
        'source_sha256':SOURCE_SHA256,
        'scope':'Conditional finite native birth-block relation only.',
        'old_strict_order_pairs':len(old),
        'new_source_coefficient_comparisons':comparison_count,
        'cases':source_cases,
        'common_equations':[str(x) for x in F],
        'discriminant':str(D),
        'algebraic_roots':roots,
        'admissibility':'a>0, W>0, all 161 old strict relations, D>0, max(T4,T5,T6,T21)<(B+sqrt(D))/18<tau',
        'N26_solution':'T23=T24=t_plus; w23=w24=W*(tau-t_plus)/sqrt(D); incomparable labels permit equality.',
        'inner_hessian':[[str(H[i,j]) for j in range(2)] for i in range(2)],
        'inner_hessian_N26':[[str(H26[i,j]) for j in range(4)] for i in range(4)],
        'inner_hessian_determinant_each':'-a**2*D/4',
        'inner_hessian_determinant_N26':'a**4*D**2/16',
        'hessian_inertia_N25':{'positive':1,'negative':1,'zero':0},
        'hessian_inertia_N26':{'positive':2,'negative':2,'zero':0},
        'full_F_differential_rank_N25':2,
        'full_F_differential_rank_N26':4,
        'admissible_branches':'Exactly one for each admissible boundary argument; domain need not be connected.',
        'admissible_singular_cases':'None under the stated open domain.',
        'reduced_action':'-W/2-a*W*(R_N(tau)+m*(tau-t_plus)**2)/4, m=N-24',
        'upper_root_partial_bi':'c_i*(t_plus-b_i)/sqrt(D)',
        'mixed_boundary_derivative_symmetry':'PASS',
        'post_derivation_common_old_state_corollary':{
            'status':'EXCLUDED_IDENTICAL_COMPLETE_OLD_STATE_FOR_BOTH_BLOCKS_FOR_ALL_ADMISSIBLE_TERMINAL_DATA',
            'timing':'Algebraic consequence identified during the new derivation, not a blind or separately preregistered result.',
            'conditions':'Same complete old T,w, same old kernel and a; arbitrary separately admissible positive held terminal data (tau25,W25) and (tau26,W26).',
            'old_isolated_stationarity_assumed':False,
            'shared_terminal_special_case':paired,
            'free_clock_obstruction_pair':[15,16],
            'held_clock_not_used_as_free_equation':3,
            'two_component_certificate':{
                'delta_orientation':'p25_minus_p26',
                'delta_p15':str(s.factor(delta[15])),
                'delta_p16':str(s.factor(delta[16])),
                'p15_equality_forces':'u25=2*u26 because t-T15>0',
                'delta_p16_after_forced_equality':str(residual16),
                'division_free_lhs':'(t-T15)*delta_p16+2*(t-T16)*delta_p15',
                'division_free_rhs':str(s.factor(positive_rhs)),
                'rhs_strict_positive_reason':'a>0, W25>0, t>T15, tau25>t>T16 on the original strict domain.',
                'source_free_clock_mask_check':'PASS for both 15 and 16',
                'polynomial_identity':'PASS',
            },
            'terminal_parameter_scope':'Universal conditional statement over the pre-existing symbolic terminal family; no terminal data are selected, fitted or newly physically prepared.',
            'not_excluded':['Shared smaller initial data','Different old complete solutions','Different old kernel contracts','Different geometric or action contracts'],
        },
        'relation_geometry':'Smooth embedded exact Lagrangian graph p=-d_b(S_reduced), dimension 11, on the admissible open domain.',
        'P3':'HOLD',
        'physical_material_transfer':'NOT_DERIVED',
        'physical_boundary_impulse':'NOT_DERIVED',
        'global_stationary_gluing':'NOT_PROVED',
    }


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with active assertions; Python -O is not permitted.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=DEFAULT)
    p.add_argument('--output',type=Path)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    if args.check and args.output:
        p.error('--check and --output are mutually exclusive')
    out=derive(args.source)
    text=json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+'\n'
    if args.check:
        expected=Path(__file__).resolve().parent/'Theoriepruefung.json'
        assert expected.read_text()==text, 'Stored theory register differs.'
        print(json.dumps({'status':'PASS','source_coefficients':out['new_source_coefficient_comparisons'],
                          'old_covector_rows':22,'full_differential_ranks':[2,4],
                          'admissible_branches_per_boundary':1,'P3':'HOLD'}))
    elif args.output:
        args.output.write_text(text)
    else:
        print(text,end='')

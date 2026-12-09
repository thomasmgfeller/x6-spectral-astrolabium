#!/usr/bin/env python3
"""Exact reduced native gluing equations, full Jacobians and Schur certificate.

The sole scientific input is the pinned original order/coefficient/stratum
snapshot. No other study implementation or result register is imported.
The default and --check are read-only. --write writes this script's register.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE_SHA = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
LAYER = (1, -9, 16, -8)
FREE_Y = (4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)
FREE_W = (4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21)
NULL_W = (15, 17, 20, 22)
Y = sp.symbols('y0:26')
WEIGHT = sp.symbols('w0:26')
T = sp.symbols('T0:26')
A = sp.Symbol('a', positive=True)
SCALE = sp.Symbol('s', positive=True)
R = sp.Symbol('r', real=True)
G, U = sp.symbols('g u', positive=True)
TAU, W = sp.symbols('tau W')
NULL_SUBS = {WEIGHT[k]: 0 for k in NULL_W}
Z = tuple(Y[k] for k in FREE_Y) + tuple(WEIGHT[k] for k in FREE_W)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def equal(left, right=0, label='identity'):
    require(sp.cancel(sp.expand(left-right)) == 0, label)


def encoded(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2)+'\n').encode()


def text(expression):
    return sp.sstr(expression)


def coeffs(snapshot, n):
    order = set(map(tuple, snapshot['old_orders'][str(n)]))
    require(all(i != j and 0 <= i < n and 0 <= j < n for i, j in order), 'invalid strict order')
    require(all((i, k) in order for i, j in order for jj, k in order if j == jj), 'non-transitive order')
    geometric = {}
    for i, j in sorted(order):
        size = sum((i, k) in order and (k, j) in order for k in range(n))
        value = LAYER[size] if size < len(LAYER) else 0
        if value:
            geometric[i, j] = sp.Integer(value)
    archived = {(i, j): sp.Rational(c) for i, j, c in snapshot['old_coefficients'][str(n)]}
    require(set(archived) <= order, 'noncausal archived pair')
    return order, {'pure_BD': geometric, 'archived_pairs': archived}


def phi(n, coefficients):
    return 19*sum(WEIGHT[:n]) + sum(c*WEIGHT[j]*(Y[j]-Y[i])**2 for (i,j),c in coefficients.items())


def native(n, coefficients):
    return -sum(WEIGHT[:n])/2 - A*sum(c*WEIGHT[j]*(T[j]-T[i])**2 for (i,j),c in coefficients.items())/4


def old_gradient(coefficients):
    rows = []
    for k in FREE_Y:
        row = 0
        for (i,j),c in coefficients.items():
            if k == j:
                row += 2*c*WEIGHT[j]*(Y[j]-Y[i])
            elif k == i:
                row += 2*c*WEIGHT[j]*(Y[i]-Y[j])
        rows.append(sp.expand(row.subs(NULL_SUBS)))
    for k in FREE_W:
        rows.append(sp.expand(19+sum(c*(Y[j]-Y[i])**2 for (i,j),c in coefficients.items() if j == k)))
    return sp.Matrix(rows)


def generic_branch_checks():
    b,c,x,v,t,h = sp.symbols('B C x v t h')
    p = 18*x*x-2*b*x+c+19
    disc = b*b-18*(c+19)
    equal(18*p, (18*x-b)**2-disc, 'quadratic discriminant')
    chosen = (b+h)/18
    equal(sp.expand(p.subs(x,chosen)), (h*h-disc)/18, 'explicit root')
    q = v*p+W*(t-x)**2
    fx,fw = sp.diff(q,x),sp.diff(q,v)
    equal(fx,2*(v*(18*x-b)+W*(x-t)))
    equal(fw,p)
    equal(fx.subs(v,W*(t-x)/(18*x-b)),0,'clock inner elimination')
    ci,cj,yi,yj = sp.symbols('ci cj yi yj')
    qi,qj = ci*(R-yi),cj*(R-yj)
    ri,rj = qi/G,qj/G
    gi,gj = 18*ri-ci,18*rj-cj
    ui = U*ci/G-(W+18*U)*qi/G**2
    uj = U*cj/G-(W+18*U)*qj/G**2
    equal(ui, -W*ri/G-U*gi/G, 'u derivative quotient')
    equal(uj, -W*rj/G-U*gj/G, 'u derivative quotient')
    inner = sp.Matrix([[2*(18*U+W),2*G],[2*G,0]])
    inverse = sp.Matrix([[0,1/(2*G)],[1/(2*G),-(18*U+W)/(2*G**2)]])
    for entry in inner*inverse-sp.eye(2):
        equal(entry,0,'inner inverse')
    equal(inner.det(), -4*G**2, 'inner determinant')
    bi,bj = sp.Matrix([[-2*U*ci,-2*qi]]),sp.Matrix([[-2*U*cj,-2*qj]])
    equal((bi*inverse*bj.T)[0],2*U*(ci*qj+cj*qi)/G-2*(18*U+W)*qi*qj/G**2,'pair Schur correction')
    return {
        'quadratic_identity': '18*(18*r**2-2*B*r+C+19)=(18*r-B)**2-D',
        'D': 'B**2-18*(C+19)',
        'r': '(B+sqrt(D))/18',
        'g': 'sqrt(D)=18*r-B>0',
        'u': 'W*(tau-r)/g',
        'r_derivative': 'q_i/g, q_i=c_i*(r-y_i)',
        'g_derivative': '18*q_i/g-c_i',
        'u_derivative': 'u*c_i/g-(W+18*u)*q_i/g**2',
        'inner_pair_hessian': [[text(e) for e in row] for row in inner.tolist()],
        'inner_pair_inverse': [[text(e) for e in row] for row in inverse.tolist()],
        'inner_pair_determinant': '-4*D',
        'two_pair_determinant': '16*D**2',
        'cross_row_per_pair': '[-2*u*c_i,-2*q_i] for old clock i; [0,0] for old weight',
    }


def build(source):
    require(sp.__version__ == '1.14.0', 'this deterministic register uses SymPy 1.14.0')
    generic=generic_branch_checks()
    raw = source.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SOURCE_SHA, 'source hash differs')
    snap = json.loads(gzip.decompress(raw))
    require(tuple(snap['free_clock_sites_N23']) == FREE_Y, 'free clock mask differs')
    require(tuple(snap['free_weight_sites_N23']) == FREE_W, 'free weight mask differs')
    require(snap['density_constant'] == 19, 'normalization differs')
    require(tuple(snap['kernel_coefficients']) == LAYER, 'geometric layers differ')
    for state in snap['states'].values():
        require(all(state['w'][k] == ['0','0'] for k in NULL_W), 'old null stratum changed')
    order_old, kernels_old = coeffs(snap,23)
    require(len(order_old) == 161, 'old strict-order inventory differs')
    old_actions = {v:phi(23,k).subs(NULL_SUBS) for v,k in kernels_old.items()}
    old_F = {v:old_gradient(k) for v,k in kernels_old.items()}
    old_J = {v:f.jacobian(Z) for v,f in old_F.items()}
    for v in kernels_old:
        for k,z in enumerate(Z):
            equal(old_F[v][k],sp.diff(old_actions[v],z),'old action gradient')
    changed_old = [
        [i,j,str(kernels_old['pure_BD'].get((i,j),0)),str(kernels_old['archived_pairs'].get((i,j),0))]
        for i,j in sorted(set(kernels_old['pure_BD']) | set(kernels_old['archived_pairs']))
        if kernels_old['pure_BD'].get((i,j),0) != kernels_old['archived_pairs'].get((i,j),0)
    ]
    require(len(changed_old) == 6, 'six declared old modifications expected')
    records = {}
    checks = {'source_action_coordinate_identities':0,'source_free_gradient_identities':0,
              'original_density_flow_row_identities':0,
              'old_gradient_identities':52,'full_hessian_block_entries':0,
              'reduced_gradient_chain_rule_entries':0,'reduced_jacobian_chain_rule_entries':0,
              'schur_complement_entries':0,'jacobian_symmetry_entries':0}
    for n in (25,26):
        order,kernels = coeffs(snap,n)
        birth = tuple(range(23,n-1));nu=len(birth);terminal=n-1
        require(nu in (1,2), 'unexpected inner block')
        require({p for p in order if p[0]<23 and p[1]<23} == order_old,'old order not preserved')
        require(not any(i>=23 and j<23 for i,j in order),'old set not initial ideal')
        c = {i:kernels['pure_BD'].get((i,birth[0]),sp.Integer(0)) for i in range(23)}
        d = {i:kernels['pure_BD'].get((i,terminal),sp.Integer(0)) for i in range(23)}
        require(sum(c.values()) == 18,'wrong birth quadratic coefficient')
        require(all(kernels['pure_BD'].get((i,b),0)==c[i] for i in range(23) for b in birth),'inner rows differ')
        require(all(kernels['pure_BD'].get((b,terminal),0)==1 for b in birth),'new terminal coefficient differs')
        require(all((b,b2) not in order for b in birth for b2 in birth),'fictitious birth order')
        B=sum(c[i]*Y[i] for i in range(23));C=sum(c[i]*Y[i]**2 for i in range(23))
        D=sp.expand(B*B-18*(C+19));Rterminal=sum(d[i]*(TAU-Y[i])**2 for i in range(23))
        q={i:c[i]*(R-Y[i]) for i in range(23)}
        substitution={Y[terminal]:TAU,WEIGHT[terminal]:W}
        substitution.update({Y[b]:R for b in birth});substitution.update({WEIGHT[b]:U for b in birth})
        inner_variables=tuple(t for b in birth for t in (Y[b],WEIGHT[b]))
        inner_generic=sp.diag(*[sp.Matrix([[2*(18*U+W),2*G],[2*G,0]]) for _ in birth])
        inner_inverse=sp.diag(*[sp.Matrix([[0,1/(2*G)],[1/(2*G),-(18*U+W)/(2*G**2)]]) for _ in birth])
        cross=sp.zeros(26,2*nu)
        correction=sp.zeros(26,26)
        held_inner_correction=sp.zeros(26,26)
        for ii,i in enumerate(FREE_Y):
            held_inner_correction[ii,ii]=2*(nu*U*c[i]+W*d[i])
            for bindex in range(nu):
                cross[ii,2*bindex]=-2*U*c[i]
                cross[ii,2*bindex+1]=-2*q[i]
            for jj,j in enumerate(FREE_Y):
                diagonal=2*(W*d[i]+nu*U*c[i]) if ii==jj else 0
                correction[ii,jj]=diagonal-2*nu*U*(c[i]*q[j]+c[j]*q[i])/G+2*nu*(W+18*U)*q[i]*q[j]/G**2
        for variant,coefficients in kernels.items():
            require({p:v for p,v in coefficients.items() if p[0]<23 and p[1]<23} == kernels_old[variant], 'old coefficient restriction changed')
            require({p:v for p,v in coefficients.items() if p[1]>=23} == {p:v for p,v in kernels['pure_BD'].items() if p[1]>=23}, 'new action depends on old kernel variant')
            full_phi=phi(n,coefficients)
            native_scaled=native(n,coefficients).subs({T[k]:SCALE*Y[k] for k in range(n)}).subs(A,sp.Rational(2,19)/SCALE**2)
            equal(full_phi,-38*native_scaled,'native/raw action normalization')
            checks['source_action_coordinate_identities']+=1
            full_phi=full_phi.subs(NULL_SUBS)
            # Original archived certifier: densities first, then negative
            # half-clock gradients; variables clocks first, then weights.
            legacy_clock_sites=FREE_Y+birth
            legacy_weight_sites=FREE_W+birth
            for j in legacy_weight_sites:
                source_density=19+sum(cij*(Y[j]-Y[i])**2 for (i,jj),cij in coefficients.items() if jj==j)
                equal(source_density,sp.diff(full_phi,WEIGHT[j]),'original density row')
                checks['original_density_flow_row_identities']+=1
            for k in legacy_clock_sites:
                source_flow=sum(cij*WEIGHT[j]*(Y[j]-Y[k]) for (i,j),cij in coefficients.items() if i==k)
                source_flow-=sum(cij*WEIGHT[k]*(Y[k]-Y[i]) for (i,j),cij in coefficients.items() if j==k)
                equal(source_flow.subs(NULL_SUBS),-sp.diff(full_phi,Y[k])/2,'original negative half-clock row')
                checks['original_density_flow_row_identities']+=1
            F=sp.Matrix(old_F[variant])
            for ii,i in enumerate(FREE_Y):
                F[ii]+=2*nu*U*c[i]*(Y[i]-R)+2*W*d[i]*(Y[i]-TAU)
            for k,z in enumerate(Z):
                equal(F[k],sp.diff(full_phi,z).subs(substitution,simultaneous=True),'full/reduced gradient')
                checks['source_free_gradient_identities']+=1
            for b in birth:
                equal(sp.diff(full_phi,Y[b]).subs(substitution,simultaneous=True),2*(U*(18*R-B)+W*(R-TAU)),'actual new clock equation')
                equal(sp.diff(full_phi,WEIGHT[b]).subs(substitution,simultaneous=True),19+18*R**2-2*B*R+C,'actual new weight equation')
            reduced_phi=old_actions[variant]+W*(19+Rterminal+nu*(TAU-R)**2)
            for kk,z in enumerate(Z):
                if kk<len(FREE_Y):
                    i=FREE_Y[kk]
                    derivative=sp.diff(reduced_phi,z)+sp.diff(reduced_phi,R)*q[i]/G
                else:
                    derivative=sp.diff(reduced_phi,z)
                equal(derivative,F[kk].subs(U,W*(TAU-R)/G),'reduced action chain rule')
                checks['reduced_gradient_chain_rule_entries']+=1
            jacobian=old_J[variant]+correction
            for ii,fi in enumerate(F):
                for jj,zj in enumerate(Z):
                    derivative=sp.diff(fi,zj)
                    if jj<len(FREE_Y):
                        j=FREE_Y[jj]
                        rj=q[j]/G
                        uj=U*c[j]/G-(W+18*U)*q[j]/G**2
                        derivative+=sp.diff(fi,R)*rj+sp.diff(fi,U)*uj
                    equal(derivative,jacobian[ii,jj],'complete reduced Jacobian')
                    checks['reduced_jacobian_chain_rule_entries']+=1
                    equal(jacobian[ii,jj],jacobian[jj,ii],'Jacobian symmetry')
                    checks['jacobian_symmetry_entries']+=1
            Ablock=sp.hessian(full_phi,Z).subs(substitution,simultaneous=True)
            Bblock=sp.Matrix([sp.diff(full_phi,z) for z in Z]).jacobian(inner_variables).subs(substitution,simultaneous=True)
            Cblock=sp.hessian(full_phi,inner_variables).subs(substitution,simultaneous=True)
            for left,right in [(Ablock,old_J[variant]+held_inner_correction),(Bblock,cross),(Cblock,inner_generic.subs(G,18*R-B))]:
                for entry in left-right:
                    equal(entry,0,'original complete Hessian block')
                    checks['full_hessian_block_entries']+=1
            schur=Ablock-cross*inner_inverse*cross.T
            for entry in jacobian-schur:
                equal(entry,0,'Schur complement identity')
                checks['schur_complement_entries']+=1
            records[f'N{n}/{variant}']={
                'N':n,'kernel':variant,'inner_pair_count':nu,
                'new_incomparable_sites':list(birth),'terminal_site':terminal,
                'c':{str(i):str(v) for i,v in c.items()},'d':{str(i):str(v) for i,v in d.items()},
                'B':text(B),'C':text(C),'D':text(D),'R_terminal':text(Rterminal),
                'reduced_objective':text(reduced_phi),
                'equation_labels':[f'dQ_d{z}' for z in Z],
                'equations':[text(e) for e in F],
                'jacobian_labels':[str(z) for z in Z],
                'jacobian':[[text(e) for e in row] for row in jacobian.tolist()],
                'jacobian_shape':[26,26],
                'inner_hessian_determinant': '-4*D' if nu==1 else '16*D**2',
                'schur_verified_entries':26*26,
                'old_free_weight_equations_unchanged':True,
                'old_weight_weight_jacobian_zero':True,
                'original_full_variable_order':[str(Y[k]) for k in legacy_clock_sites]+[str(WEIGHT[k]) for k in legacy_weight_sites],
                'original_full_row_order':[f'density_w{k}' for k in legacy_weight_sites]+[f'flow_y{k}' for k in legacy_clock_sites],
                'symmetric_full_variable_order':[str(z) for z in Z+inner_variables],
                'equations_and_jacobian_status':'EXACT_IDENTITIES_ON_ADMISSIBLE_BRANCH',
            }
    weight21_index=len(FREE_Y)+FREE_W.index(21)
    kernel_difference=old_F['pure_BD'][weight21_index]-old_F['archived_pairs'][weight21_index]
    equal(kernel_difference,-100*(Y[21]-Y[22])**2,'old weight21 kernel separation')
    require(checks['source_free_gradient_identities']==104,'gradient check count')
    require(checks['schur_complement_entries']==2704,'Jacobian check count')
    require(checks['full_hessian_block_entries']==3056,'full block check count')
    require(checks['original_density_flow_row_identities']==116,'original certifier row count')
    return {
        'schema':'native_reduced_gluing_theory_v0_1',
        'status':'PASS_EXACT_REDUCED_EQUATIONS_AND_SCHUR_IDENTITIES',
        'source_sha256':SOURCE_SHA,'source_internal_commit':snap['source_commit'],
        'sympy_version':sp.__version__,
        'normalization':{
            'native_action':'S=-sum(w)/2-a*sum(kappa_ij*w_j*(T_j-T_i)**2)/4, up to T,w-independent terms',
            'coordinate_scale':'T=s*y; s>0; s**2=2/(19*a); a held during variations',
            'objective':'Q=-38*S(s*y,w)=19*sum(w)+sum(kappa_ij*w_j*(y_j-y_i)**2)',
            'free_coordinate_map':'z_native=L*z_raw, L=diag(s*I15,I11)',
            'native_gradient':'grad_native S=-(1/38)*L**(-T)*F',
            'native_jacobian':'H_native S=-(1/38)*L**(-T)*J*L**(-1)',
            'original_reduced_residual':'R_original=[F_weight, -F_clock/2]; original row order density11 then flow15; original variable order clock15 then weight11',
            'original_reduced_row_transform':'R_original=S*F, S=[[0_(11x15),I11],[-I15/2,0_(15x11)]]; J_original=S*J',
            'original_full_transform':'Let V permute symmetric_full_variable_order to original_full_variable_order and S_N=[[0,I_(11+nu)],[-I_(15+nu)/2,0]]. Then R_original=S_N*V*grad(Q); J_original=S_N*V*H_Q*transpose(V). Row scaling and column permutation are not a symmetric congruence.',
        },
        'variables':{
            'free_old_clocks':list(FREE_Y),'free_old_weights':list(FREE_W),
            'free_vector':[str(z) for z in Z],
            'held_old_clocks':[i for i in range(23) if i not in FREE_Y],
            'held_old_weights':[i for i in range(23) if i not in FREE_W],
            'held_old_zero_weights':list(NULL_W),
            'zero_weight_clocks_remain_free':True,
            'held_terminal_parameters':['tau','W'],
            'terminal_tau_and_old_y7_are_independent_held_slots_even_when_equal_in_archive':True,
        },
        'admissibility':{
            'conditions':['a>0','s>0','W>0','all161oldstrictorderrelations','D>0','max(y4,y5,y6,y21)<r<tau','originaloldweightstratum'],
            'all_old_strict_relations':[list(p) for p in sorted(order_old)],
            'inner_solution_unique':True,
            'branch_boundaries_not_included':['D=0','r=maximal_old_predecessor','r=tau','W=0'],
        },
        'old_coefficients':{v:[[i,j,str(c)] for (i,j),c in sorted(k.items())] for v,k in kernels_old.items()},
        'six_old_kernel_modifications_pure_then_archived':changed_old,
        'generic_branch_certificates':generic,
        'families':records,
        'cross_kernel_certificate':{
            'label':'free_old_weight21',
            'identity':'F_pure_w21-F_archived_w21=-100*(y21-y22)**2',
            'scope':'Exact for both N and all terminal data. This alone does not exclude a pure-kernel solution at different old data; interval exclusions require actual residual bounds.',
        },
        'certificate_transfer':{
            'full_box':'X_old x X_new, with held parameter p fixed in the certified parameter set P',
            'reduced_preimage':'U_red(p)={z in X_old : branch admissible and u_star(z,p) in X_new}',
            'bijection':'z -> (z,u_star(z,p)) between zeros of F_red on U_red(p) and admissible full free-gradient zeros in X_old x X_new',
            'uniform_parameters':'A valid original forall-p certificate transfers pointwise for the same quantified parameter set P.',
            'uniqueness_scope':'Original full-box uniqueness transfers only to U_red(p), not automatically to all X_old.',
            'extra_requirement_for_full_projection_uniqueness':'Need u_star(X_old,p) subset X_new (uniformly if parameters vary), or an independent exclusion/uniqueness proof outside U_red(p). Componentwise overlap is insufficient.',
            'conditional_full_neumann_certificate':'If an independently verified original full-box certificate has positive original variable radii D_rho=diag(rho_i) and proves ||D_rho**(-1)*(I-R*J_original_full(x,p))*D_rho||_infinity<1 uniformly on X_old x X_new and its held parameter set P, then J_original_full is invertible there. No assumption that R is an exact inverse is needed.',
            'conditional_reduced_nonsingularity':'The invertible original row/variable transforms and invertible actual new inner block imply that J_reduced is nonsingular at every admissible lift lying in the original certified full box, in particular at each certified root, for the same held parameters. This does not automatically cover the whole old projection box.',
            'conditional_nonsingularity_proof':'J_original_full*v=0 would force [D_rho**(-1)*(I-R*J_original_full)*D_rho]*(D_rho**(-1)*v)=D_rho**(-1)*v, contradicting the strict weighted norm bound for nonzero v. Transform to symmetric Hessian, then invertible block elimination gives diag(J_reduced,C_inner).',
            'no_new_existence_certificate_computed_here':True,
        },
        'check_counts':checks,
        'full_reduced_jacobian_nonsingularity':'NOT_ASSERTED_BY_INNER_BLOCK_INVERTIBILITY',
        'new_root_search':'NOT_RUN','subdivision_search':'NOT_RUN',
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
        'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path)
    parser.add_argument('--output',type=Path,default=HERE/'Theorieregister.json')
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--check',action='store_true')
    args=parser.parse_args()
    if args.source is None:
        options=[HERE.parent/'quellen/Stationaritaetsdaten.json.gz',HERE/'quellen/Stationaritaetsdaten.json.gz']
        args.source=next((p for p in options if p.is_file()),None)
        require(args.source is not None,'provide --source with the pinned snapshot path')
    result=build(args.source)
    data=encoded(result)
    if args.write:
        args.output.write_bytes(data)
    else:
        require(args.output.read_bytes()==data,'theory register not reproduced byte-for-byte')
    print(json.dumps({'status':result['status'],'families':len(result['families']),
        'equations':104,'jacobian_entries':2704,'source_hessian_block_checks':3056,
        'certificate_transfer_scope':'ADMISSIBLE_PREIMAGE_OF_ORIGINAL_FULL_BOX',
        'sha256':hashlib.sha256(data).hexdigest()},sort_keys=True))


if __name__ == '__main__':
    main()

"""Independent, fixed-budget rational boundary-response audit.

Reuses only the *previous* independent audit's Fraction interval and formal
polynomial implementation, with a pinned code hash. No new theory/numerical
module or result is imported as the calculation basis.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import permutations
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PRIOR = ROOT / "quellen/vorstudie"
ORIGINAL = PRIOR / "quellen/vorstudie"
PLAN = "318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257"
ARITHMETIC = "08d694af1a467b2db2564347fcf9873523aee32e122c635a0a165772c9fd2792"
OLD_CODE = "8b314bcf7ad56b1358a918347b17176817cc17d105be93ae94769ac9a0fbfbc9"
BITS = 256
GRID = 1 << BITS
ROWS = ("y0", "y1", "y2", "y3")
COLS = ("y7", "y8", "y9", "y10", "w7", "w8", "w9", "w10", "tau", "W")


def load_previous():
    path = PRIOR / "audit_unabhaengig/unabhaengig_pruefen.py"
    assert sha256(path.read_bytes()).hexdigest() == OLD_CODE
    spec = importlib.util.spec_from_file_location("pinned_previous_independent_covectors", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


old = load_previous()
I = old.Interval


def canonical(obj):
    return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",", ":")).encode()


def read(path):
    return json.loads(Path(path).read_bytes())


def ceilq(q):
    return -((-q.numerator)//q.denominator)


def quantize(q):
    return ((q.lo*GRID).numerator//(q.lo*GRID).denominator,ceilq(q.hi*GRID))


def quant_matrix(a):
    return [[quantize(x) for x in row] for row in a]


def data(a):
    return [[[str(F(lo,GRID)),str(F(hi,GRID))] for lo,hi in row] for row in a]


def mhash(a):
    return sha256(canonical(data(a))).hexdigest()


def dmul(a,b):
    """Integer endpoint dot sums, then exactly one outward grid rounding."""
    cols = list(zip(*b,strict=True))
    out=[]
    for row in a:
        line=[]
        for col in cols:
            lo=hi=0
            for (al,ah),(bl,bh) in zip(row,col,strict=True):
                products=(al*bl,al*bh,ah*bl,ah*bh)
                lo+=min(products);hi+=max(products)
            line.append((lo//GRID,-((-hi)//GRID)))
        out.append(line)
    return out


def isum(a,b):
    return [[(al+bl,ah+bh) for (al,ah),(bl,bh) in zip(x,y,strict=True)]
            for x,y in zip(a,b,strict=True)]


def iprod(a,b):
    cols=list(zip(*b,strict=True))
    return [[sum((x*y for x,y in zip(row,col,strict=True)),I()) for col in cols] for row in a]


def symbolic_residuals(snapshot,n,cert):
    """Original D/G polynomials built directly from causal pair terms."""
    yn=lambda i:"tau" if i==n-1 else f"y{i}"
    wn=lambda i:"W" if i==n-1 else f"w{i}"
    out=[]
    for kind,site in cert["residual_order"]:
        poly={}
        if kind=="D":old.add_term(poly,[],F(19))
        for a,b,k0 in snapshot["old_coefficients"][str(n)]:
            k=F(k0)
            if kind=="D" and b==site:
                old.add_term(poly,[yn(b),yn(b)],k)
                old.add_term(poly,[yn(a),yn(b)],-2*k)
                old.add_term(poly,[yn(a),yn(a)],k)
            elif kind=="G" and site in (a,b) and b not in old.ZERO:
                sign=1 if site==a else -1
                old.add_term(poly,[wn(b),yn(b)],sign*k)
                old.add_term(poly,[wn(b),yn(a)],-sign*k)
        out.append(poly)
    return out


def structural_checks(snapshot,certificates):
    result={"families":{},"negative_controls":{}}
    for n in (25,26):
        cert=certificates[f"N{n}_heavy_20"]
        z=[f"{key}{site}" for key,site in cert["variable_order"]]
        variables=z+list(old.BOUNDARY)
        q=old.full_polynomial(snapshot,n)
        gradients={name:old.derivative(q,name) for name in variables}
        h=[[old.derivative(gradients[a],b) for b in variables] for a in variables]
        size=len(z);index={v:i for i,v in enumerate(variables)}
        f=symbolic_residuals(snapshot,n,cert)
        j=[[old.derivative(row,col) for col in z] for row in f]
        rows=[]
        for kind,site in cert["residual_order"]:
            rows.append((z.index(f"{'w' if kind=='D' else 'y'}{site}"),F(1) if kind=='D' else F(-1,2)))
        expected=[[{m:c*scale for m,c in h[row][col].items()} for col in range(size)] for row,scale in rows]
        assert j==expected
        assert all(h[i][j]==h[j][i] for i in range(len(variables)) for j in range(len(variables)))
        clock_columns=[i for i,name in enumerate(variables) if name.startswith('y') or name=='tau']
        assert len(clock_columns)==n
        for row in h:
            shifted={}
            for col in clock_columns:old.add_poly(shifted,row[col])
            assert not shifted
        for wi in (f"w{i}" for i in range(4)):
            assert all(not h[index[wi]][index[v]] for v in z+list(COLS))
        # Exact source-polynomial witness: A and J do not commute. Thus the
        # preconditioner cannot be moved across the inverse/Neumann factor.
        sparse=[[(i,F(v)) for i,v in row] for row in cert['rational_preconditioner']]
        dense=[[F(0) for _ in range(size)] for _ in range(size)]
        for i,row in enumerate(sparse):
            for col,v in row:dense[i][col]=v
        witness=None
        for a in range(size):
            for b in range(size):
                aj={};ja={}
                for k in range(size):
                    if dense[a][k]:old.add_poly(aj,j[k][b],dense[a][k])
                    if dense[k][b]:old.add_poly(ja,j[a][k],dense[k][b])
                if aj!=ja:
                    witness=[a,b];break
            if witness is not None:break
        assert witness is not None
        wrong_j=h[:size]
        assert j!=[row[:size] for row in wrong_j]
        omitted=[]
        for row in h:
            shifted={}
            for col in clock_columns:
                if variables[col]!='tau':old.add_poly(shifted,row[col])
            omitted.append(shifted)
        assert any(omitted)
        # An actual early-weight derivative gives a fixed exact factor bridge.
        example=h[index['w1']][index['y1']]
        normalized={m:c/F(38) for m,c in example.items()}
        assert example and example!=normalized
        result['families'][f'N{n}']={
            'free_order':z,'boundary_order':list(old.BOUNDARY),
            'original_residual_order':cert['residual_order'],
            'L_rows_source_column_and_factor':[[i,str(s)] for i,s in rows],
            'full_hessian_dimension':len(variables),
            'original_J_to_Hzz_entries':size*size,
            'symmetric_full_hessian_entries':len(variables)**2,
            'full_clock_shift_rows':len(variables),
            'early_weight_zero_free_entries':4*size,
            'early_weight_zero_late_entries':40,
            'noncommuting_AJ_JA_polynomial_witness':witness,
            'schur_symmetry':'H symmetric and Hzz invertible imply R symmetric',
            'schur_shift':'Hzz uz+Hzb ub=0 and Hbz uz+Hbb ub=0 imply (Hbb-Hbz Hzz^-1 Hzb)ub=0; ub has nine clock entries including tau',
            'early_weight_late_response':'H_wI,z=0 and H_wI,C=0 imply exact zero response to all ten later/terminal arguments',
        }
        result['negative_controls'][f'N{n}']={
            'wrong_J_equals_Hzz_rejected':True,
            'omitted_tau_in_shift_rejected':True,
            'missing_factor_1_over_38_rejected':True,
            'A_moved_across_neumann_factor_rejected_by_noncommutation':True,
        }
    return result


def hessian(box,edges,variables,n):
    """Full Hessian assembled from the raw quadratic pair action."""
    ix={v:i for i,v in enumerate(variables)}
    yn=lambda i:'tau' if i==n-1 else f'y{i}'
    wn=lambda i:'W' if i==n-1 else f'w{i}'
    size=len(variables);h=[[I() for _ in range(size)] for _ in range(size)]
    y,w=box['y'],box['w']
    for a,b,k in edges:
        ia,ib=ix[yn(a)],ix[yn(b)]
        mass=2*k*w[b]
        h[ia][ia]=h[ia][ia]+mass;h[ib][ib]=h[ib][ib]+mass
        h[ia][ib]=h[ia][ib]-mass;h[ib][ia]=h[ib][ia]-mass
        if wn(b) in ix:
            iw=ix[wn(b)];clock=2*k*(y[b]-y[a])
            h[ia][iw]=h[ia][iw]-clock;h[iw][ia]=h[iw][ia]-clock
            h[ib][iw]=h[ib][iw]+clock;h[iw][ib]=h[iw][ib]+clock
    return h


def determinant4(a):
    # Values are dyadic integers divided by GRID. All 24 products are exact;
    # total endpoints share denominator GRID**4, with no intermediate rounding.
    lo=hi=0
    for p in permutations(range(4)):
        pl=ph=1
        for i,j in enumerate(p):
            al,ah=a[i][j];v=(pl*al,pl*ah,ph*al,ph*ah);pl,ph=min(v),max(v)
        sign=-1 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2 else 1
        if sign>0:lo+=pl;hi+=ph
        else:lo-=ph;hi-=pl
    return [str(F(lo,GRID**4)),str(F(hi,GRID**4))]


def one_case(name,snapshot,cert,prior_register):
    n=int(name.split('_')[0][1:]);z=[f'{key}{site}' for key,site in cert['variable_order']]
    variables=z+list(old.BOUNDARY);ix={v:i for i,v in enumerate(variables)};size=len(z)
    # Replay exactly the old five-step schedule using the earlier independent
    # implementation; do not load new scientific results as computation input.
    original=old.audit_case(name,snapshot,cert)
    box=original['box'];d=list(map(F,cert['original_radii']));q=F(cert['contraction_upper'])
    assert F(prior_register['cases'][name]['original_contraction_upper'])==q
    assert 0<=q<1
    for key in ('y','w'):
        assert [v.data() for v in box[key]]==prior_register['cases'][name]['final_state'][key]
    a=[[(j,F(v)) for j,v in row] for row in cert['rational_preconditioner']]
    edges=[(i,j,F(k)) for i,j,k in snapshot['old_coefficients'][str(n)]]
    _,jac=old.full_rows(box,edges,cert['variable_order'],cert['residual_order'])
    h=hessian(box,edges,variables,n)
    assert all(h[i][j].data()==h[j][i].data() for i in range(len(h)) for j in range(len(h)))
    mapping=[(z.index(f"{'w' if kind=='D' else 'y'}{i}"),F(1) if kind=='D' else F(-1,2)) for kind,i in cert['residual_order']]
    for row,(origin,scale) in enumerate(mapping):
        for col in range(size):assert jac[row][col].data()==(h[origin][col]*scale).data(),(name,row,col)
    # K=L H_zB, in the original residual order.
    k=[[h[origin][ix[v]]*scale for v in COLS] for origin,scale in mapping]
    cols=list(zip(*jac,strict=True))
    m_exact=[[(I(int(i==j))-old.sparse_dot(row,col))*(d[j]/d[i]) for j,col in enumerate(cols)] for i,row in enumerate(a)]
    actual_norm=max(sum(v.mag() for v in row) for row in m_exact)
    assert actual_norm<=q,(name,str(actual_norm),str(q))
    c_exact=[[h[ix[v]][j]*d[j] for j in range(size)] for v in ROWS]
    kcols=list(zip(*k,strict=True))
    v_exact=[[old.sparse_dot(row,col)/d[i] for col in kcols] for i,row in enumerate(a)]
    b_exact=[[h[ix[r]][ix[c]] for c in COLS] for r in ROWS]
    m,c,v,b0=map(quant_matrix,(m_exact,c_exact,v_exact,b_exact))
    t=v;s=v;term_hashes=[mhash(t)]
    for _ in range(8):
        t=dmul(m,t);term_hashes.append(mhash(t));s=isum(s,t)
    product=dmul(c,s)
    core=[[( (bl-ph)//38,-((-(bh-pl))//38)) for (bl,bh),(pl,ph) in zip(br,pr,strict=True)] for br,pr in zip(b0,product,strict=True)]
    cn=[F(sum(max(abs(lo),abs(hi)) for lo,hi in row),GRID) for row in c]
    vn=[F(max(max(abs(lo),abs(hi)) for lo,hi in col),GRID) for col in zip(*v,strict=True)]
    remainder=q**9/(1-q)
    epsilon=[[ceilq(x*remainder*y*GRID/F(38)) for y in vn] for x in cn]
    answer=[[(lo-e,hi+e) for (lo,hi),e in zip(row,erow,strict=True)] for row,erow in zip(core,epsilon,strict=True)]
    det=determinant4([row[:4] for row in answer]);dl,dh=map(F,det)
    status='UNIFORM_RANK_FOUR' if dl>0 or dh<0 else 'OPEN'
    source_state={key:[x.data() for x in box[key]] for key in ('y','w')}
    return {
        'free_order':z,'original_residual_order':cert['residual_order'],
        'original_q':str(q),'original_D':list(map(str,d)),
        'original_preconditioner_sha256':sha256(canonical(cert['rational_preconditioner'])).hexdigest(),
        'source_final_fields_sha256':sha256(canonical(source_state)).hexdigest(),
        'five_steps_replayed':5,'source_original_contraction_replayed':True,
        'original_J_to_Hzz_interval_entries':size*size,
        'full_hessian_dimension':len(h),
        'actual_M_interval_norm_upper':str(actual_norm),
        'rounded_M_interval_norm_upper':str(F(max(sum(max(abs(lo),abs(hi)) for lo,hi in row) for row in m),GRID)),
        'rounded_C_row_norms':list(map(str,cn)),'rounded_V_column_norms':list(map(str,vn)),
        'neumann_remainder_norm':str(remainder),
        'matrix_sha256':{'M':mhash(m),'C':mhash(c),'V':mhash(v),'B0':mhash(b0),'S8':mhash(s),'CS8':mhash(product),'core':mhash(core)},
        'nine_term_sha256':term_hashes,
        'epsilon_bounds':[[str(F(e,GRID)) for e in row] for row in epsilon],
        'response_bounds':data(answer),'minor_bounds':det,'minor_status':status,
    }


def run():
    assert sha256((ROOT/'Pruefplan.md').read_bytes()).hexdigest()==PLAN
    assert sha256((ROOT/'Implementationsfestlegung.md').read_bytes()).hexdigest()==ARITHMETIC
    for item in read(HERE/'Quellen.json')['files']:
        blob=(ROOT/item['path']).read_bytes()
        assert len(blob)==item['bytes'] and sha256(blob).hexdigest()==item['sha256']
    snapshot,certs=old.inputs(ORIGINAL)
    prior_register=read(PRIOR/'audit_intervalle/Intervallregister.json')
    structures=structural_checks(snapshot,certs)
    cases={}
    for name,cert in sorted(certs.items()):
        cases[name]=one_case(name,snapshot,cert,prior_register)
        print('independent response',name,cases[name]['minor_status'],flush=True)
    return {'schema':'independent_boundary_response_v0_1','source_commit':'c33e9d85711ee13654dcc49cbf4957b2d3f1df43',
        'plan_sha256':PLAN,'implementation_freeze_sha256':ARITHMETIC,'grid_bits':BITS,
        'reused_previous_independent_code_sha256':OLD_CODE,'rows':list(ROWS),'columns':list(COLS),
        'structural_checks':structures,'cases':cases,
        'counts':{'cases':32,'response_intervals':1280,'fixed_minor_determinants':32,
                  'replayed_image_steps':160,'neumann_terms_per_case':9,
                  'original_J_Hzz_interval_entry_checks':sum(x['original_J_to_Hzz_interval_entries'] for x in cases.values()),
                  'minor_statuses':dict(Counter(x['minor_status'] for x in cases.values()))},
        'scope':'Only fixed 32 archived_pairs cases and frozen 4x10 block; no extra refinement, parameter values or minor selection.',
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
        'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED','retarded_dynamics':'NOT_DERIVED'}


def compare_formal_matrix(reported,expected,row_labels,column_labels):
    assert reported['shape']==[len(expected),len(expected[0])]
    assert reported['row_labels']==row_labels and reported['column_labels']==column_labels
    actual={}
    for entry in reported['nonzero_polynomials']:
        key=(entry['row'],entry['column']);assert key not in actual
        assert 0<=key[0]<len(expected) and 0<=key[1]<len(expected[0])
        actual[key]=old.polynomial_from_terms(entry['terms'])
        assert actual[key]
    for i,row in enumerate(expected):
        for j,value in enumerate(row):assert value==actual.get((i,j),{}),(i,j)
    return len(expected)*len(expected[0])


def cross_checks(result):
    """Read other roles only after own independent scientific calculation."""
    numerical_path=ROOT/'audit_intervalle/Antwortregister.json'
    theory_path=ROOT/'audit_theorie/Theorieregister.json'
    numeric=read(numerical_path);theory=read(theory_path)
    assert result['rows']==list(ROWS) and result['columns']==list(COLS)
    snapshot,certificates=old.inputs(ORIGINAL)
    counts={'response_intervals':0,'fixed_minor_determinants':0,'neumann_term_hashes':0,
            'matrix_hashes':0,'tail_norms':0,'epsilon_bounds':0,'source_preconditioners':0,
            'formal_hessian_block_entries':0,'formal_residual_jacobian_entries':0,
            'formal_boundary_residual_derivatives':0,'exact_L_inverse_entries':0}
    keys={'M':'M','C':'C','V':'V','B0':'B0','S8':'sum_T0_through_T8','CS8':'rounded_C_times_sum','core':'core_K'}
    for name,a in result['cases'].items():
        b=numeric['cases'][name]
        assert a['response_bounds']==b['response_bounds'],(name,'response')
        assert a['minor_bounds']==b['minor_bounds'] and a['minor_status']==b['minor_status'],(name,'minor')
        assert a['original_q']==b['original_q'] and a['original_D']==b['original_radii_D']
        assert a['original_preconditioner_sha256']==b['original_preconditioner_sha256']
        assert a['neumann_remainder_norm']==b['neumann_remainder_norm']
        assert a['epsilon_bounds']==b['epsilon_grid_upper']
        assert a['nine_term_sha256']==b['neumann_term_sha256']
        assert a['rounded_C_row_norms']==b['C_row_l1_upper']
        assert a['rounded_V_column_norms']==b['V_column_linf_upper']
        assert a['actual_M_interval_norm_upper']==b['actual_M_interval_norm_upper']
        assert a['rounded_M_interval_norm_upper']==b['rounded_M_interval_norm_upper']
        for key,other in keys.items():assert a['matrix_sha256'][key]==b['matrix_sha256'][other]
        assert b['additional_image_steps']==0 and b['new_roots']==0 and b['new_parameter_points']==0
        counts['response_intervals']+=40;counts['fixed_minor_determinants']+=1
        counts['neumann_term_hashes']+=9;counts['matrix_hashes']+=7;counts['tail_norms']+=1
        counts['epsilon_bounds']+=40;counts['source_preconditioners']+=1
    assert theory['plan_sha256']==PLAN and theory['arithmetic_addendum_sha256']==ARITHMETIC
    for n in (25,26):
        cert=certificates[f'N{n}_heavy_20'];z=[f'{key}{site}' for key,site in cert['variable_order']]
        boundary=list(old.BOUNDARY);variables=z+boundary
        poly=old.full_polynomial(snapshot,n)
        grad={v:old.derivative(poly,v) for v in variables}
        family=theory['families'][f'N{n}']
        for block,row_labels,column_labels in (('Hzz',z,z),('Hzb',z,boundary),('Hbz',boundary,z),('Hbb',boundary,boundary)):
            expected=[[old.derivative(grad[r],c) for c in column_labels] for r in row_labels]
            counts['formal_hessian_block_entries']+=compare_formal_matrix(family['blocks'][block],expected,row_labels,column_labels)
        residues=symbolic_residuals(snapshot,n,cert)
        labels=[f"{'density_w' if kind=='D' else 'flow_y'}{site}" for kind,site in cert['residual_order']]
        # Verify the explicit original residual labels and the full rational
        # derivative matrices, with no silent row reinterpretation.
        reported_labels=family['original_residual_map']['J']['row_labels']
        assert reported_labels==labels==family['original_residual_map']['row_order']
        expected=[[old.derivative(r,c) for c in z] for r in residues]
        counts['formal_residual_jacobian_entries']+=compare_formal_matrix(family['original_residual_map']['J'],expected,reported_labels,z)
        expected_b=[[old.derivative(r,c) for c in boundary] for r in residues]
        counts['formal_boundary_residual_derivatives']+=compare_formal_matrix(family['original_residual_map']['J_b'],expected_b,reported_labels,boundary)
        L=list(map(lambda row:list(map(F,row)),family['original_residual_map']['L']))
        inv=list(map(lambda row:list(map(F,row)),family['original_residual_map']['inverse_L']))
        size=len(z)
        expected_l=[[F(0) for _ in range(size)] for _ in range(size)]
        for row,(kind,site) in enumerate(cert['residual_order']):
            expected_l[row][z.index(f"{'w' if kind=='D' else 'y'}{site}")]=F(1) if kind=='D' else F(-1,2)
        assert L==expected_l
        assert all(sum(L[i][k]*inv[k][j] for k in range(size))==int(i==j) for i in range(size) for j in range(size))
        counts['exact_L_inverse_entries']+=size*size
    return {'status':'PASS','exact_matches':counts,
            'independent_register_sha256':sha256((HERE/'Unabhaengiges_Register.json').read_bytes()).hexdigest(),
            'numeric_register_sha256':sha256(numerical_path.read_bytes()).hexdigest(),
            'theory_register_sha256':sha256(theory_path.read_bytes()).hexdigest(),
            'independence_limit':'New calculations use pinned original data and explicitly reused prior independent code; no new other-role result is a scientific calculation input.'}


def main():
    if not __debug__:raise RuntimeError('Assertions must be active.')
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');parser.add_argument('--check',action='store_true')
    parser.add_argument('--only-cross-check',action='store_true',help='Compare previously generated registers only; not a full numerical replay')
    args=parser.parse_args();assert not(args.write and args.check)
    path=HERE/'Unabhaengiges_Register.json'
    if args.only_cross_check:result=read(path)
    else:
        result=run()
        if args.write:path.write_text(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
        else:assert read(path)==result,'Independent response replay mismatch'
    checks=cross_checks(result)
    summary={'counts':result['counts'],'cross_checks':checks,'negative_controls':result['structural_checks']['negative_controls'],
             'open_cases':[name for name,row in result['cases'].items() if row['minor_status']=='OPEN'],
             'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}
    if args.write:(HERE/'SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
    else:assert read(HERE/'SUMMARY.json')==summary,'Independent summary replay mismatch'
    print(json.dumps(result['counts'],sort_keys=True))
    print(json.dumps(checks,sort_keys=True))


if __name__=='__main__':main()

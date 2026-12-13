"""Derive the two actual mixed boundary systems from the pinned full action.

SymPy differentiation is the primary route. The full Hessian, original F,
original J and boundary Jacobians are checked against the unchanged previous
theory register. No scientific implementation from a prior/parallel study is
imported. Default/--check reproduces the deterministic register read-only.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from functools import lru_cache
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Python -O is unsupported.')
sys.dont_write_bytecode = True
import sympy as sp
from quellen_pruefen import verify, PLAN_SHA, SOURCE_COMMIT

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT/'quellen/vorstudie'
RAW = SOURCE/'quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz'
RAW_SHA = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
OLD_THEORY = SOURCE/'quellen/vorstudie/audit_theorie/Theorieregister.json'
EARLY = (0,1,2,3)
LATE = (7,8,9,10)
NULL = (15,17,20,22)
OLD_Y = (4,5,6,11,12,13,14,15,16,17,18,19,20,21,22)
OLD_W = (4,5,6,11,12,13,14,16,18,19,21)
Y = sp.symbols('y0:26')
WEIGHTS = sp.symbols('w0:26')
TAU, W = sp.symbols('tau W')
PBAR = sp.symbols('pbar0:4')
E = tuple(Y[i] for i in EARLY)
LATE_Y = tuple(Y[i] for i in LATE)
C = tuple(WEIGHTS[i] for i in EARLY+LATE)+(TAU,W)
BOUNDARY = E+tuple(WEIGHTS[i] for i in EARLY)+LATE_Y+tuple(WEIGHTS[i] for i in LATE)+(TAU,W)


def encoded(value):
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()


def exact(a,b,label):
    assert sp.expand(a-b)==0, label


def matrix_equal(a,b,label,counts=None):
    assert a.shape==b.shape,(label,a.shape,b.shape)
    for i in range(a.rows):
        for j in range(a.cols):
            exact(a[i,j],b[i,j],f'{label}[{i},{j}]')
    if counts is not None:
        counts[label]+=a.rows*a.cols


def polynomial(expression):
    expression=sp.expand(expression)
    variables=sorted(expression.free_symbols,key=str)
    if not variables:
        return [] if expression==0 else [{'coefficient':str(expression),'powers':[]}]
    terms=[]
    for powers,coefficient in sp.Poly(expression,*variables,domain=sp.QQ).terms():
        monomial=[[str(v),int(power)] for v,power in zip(variables,powers) if power]
        terms.append({'coefficient':str(coefficient),'powers':monomial})
    return sorted(terms,key=lambda t:tuple((v,p) for v,p in t['powers']))


def matrix_record(matrix,rows,columns):
    assert matrix.shape==(len(rows),len(columns))
    return {'shape':list(matrix.shape),'row_labels':list(map(str,rows)),
            'column_labels':list(map(str,columns)),
            'entries':[[polynomial(matrix[i,j]) for j in range(matrix.cols)] for i in range(matrix.rows)]}


@lru_cache(None)
def old_expression(text):
    symbols={str(v):v for v in (*Y,*WEIGHTS,TAU,W,*PBAR)}
    return sp.sympify(text,locals=symbols)


def old_matrix(record):
    matrix=sp.Matrix([[old_expression(t) for t in row] for row in record['entries']])
    assert list(matrix.shape)==record['shape']
    return matrix


def source_order(data,n):
    raw=data['old_orders'][str(n)]; order=set(map(tuple,raw))
    assert len(order)==len(raw)
    assert all(0<=i<n and 0<=j<n and i!=j and (j,i) not in order for i,j in order)
    assert all((i,k) in order for i,j in order for jj,k in order if j==jj)
    rows=data['old_coefficients'][str(n)]
    coefficients={(i,j):sp.Rational(c) for i,j,c in rows}
    assert len(coefficients)==len(rows) and set(coefficients)<=order
    return order,coefficients


def build():
    source_check=verify()
    assert sp.__version__=='1.14.0'
    raw=RAW.read_bytes(); assert sha256(raw).hexdigest()==RAW_SHA
    data=json.loads(gzip.decompress(raw))
    previous=json.loads(OLD_THEORY.read_text())
    assert tuple(data['free_clock_sites_N23'])==OLD_Y
    assert tuple(data['free_weight_sites_N23'])==OLD_W
    assert data['density_constant']==19 and tuple(data['kernel_coefficients'])==(1,-9,16,-8)
    assert all(state['w'][i]==['0','0'] for state in data['states'].values() for i in NULL)
    old_order,old_coefficients=source_order(data,23)
    modifications=[]
    for i,j in sorted(old_order):
        depth=sum((i,k) in old_order and (k,j) in old_order for k in range(23))
        pure=(1,-9,16,-8)[depth] if depth<4 else 0
        archived=old_coefficients.get((i,j),sp.Integer(0))
        if pure!=archived:modifications.append([i,j,str(pure),str(archived)])
    assert modifications==previous['six_old_kernel_modifications_pure_then_archived']
    assert len(modifications)==6
    counts=defaultdict(int); families={}; summaries={}; weights_by_order={}
    for n in (25,26):
        label=f'N{n}'; prior=previous['families'][label]
        order,coefficients=source_order(data,n)
        assert {p for p in order if max(p)<23}==old_order
        assert {p:c for p,c in coefficients.items() if max(p)<23}==old_coefficients
        terminal=n-1; births=tuple(range(23,terminal))
        free_y=OLD_Y+births; free_w=OLD_W+births
        clocks=list(Y[:n]);clocks[terminal]=TAU
        weights=[sp.Integer(0) if i in NULL else WEIGHTS[i] for i in range(n)];weights[terminal]=W
        z=tuple(clocks[i] for i in free_y)+tuple(weights[i] for i in free_w)
        nz=len(z); nu=nz+4; k=len(free_y); m=len(free_w)
        assert (k,m,nz,nu)==((16,12,28,32) if n==25 else (17,13,30,34))
        active=z+BOUNDARY; u=z+LATE_Y; inputs=E+C+PBAR
        assert len(set(active))==len(active)==2*n-4
        assert set(u).isdisjoint(inputs) and len(inputs)==18
        assert set(u+inputs)==set(active+PBAR)
        assert all(Y[i] in z and WEIGHTS[i] not in active for i in NULL)
        assert TAU!=Y[7] and all(i in EARLY for i,j in order if j in EARLY)
        q=sp.expand(19*sum(weights)+sum(c*weights[j]*(clocks[j]-clocks[i])**2 for (i,j),c in coefficients.items()))
        exact(q,old_expression(prior['full_scaled_action']),'old complete action')
        counts['full_action_equalities']+=1
        h=sp.hessian(q,active)
        old_h=old_matrix(prior['blocks']['Hzz']).row_join(old_matrix(prior['blocks']['Hzb'])).col_join(
              old_matrix(prior['blocks']['Hbz']).row_join(old_matrix(prior['blocks']['Hbb'])))
        matrix_equal(h,old_h,'preserved_full_hessian_entries',counts)
        hzz=h[:nz,:nz]
        row_labels=[f'density_w{i}' for i in free_w]+[f'flow_y{i}' for i in free_y]
        residual_map=sp.zeros(nz)
        for i in range(m):residual_map[i,k+i]=1
        for i in range(k):residual_map[m+i,i]=-sp.Rational(1,2)
        residual_inverse=sp.zeros(nz)
        for i in range(k):residual_inverse[i,m+i]=-2
        for i in range(m):residual_inverse[k+i,i]=1
        matrix_equal(residual_map*residual_inverse,sp.eye(nz),'residual_L_left_inverse_entries',counts)
        matrix_equal(residual_inverse*residual_map,sp.eye(nz),'residual_L_right_inverse_entries',counts)
        matrix_equal(residual_map,sp.Matrix(prior['original_residual_map']['L']),'preserved_L_entries',counts)
        f=residual_map*sp.Matrix([sp.diff(q,v) for v in z])
        f=f.applyfunc(sp.expand)
        matrix_equal(f,sp.Matrix([old_expression(v) for v in prior['original_residual_map']['residuals']]),'preserved_F_components',counts)
        j=f.jacobian(z)
        matrix_equal(j,residual_map*hzz,'J_equals_L_Hzz_entries',counts)
        matrix_equal(j,old_matrix(prior['original_residual_map']['J']),'preserved_J_entries',counts)
        matrix_equal(f.jacobian(BOUNDARY),old_matrix(prior['original_residual_map']['J_b']),'preserved_boundary_J_entries',counts)
        pi=sp.Matrix([sp.diff(q,v)/38 for v in E])
        pw=sp.Matrix([sp.diff(q,WEIGHTS[i])/38 for i in EARLY])
        weights_by_order[n]=pw
        expected_pw=sp.Matrix([19,19+(Y[1]-Y[0])**2,
            19-9*(Y[2]-Y[0])**2+(Y[2]-Y[1])**2,
            19+16*(Y[3]-Y[0])**2-9*(Y[3]-Y[1])**2+(Y[3]-Y[2])**2])/38
        matrix_equal(pw,expected_pw,'early_weight_explicit_components',counts)
        assert set().union(*(v.free_symbols for v in pw))<=set(E)
        others=tuple(v for v in active if v not in E)
        matrix_equal(pw.jacobian(others),sp.zeros(4,len(others)),'early_weight_non_early_zero_entries',counts)
        hez=sp.Matrix([sp.diff(q,v) for v in E]).jacobian(z)
        hel=sp.Matrix([sp.diff(q,v) for v in E]).jacobian(LATE_Y)
        hee=sp.Matrix([sp.diff(q,v) for v in E]).jacobian(E)
        matrix_equal(hel,sp.zeros(4),'direct_H_el_zero_entries',counts)
        gz=f.col_join(pi-sp.Matrix(PBAR))
        rows=row_labels+[f'p_y{i}-pbar{i}' for i in EARLY]
        gu=gz.jacobian(u); ge=gz.jacobian(E); gc=gz.jacobian(C); gp=gz.jacobian(PBAR)
        fl=f.jacobian(LATE_Y)
        positions={v:i for i,v in enumerate(active)}
        def block(rs,cs):return h.extract([positions[v] for v in rs],[positions[v] for v in cs])
        composed_gu=(residual_map*block(z,z)).row_join(residual_map*block(z,LATE_Y)).col_join((block(E,z)/38).row_join(block(E,LATE_Y)/38))
        matrix_equal(gu,composed_gu,'mixed_unknown_jacobian_entries',counts)
        matrix_equal(ge,(residual_map*block(z,E)).col_join(block(E,E)/38),'mixed_e_jacobian_entries',counts)
        matrix_equal(gc,(residual_map*block(z,C)).col_join(block(E,C)/38),'mixed_c_jacobian_entries',counts)
        matrix_equal(gp,sp.zeros(nz,4).col_join(-sp.eye(4)),'mixed_pbar_jacobian_entries',counts)
        counts['mixed_equations']+=nu
        polys={
          'Q':matrix_record(sp.Matrix([q]),['Q'],['value']),
          'F':matrix_record(f,row_labels,['value']),
          'p_I':matrix_record(pi,[f'p_y{i}' for i in EARLY],['value']),
          'p_early_weights':matrix_record(pw,[f'p_w{i}' for i in EARLY],['value']),
          'G':matrix_record(gz,rows,['value']),
          'L':matrix_record(residual_map,row_labels,z),
          'J':matrix_record(j,row_labels,z),
          'F_l':matrix_record(fl,row_labels,LATE_Y),
          'H_ez':matrix_record(hez,E,z),
          'H_el':matrix_record(hel,E,LATE_Y),
          'H_ee':matrix_record(hee,E,E),
          'G_u':matrix_record(gu,rows,u),
          'G_e':matrix_record(ge,rows,E),
          'G_c':matrix_record(gc,rows,C),
          'G_pbar':matrix_record(gp,rows,PBAR),
        }
        families[label]={'N':n,'kernel':'archived_pairs','terminal_site':terminal,
          'free_clock_sites':list(free_y),'free_weight_sites':list(free_w),'fixed_zero_weight_sites':list(NULL),
          'variables':{key:list(map(str,val)) for key,val in [('z',z),('e',E),('l',LATE_Y),('c',C),('pbar',PBAR),('unknowns',u),('inputs',inputs)]},
          'row_labels':rows,'polynomials':polys}
        summaries[label]={'unknowns':nu,'equations':nu,'interior_unknowns':nz,'inputs':18,
          'input_budgets':{'early_coordinates':8,'early_clock_covectors':4,'held_late_weights':4,'held_terminal_data':2},
          'unknown_jacobian_entries':nu*nu,'input_jacobian_entries':nu*18,
          'nonzero_unknown_jacobian_entries':sum(e!=0 for e in gu),
          'maximum_equation_total_degree':max(sp.Poly(v,*u,*inputs).total_degree() for v in gz),
          'nonzero_matrix_polynomial_counts':{key:sum(bool(cell) for row in value['entries'] for cell in row) for key,value in polys.items()}}
    matrix_equal(weights_by_order[25],weights_by_order[26],'early_weights_cross_order_components',counts)
    assert counts['mixed_equations']==66
    assert counts['preserved_full_hessian_entries']==4420
    assert counts['mixed_unknown_jacobian_entries']==2180
    assert sum(counts[k] for k in ('mixed_e_jacobian_entries','mixed_c_jacobian_entries','mixed_pbar_jacobian_entries'))==1188
    return {'schema':'native_mixed_boundary_map_primary_v0_1','execution_status':'PASS',
      'source_commit':SOURCE_COMMIT,'source_pr':467,'plan_sha256':PLAN_SHA,
      'source_snapshot_sha256':RAW_SHA,'previous_theory_sha256':sha256(OLD_THEORY.read_bytes()).hexdigest(),
      'source_integrity':source_check,'sympy_version':sp.__version__,
      'method':'Full-action differentiation and exact preserved-Hessian reconstruction; no numerical solves',
      'canonical_polynomial_convention':'Rational strings; powers sorted by variable name; terms sorted ascending by tuple(powers); zero=[]',
      'six_old_kernel_modifications_pure_then_archived':modifications,
      'families':families,'summaries':summaries,'check_counts':dict(sorted(counts.items())),
      'families_sha256':sha256(encoded(families)).hexdigest(),
      'new_numerical_points':0,'new_root_searches':0,'new_response_intervals':0,'new_image_cuts':0,
      'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
      'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
      'retarded_dynamics':'NOT_DERIVED','common_physical_initial_preparation':'NOT_PROVED'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group();group.add_argument('--write',action='store_true');group.add_argument('--check',action='store_true')
    args=parser.parse_args()
    if args.write:assert not (ROOT/'SHA256SUMS').exists(),'Sealed study must not be changed'
    record=build();raw=encoded(record);target=ROOT/'Gemischte_Karte_Register.json'
    if args.write:target.write_bytes(raw)
    else:assert target.read_bytes()==raw,'Primary mixed-map register differs'
    print(json.dumps({'execution_status':'PASS','systems':2,'equations':66,'unknown_jacobian_entries':2180,
      'input_jacobian_entries':1188,'register_sha256':sha256(raw).hexdigest(),'families_sha256':record['families_sha256']},sort_keys=True))


if __name__=='__main__':
    main()

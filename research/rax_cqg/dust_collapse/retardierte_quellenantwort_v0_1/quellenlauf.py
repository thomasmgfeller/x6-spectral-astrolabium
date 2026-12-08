"""Exact retarded scalar control study. No dynamical dust or growth is simulated.

Main assembler uses topological forward substitution and SymPy DomainMatrix
only for control feasibility. The independent verifier uses separate logic.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import argparse
import gzip
import json
import random
import sympy as sp
from sympy.polys.matrices import DomainMatrix

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text())


def digest(name):
    return sha256((ROOT / name).read_bytes()).hexdigest()


def closure(nodes, edges):
    nodes = list(nodes)
    pos = {v: i for i, v in enumerate(nodes)}
    reachable = [[False] * len(nodes) for _ in nodes]
    for x, y in edges:
        reachable[pos[x]][pos[y]] = True
    for k in range(len(nodes)):
        for i in range(len(nodes)):
            if reachable[i][k]:
                for j in range(len(nodes)):
                    reachable[i][j] = reachable[i][j] or reachable[k][j]
    assert not any(reachable[i][i] for i in range(len(nodes)))
    return {(nodes[i], nodes[j]) for i in range(len(nodes))
            for j in range(len(nodes)) if reachable[i][j]}


def topological(nodes, relation):
    left = set(nodes)
    order = []
    while left:
        available = sorted(x for x in left if not any((y, x) in relation for y in left))
        if not available:
            raise ValueError('cyclic relation')
        order.extend(available)
        left.difference_update(available)
    return order


def matrix(nodes, relation):
    index = {x: i for i, x in enumerate(nodes)}
    A = [[0] * len(nodes) for _ in nodes]
    for i in range(len(nodes)):
        A[i][i] = -1
    for y, x in relation:
        count = sum((y, z) in relation and (z, x) in relation for z in nodes)
        A[index[x]][index[y]] = (1, -9, 16, -8)[count] if count < 4 else 0
    return A


def inverse_forward(A, nodes, relation):
    """Solve every impulse by causal substitution; no inverse library used."""
    order = topological(nodes, relation)
    index = {x: i for i, x in enumerate(nodes)}
    G = [[0] * len(nodes) for _ in nodes]
    for column in range(len(nodes)):
        done = []
        for x in order:
            i = index[x]
            assert A[i][i] == -1
            G[i][column] = sum(A[i][k] * G[k][column] for k in done) - int(i == column)
            done.append(i)
    assert all(sum(A[i][k] * G[k][j] for k in range(len(nodes))) == int(i == j)
               for i in range(len(nodes)) for j in range(len(nodes)))
    return G


def linear_solution(A, b):
    R, pivots = DomainMatrix.from_Matrix(A.row_join(b)).rref()
    if A.cols in pivots:
        return None
    R = R.to_Matrix()
    x = sp.zeros(A.cols, 1)
    for i, column in enumerate(pivots):
        x[column] = R[i, -1]
    assert A*x == b
    return x


def feasibility(H, target):
    A, b = sp.Matrix(H), sp.Matrix(target)
    rank = len(DomainMatrix.from_Matrix(A).rref()[1])
    x = linear_solution(A, b)
    result = {'rank': rank, 'variables': A.cols, 'rows': A.rows,
              'augmented_rank': rank + int(x is None), 'feasible': x is not None}
    if x is None:
        dual = linear_solution(A.row_join(b).T, sp.Matrix([0]*A.cols+[1]))
        assert dual is not None
        assert dual.T*A == sp.zeros(1, A.cols)
        assert (dual.T*b)[0] == 1
        result['left_null_witness'] = [str(v) for v in dual]
    else:
        result['source'] = [str(v) for v in x]
        result['free_parameters'] = A.cols-rank
    return result


def births(model):
    rows = []
    for k, record in sorted(model['early_ideals'].items()):
        points = record['nodes']
        relation = closure(points, record['relations'])
        for mask in range(64):
            past = {f'p{i}' for i in range(6) if mask >> i & 1}
            if any(y in past and x not in past for x, y in relation):
                continue
            rel = relation | {(x, 'p6') for x in past}
            rows.append((k, mask, rel))
    assert len(rows) == 32
    assert [sum(k == str(j) for k, _, _ in rows) for j in (1, 2, 3)] == [11, 10, 11]
    return rows


def provenance_check(model):
    manifest = load('Herkunft.json')
    for row in manifest['files']:
        assert digest(row['local']) == row['sha256'], row['local']
    for line in (ROOT/'VORAB.sha256').read_text().splitlines():
        expected, name = line.split(maxsplit=1)
        assert digest(name) == expected, name
    raw = json.loads(gzip.decompress((ROOT/'archiv/Stationaritaetsdaten.json.gz').read_bytes()))
    assert model['coefficients'] == raw['kernel_coefficients']
    assert model['source_sites'] == [f'v{i}' for i in raw['sites']]
    for key, old in raw['scalar_geometries'].items():
        n = int(key)
        role = lambda i: f'v{i}' if i < n else 'b' if i == n else 'c' if i == n+1 else 'r'
        new = model['bases']['N'+key]
        assert set(map(tuple, new['relations'])) == {(role(a), role(b)) for a, b in old['order']}
        for variant in ('11', '13'):
            assert set(map(tuple, new['receivers'][variant])) == {(role(a), role(b)) for a, b in old['receiver_orders'][variant]}
    for key, rel in raw['prefixes'].items():
        assert set(map(tuple, model['early_ideals'][key]['relations'])) == {(f'p{a}', f'p{b}') for a, b in rel}
    return True


def n19_reference():
    witness, old = load('eingaben/N19_Paar.json'), load('eingaben/N19_zweig.json')
    case = witness['case']
    rel = set(map(tuple, old['order']))
    rel.update((i, j) for i in (0, 1, 2) for j in (15, 16))
    rel.add((15, 16))
    rel.update((i, j) for i in (15, 16) for j in old['future'])
    rel.update((i, 17) for i in case['old_past_of_h'])
    rel.update((i, 18) for i in case['old_past_of_r'])
    assert case['h_before_r']
    rel.add((17, 18))
    rel.update((i, j) for i in (17, 18) for j in case['old_future_of_h_and_r'])
    nodes = list(range(19))
    assert closure(nodes, rel) == rel
    inner = sorted(set(nodes)-set(old['past'])-set(old['future']))
    A = matrix(nodes, rel)
    reduced = [[A[i][j] for j in inner] for i in inner]
    restricted = {(x, y) for x, y in rel if x in inner and y in inner}
    G = inverse_forward(reduced, inner, restricted)
    archive = load('archiv/N19_Ergebnisse.json')
    assert len(inner) == 11
    for col, source in enumerate(inner):
        reference = archive['bd_probe']['all_inner_sources'][str(source)]['response']
        for row, target in enumerate(inner):
            assert str(G[row][col]) == reference[str(target)]
    assert G[inner.index(18)][inner.index(16)] == -1
    assert G[inner.index(16)][inner.index(18)] == 0
    return {'status':'PASS','free_nodes':inner,'response_coefficients':121,
            'forward':'-1','reverse':'0','boundary_contract':'archived two fixed collars; distinct from new experiment'}


def compute_report():
    model = load('eingaben/modell.json')
    provenance_check(model)
    catalog, cases = {}, []
    pnodes = [f'p{i}' for i in range(7)]
    sources, target_nodes = model['source_sites'], list(model['targets'])
    target_values = [sp.Rational(model['targets'][x]) for x in target_nodes]
    counts = {'geometries':0,'impulse_solutions':0,'inverse_entries':0,
              'forbidden_response_entries':0,'relabelled_geometries':0,
              'common_stem_comparisons':0,'prefix_response_equalities':0}
    prefix_reference = {}
    for k, mask, early_rel in births(model):
        for geom, base in model['bases'].items():
            free = base['nodes']+['r']
            nodes = pnodes+free
            for variant, receiver_rel in base['receivers'].items():
                name = f'k{k}/m{mask}/{geom}/r{variant}'
                rel = set(map(tuple, receiver_rel)) | early_rel | {(p, x) for p in pnodes for x in free}
                assert closure(nodes, rel) == rel
                assert not any(x in free and y in pnodes for x, y in rel)
                reachable = {'v1'} | {y for x, y in rel if x == 'v1'}
                assert set(sources) <= reachable
                full = matrix(nodes, rel)
                A = [row[7:] for row in full[7:]]
                restricted = {(x,y) for x,y in rel if x in free and y in free}
                G = inverse_forward(A, free, restricted)
                forbidden = 0
                for i,x in enumerate(free):
                    for j,y in enumerate(free):
                        if x != y and (y,x) not in rel:
                            assert G[i][j] == 0
                            forbidden += 1
                cols = [free.index(s) for s in sources]
                H = [[G[free.index(t)][j] for j in cols] for t in target_nodes]
                single = feasibility(H, target_values)
                if single['feasible']:
                    q = list(map(sp.Rational,single['source']))
                    phi = [sum(G[i][j]*q[c] for c,j in enumerate(cols)) for i in range(len(free))]
                    for i,x in enumerate(free):
                        jx = q[sources.index(x)] if x in sources else 0
                        assert sum(A[i][j]*phi[j] for j in range(len(free))) == jx
                        if x not in reachable:
                            assert phi[i] == 0
                    single['fields'] = {x:str(v) for x,v in zip(free,phi)}
                rng = random.Random(20261208+int(k)*1000+mask*10+base['dust_n']+int(variant))
                permuted = list(nodes)
                rng.shuffle(permuted)
                rename = {x:f'label_{i}' for i,x in enumerate(permuted)}
                order2 = list(reversed(nodes))
                relation2 = {(rename[x],rename[y]) for x,y in rel}
                A2 = matrix([rename[x] for x in order2], relation2)
                pos2 = {x:i for i,x in enumerate(order2)}
                assert all(A2[pos2[x]][pos2[y]] == full[i][j]
                           for i,x in enumerate(nodes) for j,y in enumerate(nodes))
                code = f'{geom}/r{variant}'
                entry = {'free_nodes':free,'A':A,'G':G,'target_nodes':target_nodes,'H':H,
                         'single_control':single,'max_abs_G':max(abs(x) for row in G for x in row),
                         'G_infinity_norm':max(sum(abs(x) for x in row) for row in G),
                         'forbidden_entries':forbidden}
                if code in catalog:
                    assert catalog[code] == entry
                    counts['prefix_response_equalities'] += 1
                else:
                    catalog[code] = entry
                stem = model['common_stem']+['r']
                assert all(y in stem for y,x in restricted if x in stem)
                stem_G = [[G[free.index(x)][free.index(y)] for y in stem] for x in stem]
                stem_key=(k,mask,variant)
                if stem_key in prefix_reference:
                    assert prefix_reference[stem_key] == stem_G
                    counts['common_stem_comparisons'] += 1
                else:
                    prefix_reference[stem_key]=stem_G
                cases.append({'case':name,'response_class':code,'nodes':len(nodes),'free_nodes':len(free),
                              'single_feasible':single['feasible'],'causality':'PASS','relabel':'PASS'})
                counts['geometries'] += 1
                counts['impulse_solutions'] += len(free)
                counts['inverse_entries'] += len(free)**2
                counts['forbidden_response_entries'] += forbidden
                counts['relabelled_geometries'] += 1
    assert counts['geometries']==192 and len(catalog)==6
    pair_controls = {}
    for geom in model['bases']:
        H = sum((catalog[f'{geom}/r{v}']['H'] for v in ('11','13')), [])
        pair_controls[geom] = feasibility(H, target_values*2)
    H_all = sum((row['H'] for row in catalog.values()), [])
    common = feasibility(H_all, target_values*6)
    keep = [i for i,t in enumerate(target_nodes) if t != 'v11']
    H_diag = [row['H'][i] for row in catalog.values() for i in keep]
    diag = feasibility(H_diag, [target_values[i] for row in catalog for i in keep])
    if diag['feasible']:
        q = list(map(sp.Rational,diag['source']))
        diag['fields'] = {}
        for code,row in catalog.items():
            free,G=row['free_nodes'],row['G']
            cols=[free.index(x) for x in sources]
            phi=[sum(G[i][j]*q[c] for c,j in enumerate(cols)) for i in range(len(free))]
            assert phi[free.index('v11')]==26
            assert phi[free.index('r')]==1
            diag['fields'][code]={x:str(v) for x,v in zip(free,phi)}
    difference=[]
    for geom in model['bases']:
        aa,bb=[catalog[f'{geom}/r{v}'] for v in ('11','13')]
        nodes=aa['free_nodes'];i=nodes.index('r')
        diff={x:aa['A'][i][j]-bb['A'][i][j] for j,x in enumerate(nodes)
              if aa['A'][i][j]!=bb['A'][i][j]}
        assert diff=={'v6':-25,'v11':1,'v13':-1}
        # A common-past solution is unchanged by changing the maximal receiver.
        for v in ('11','13'):
            source=list(map(sp.Rational,catalog[f'{geom}/r{v}']['single_control']['source']))
            vals=[]
            for out in ('11','13'):
                row=catalog[f'{geom}/r{out}'];f=row['free_nodes'];g=row['G']
                vals.append(sum(g[f.index('r')][f.index(x)]*q for x,q in zip(sources,source)))
            assert vals[0]-vals[1]==-25
            assert vals==([1,26] if v=='11' else [-24,1])
        difference.append({'geometry':geom,'receiver_row_difference':diff,'output_difference_strict':'-25',
                           'best_common_absolute_target_error_lower_bound':'25/2'})
    report={'schema_version':1,'study':'retardierte_quellenantwort_v0_1','source_commit':model['source_commit'],
            'contract_sha256':digest('Pruefvertrag.md'),'input_sha256':digest('eingaben/modell.json'),
            'operator':'normalized massless 4D BD; diag=-1; coefficients=1,-9,16,-8',
            'counts':counts,'cases':cases,'source_sites':sources,'target_nodes':target_nodes,
            'response_classes':catalog,'paired_controls':pair_controls,'common_control':common,
            'diagnostic_remove_v11':diag,'receiver_identity':difference,'n19_reference':n19_reference(),
            'summary':{'single_feasible':sum(x['single_feasible'] for x in cases),
                       'pairs_feasible_out_of_96':32*sum(x['feasible'] for x in pair_controls.values()),
                       'common_feasible_out_of_32':32*int(common['feasible']),
                       'diagnostic_feasible_out_of_32':32*int(diag['feasible']),
                       'strict_target':'FAIL' if not common['feasible'] else 'PASS',
                       'mathematical_response_checks':'PASS','dust_backreaction':'NOT_IMPLEMENTED',
                       'coupled_action_derivation':'NOT_DERIVED','P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}}
    return report


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    report=compute_report()
    output=ROOT/'Ergebnisse.json'
    if args.check:
        assert load('Ergebnisse.json')==report
    else:
        output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'counts':report['counts'],'summary':report['summary']},ensure_ascii=False,indent=2),flush=True)


if __name__=='__main__':
    main()

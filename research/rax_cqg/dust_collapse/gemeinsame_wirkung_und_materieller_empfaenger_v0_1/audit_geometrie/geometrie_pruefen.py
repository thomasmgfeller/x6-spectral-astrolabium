"""Exact geometric future-receiver control; no new material solution is asserted.

Inputs are the byte-preserved normalized scalar model and native dust snapshot
used in the preceding retarded-source study. The receiver rule is P=down(M),
where M is the common strictly positive material support in the archived
preparations of each order. P is the least past ideal containing that support.
The source probes are external scalar test impulses, not a derived dust source.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import json
import random

ROOT = Path(__file__).resolve().parent
COEFFICIENTS = (1, -9, 16, -8)
INPUTS = {
    'modell.json': 'ebce0531bbfd58f0cec2d41a79c40bf2d2e3a182505a8c4f6d4b23016c6bfb29',
    'Stationaritaetsdaten.json.gz': 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f',
}


def closure(nodes, edges):
    """Graph reachability by one DFS per vertex, independent of old code."""
    adjacency = {x: set() for x in nodes}
    for x, y in edges:
        adjacency[x].add(y)
    result = set()
    for x in nodes:
        reached, stack = set(), list(adjacency[x])
        while stack:
            y = stack.pop()
            if y in reached:
                continue
            reached.add(y)
            stack.extend(adjacency[y] - reached)
        assert x not in reached
        result.update((x, y) for y in reached)
    return result


def maximal_in(subset, relation):
    return sorted(x for x in subset if not any((x, y) in relation for y in subset))


def downset(subset, relation):
    return set(subset) | {x for x, y in relation if y in subset}


def augment(nodes, relation, material, receiver):
    assert receiver not in nodes
    assert material <= set(nodes)
    past = downset(material, relation)
    assert all(x in past for x, y in relation if y in past)
    new_nodes = list(nodes) + [receiver]
    extended = relation | {(x, receiver) for x in past}
    assert closure(new_nodes, extended) == extended
    assert {(x, y) for x, y in extended if x != receiver and y != receiver} == relation
    return new_nodes, extended, past


def operator(nodes, relation):
    """Full normalized BD matrix from counts of open order intervals."""
    pos = {x: i for i, x in enumerate(nodes)}
    out = [[-int(i == j) for j in range(len(nodes))] for i in range(len(nodes))]
    for y, x in relation:
        n = sum((y, z) in relation and (z, x) in relation for z in nodes)
        out[pos[x]][pos[y]] = COEFFICIENTS[n] if n < len(COEFFICIENTS) else 0
    return out


def inverse(matrix):
    n = len(matrix)
    rows = [[F(v) for v in row] + [F(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next(k for k in range(col, n) if rows[k][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        factor = rows[col][col]
        rows[col] = [v / factor for v in rows[col]]
        for k in range(n):
            if k == col or not rows[k][col]:
                continue
            factor = rows[k][col]
            rows[k] = [a - factor * b for a, b in zip(rows[k], rows[col])]
    result = [r[n:] for r in rows]
    for i in range(n):
        for j in range(n):
            assert sum(matrix[i][k] * result[k][j] for k in range(n)) == int(i == j)
    assert all(x.denominator == 1 for row in result for x in row)
    return [[int(x) for x in row] for row in result]


def matvec(matrix, vector):
    return [sum(a*b for a,b in zip(row, vector)) for row in matrix]


def material_for(snapshot, n):
    records = {key: value for key, value in snapshot['states'].items() if value['n'] == n}
    assert records
    supports = []
    for key, state in records.items():
        assert len(state['w']) == n
        support = {f'v{i}' for i, bounds in enumerate(state['w']) if F(bounds[0]) > 0}
        assert all(F(lo) <= F(hi) for lo,hi in state['w'])
        assert all(F(lo) > 0 or F(lo) == F(hi) == 0 for lo,hi in state['w'])
        supports.append(support)
    assert all(s == supports[0] for s in supports)
    return supports[0], records


def compute_report():
    for name, expected in INPUTS.items():
        assert sha256((ROOT/'eingaben'/name).read_bytes()).hexdigest() == expected
    model = json.loads((ROOT/'eingaben/modell.json').read_text())
    snapshot = json.loads(gzip.decompress((ROOT/'eingaben/Stationaritaetsdaten.json.gz').read_bytes()))
    assert model['coefficients'] == list(COEFFICIENTS)
    assert model['normalized_diagonal'] == -1
    assert all(F(v) == 0 for v in model['fixed_prefix_values'].values())
    common_stem = set(model['common_stem'])
    cases = {}
    counters = {'geometries': 0, 'inverse_entries': 0, 'forbidden_entries': 0,
                'old_response_entries_preserved': 0, 'relabelled_geometries': 0,
                'late_unit_impulses': 0, 'old_receiver_zero_responses': 0}
    material_records = {}
    for name, base in model['bases'].items():
        n = base['dust_n']
        material, records = material_for(snapshot, n)
        dust = {f'v{i}' for i in range(n)}
        late = sorted(material - common_stem)
        material_records[name] = {
            'state_count': len(records), 'state_keys': sorted(records),
            'positive_material_nodes': sorted(material),
            'zero_weight_nodes': sorted(dust - material),
            'late_positive_nodes': late,
            'no_material_record': ['b', 'c', 'r', 'r_star'],
        }
        free_clock = {f'v{i}' for i in snapshot['free_clock_sites_N23']}
        free_clock |= {f'v{i}' for i in range(23, n-1)}
        for variant, edges in base['receivers'].items():
            old_nodes = list(base['nodes']) + ['r']
            old_relation = closure(old_nodes, edges)
            assert old_relation == set(map(tuple, edges))
            nodes, relation, past = augment(old_nodes, old_relation, material, 'r_star')
            assert past == dust
            assert all((s,'r_star') in relation for s in material)
            assert all((s,'r') not in relation and ('r',s) not in relation for s in late)
            Aold = operator(old_nodes, old_relation)
            Gold = inverse(Aold)
            A = operator(nodes, relation)
            G = inverse(A)
            assert [r[:-1] for r in A[:-1]] == Aold
            assert [r[:-1] for r in G[:-1]] == Gold
            assert all(r[-1] == 0 for r in G[:-1]) and G[-1][-1] == -1
            # Independent block identity: new equation is phi_star = a phi_old - j_star.
            assert G[-1][:-1] == [sum(A[-1][k] * Gold[k][j] for k in range(len(old_nodes)))
                                     for j in range(len(old_nodes))]
            oldpos = {x:i for i,x in enumerate(old_nodes)}
            pos = {x:i for i,x in enumerate(nodes)}
            forbidden = 0
            for i,x in enumerate(nodes):
                for j,y in enumerate(nodes):
                    if x != y and (y,x) not in relation:
                        assert G[i][j] == 0
                        forbidden += 1
            probes = {}
            for source in late:
                unit = [int(x == source) for x in nodes]
                response = matvec(G,unit)
                assert matvec(A,response) == unit
                assert response[pos['r']] == 0
                assert G[pos[source]][pos['r_star']] == 0
                probes[source] = {
                    'new_receiver': response[-1], 'old_receiver': response[pos['r']],
                    'reverse': G[pos[source]][pos['r_star']],
                    'direct_coefficient': A[-1][pos[source]],
                    'response': dict(zip(nodes,response)),
                }
                counters['late_unit_impulses'] += 1
                counters['old_receiver_zero_responses'] += 1
            zero = matvec(G,[0]*len(nodes))
            assert zero == [0]*len(nodes)
            unit_late = [int(x in late) for x in nodes]
            sum_response = matvec(G,unit_late)
            assert matvec(A,sum_response) == unit_late
            assert sum_response[-1] == sum(p['new_receiver'] for p in probes.values())
            negative = matvec(G,[-v for v in unit_late])
            assert negative == [-v for v in sum_response]
            # Extend by the same seven zero-prefix values. Their internal relations
            # cannot lie between old/free points, hence the free operator is unchanged.
            prefix = sorted(model['fixed_prefix_values'])
            prefix_examples = []
            for key, early in model['early_ideals'].items():
                p_rel = closure(early['nodes'], early['relations'])
                p_rel |= {(x,'p6') for x in early['nodes']}
                full_nodes = prefix + old_nodes
                full_relation = p_rel | old_relation | {(p,x) for p in prefix for x in old_nodes}
                extnodes,extrel,extpast = augment(full_nodes,full_relation,material,'r_star')
                assert extpast == past | set(prefix)
                Afull = operator(extnodes,extrel)
                assert [row[7:] for row in Afull[7:]] == A
                assert all(Afull[i][j] == 0 for i in range(7) for j in range(7,len(extnodes)))
                prefix_examples.append(key)
            # Nontrivial simultaneous transport of order, material marks and stem.
            rng = random.Random(20261208+n*100+int(variant))
            perm = list(old_nodes)
            rng.shuffle(perm)
            rename = {x:'label_'+str(7+11*i) for i,x in enumerate(perm)}
            transported_nodes = [rename[x] for x in reversed(old_nodes)]
            transported_rel = {(rename[x],rename[y]) for x,y in old_relation}
            transported_material = {rename[x] for x in material}
            transported_stem = {rename[x] for x in common_stem}
            tn,tr,tp = augment(transported_nodes,transported_rel,transported_material,'new_label')
            assert tp == {rename[x] for x in past}
            assert transported_material-transported_stem == {rename[x] for x in late}
            tA=operator(tn,tr);tG=inverse(tA)
            rmap = dict(rename, r_star='new_label')
            p2={x:i for i,x in enumerate(tn)}
            assert all(tA[p2[rmap[x]]][p2[rmap[y]]] == A[i][j]
                       and tG[p2[rmap[x]]][p2[rmap[y]]] == G[i][j]
                       for i,x in enumerate(nodes) for j,y in enumerate(nodes))
            free_clock_row = {}
            for x in sorted(free_clock):
                interval = sorted(z for z in nodes if (x,z) in relation and (z,'r_star') in relation)
                free_clock_row[x] = {'open_interval': interval, 'interval_size': len(interval),
                                     'coefficient': A[-1][pos[x]]}
            cases[name+'/r'+variant] = {
                'nodes': nodes, 'receiver_past': sorted(past),
                'receiver_links_from': maximal_in(past,old_relation),
                'material_maxima': maximal_in(material,old_relation),
                'A': A, 'G': G, 'late_probes': probes,
                'one_unit_at_each_late_source': {
                    'new_receiver':sum_response[-1], 'old_receiver':sum_response[pos['r']],
                    'source':dict(zip(nodes,unit_late)), 'response':dict(zip(nodes,sum_response))},
                'new_receiver_row_on_old_free_dust_clocks': free_clock_row,
                'fixed_prefix_examples': prefix_examples,
                'forbidden_entries_exact_zero': forbidden,
            }
            counters['geometries'] += 1
            counters['inverse_entries'] += len(nodes)**2
            counters['old_response_entries_preserved'] += len(old_nodes)**2
            counters['forbidden_entries'] += forbidden
            counters['relabelled_geometries'] += 1
    for name in model['bases']:
        a,b=cases[name+'/r11'],cases[name+'/r13']
        assert a['G'][-1] == b['G'][-1]
        assert a['A'][-1] == b['A'][-1]
    assert cases['N23/r11']['one_unit_at_each_late_source']['new_receiver'] == 0
    assert cases['N25/r11']['one_unit_at_each_late_source']['new_receiver'] == 7
    assert cases['N26/r11']['one_unit_at_each_late_source']['new_receiver'] == 15
    return {
        'status':'PASS',
        'publication_base_commit':'6989647968c1ba7aa244e3f6a40b1adf58f6e8c6',
        'inputs_sha256':INPUTS,
        'rule':'Add one new maximal scalar test point with past P=down(M).',
        'minimality':'Any past ideal containing all material sources contains down(M).',
        'material_mark':'Existing archived lower weight bound strictly positive; no new weight assigned.',
        'new_receiver_status':'GEOMETRIC_TEST_POINT; materiality, clock and coupled equations NOT_ESTABLISHED',
        'source_status':'External diagnostic scalar impulses; dust source derivation NOT_ESTABLISHED',
        'prefix_status':'All seven fixed prefix fields remain zero; arbitrary prefix internal order cannot alter free intervals.',
        'counts':counters,'material_records':material_records,'cases':cases,
        'scope_limits':[
            'Not a coupled dust solution or a physical detector.',
            'Old stationary material histories are not claimed to be a shared retarded preparation.',
            'No previously incompatible field target is relabelled as solved.',
            'P3 HOLD; eight pilot radii and sixty P3 checkpoints NOT_RUN.',
        ],
    }


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Pruefer ohne -O ausfuehren: Assertions gehoeren zum Vertrag.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    report=compute_report()
    path=ROOT/'Geometrie_Ergebnisse.json'
    if args.check:
        assert report == json.loads(path.read_text())
    else:
        path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':'PASS','counts':report['counts'],
                      'unit_late_readouts':{k:v['one_unit_at_each_late_source']['new_receiver']
                                            for k,v in report['cases'].items()}},indent=2))

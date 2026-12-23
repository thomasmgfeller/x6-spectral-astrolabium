# SPDX-License-Identifier: Apache-2.0
"""Optionaler Netztest mit NumPy. Aufruf python3 -IB netze_numpy.py [Paketwurzel].

Nur die zwei historischen JSON-Quellen und die zwei Netzlisten werden gelesen.
Keine Compilerimporte, keine Referenzwerte aus Soll.json, keine Schreibzugriffe.
Die Zahlkanäle entstehen durch direkte Transitivitätstests und analytische
Summation der Dichteatome. Die Prüfung gilt für ideale lineare Einphotonennetze.
"""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import sys

import numpy as np

if not __debug__:
    raise SystemExit("Ohne Optimierung ausführen.")
EPS = 1e-11
PROFILES = ('A', 'B', 'joint', 'classical', 'number')
I = np.eye(3)
PROBES = np.array(list(I) + [(I[i] + z*I[j])/np.sqrt(2)
                            for i, j in combinations(range(3), 2) for z in (1, 1j)])


def read(path, digest=None):
    data = path.read_bytes()
    if digest is not None:
        assert sha256(data).hexdigest() == digest, path
    return json.loads(data)


def distance(a, b):
    assert np.shape(a) == np.shape(b)
    d = np.max(np.abs(a-b))
    assert np.isfinite(d) and d < EPS, d
    return float(d)


def by_number(plan):
    """Unnormierte Summen über Einheitsphasen. 2T und 2w sind ganzzahlig.

    Für eine Zielmasse 2w=1 ist 32 Sd = -8 - Σ B(k)(2ΔT)^2.
    Beide Dichteatome gemeinsam liefern den Faktor 1 + i^(kd * 32 Sd).
    Statt die transitive Hülle zu bilden, behalten wir nur bereits transitive
    obere Dreiecksmatrizen. (R²)_ij zählt dann die inneren Ereignisse.
    """
    ticks = tuple(int(2*Fraction(t)) for t in plan['grid_clock_values'])
    assert ticks == (-2, -1, 0, 1)
    assert list(map(Fraction, plan['grid_density_values'])) == [0, Fraction(1, 2)]
    assert plan['grid_count_cap'] == 4 and Fraction(plan['past_event_cut']) == Fraction(-1, 4)
    assert Fraction(plan['grid_clock_atom_weight'])*Fraction(plan['grid_density_atom_weight']) == Fraction(1, 8)
    phases = np.array(plan['phase_indices'], dtype=int)
    unit = np.array([1, 1j, -1, -1j])
    w = np.zeros((len(phases), 5, 3), dtype=complex)
    counts = np.zeros((5, 3), dtype=int)
    for n in range(5):
        a, b = np.triu_indices(n, 1)
        for bits in product((0, 1), repeat=len(a)):
            R = np.zeros((n+1, n+1), dtype=int)
            R[0, 1:] = 1
            R[1+a, 1+b] = bits
            K = R @ R
            if np.any((K > 0) & (R == 0)):
                continue
            C = R * np.array([1, -9, 16, -8])[K]
            G = n - C.sum()
            for t in combinations(ticks, n):
                T = np.array((-4,) + t)
                idx = np.count_nonzero(T[1:] < 0)
                u = -8 - (C * np.subtract.outer(T, T)**2).sum(axis=0)[1:]
                w[:, n, idx] += unit[(phases[:, 0]*G) % 4] * np.prod(
                    1 + unit[(phases[:, 1, None]*u) % 4], axis=1)
                counts[n, idx] += 2**n
    assert counts.sum(axis=1).tolist() == [1, 8, 48, 224, 640]
    assert counts.sum() == 921
    out = {}
    n = np.arange(5)
    for alpha in plan['alpha_values']:
        weight = np.exp2(-3*n - alpha*n*(n-1)//2)
        weight /= weight @ counts.sum(axis=1)
        p = weight @ counts
        for (g, d), values in zip(phases, w, strict=True):
            v = weight @ values
            A = np.outer(v.conj(), v)
            L = values * np.sqrt(weight / counts.sum(axis=1))[:, None]
            Bn = np.einsum('ni,nj->nij', L.conj(), L)
            out[alpha, int(g), int(d)] = p, A, Bn
    assert len(out) == 12
    return out


def targets(folder):
    plan = read(folder/'plan.json', '01597b51c463b22c0f4302676009d2563966ba2ac7f900c4c9238b413fa82a83')
    archive = read(folder/'event_functionals.json', 'd1bb1b4af9aedb4992a3db5250661b3d2cacd3439b757fe6f3a837fe1b3d1bd2')
    independent = by_number(plan['controls'])
    cases = {}
    errors = []
    for row in archive['cases']:
        key = (row['alpha'], *row['phase_indices'])
        pp, AA, Bn = independent.pop(key)
        p = np.array([float(Fraction(x)) for x in row['past_event_probabilities_before_readout']])
        assert np.all(p > 0)
        by = {r['readout']: r for r in row['readouts']}
        def matrix(tag, field):
            return np.array([[complex(Fraction(x['re']), Fraction(x['im'])) for x in line]
                             for line in by[tag][field+'_atoms']])
        A, Ac, B, Bc = (matrix(tag, part) for tag in ('all_numbers', 'number_channels')
                        for part in ('success', 'complement'))
        errors.extend([distance(pp, p), distance(AA, A), distance(Bn.sum(axis=0), B),
                       distance(A+Ac, np.diag(p)), distance(B+Bc, np.diag(p))])
        for profile, terms in zip(PROFILES, ([A, Ac], [B, Bc], [A, B-A, Bc],
                                              [A, B-A, Bc], [*Bn, Bc]), strict=True):
            effects = np.array(terms)/np.sqrt(np.outer(p, p))
            ev = np.linalg.eigvalsh(effects)
            assert ev.min() > -EPS and ev.max() < 1 + EPS
            ranks = (ev > EPS).sum(axis=1)
            ports = int(ranks.sum()) if profile != 'classical' else int(1 + np.linalg.matrix_rank(Ac, EPS))
            cases[key, profile] = np.sqrt(p), effects, ports
    assert not independent and len(cases) == 60
    return cases, max(errors)


def transfer(net, m):
    """Die Phasen und jede vollständige Mischmatrix wirken von links."""
    phase = np.asarray(net['input_phases'], dtype=float)
    assert phase.shape == (m,) and np.isfinite(phase).all()
    U = np.diag(np.exp(1j*phase))
    for i, j, t, a, b in net['mixers']:
        assert type(i) is type(j) is int and 0 <= i < j == i+1 < m
        assert np.isfinite([t, a, b]).all()
        block = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
        block = block * np.exp(1j*np.array([[a, -b], [b, -a]]))
        G = np.eye(m, dtype=complex)
        G[i:j+1, i:j+1] = block
        U = G @ U
    return U


def inventory(binary, resolved):
    assert len(binary) == 48 and len(resolved) == 12
    index = {}
    for items, is_num in ((binary, False), (resolved, True)):
        for config in items:
            label = 'number' if is_num else config['profile']
            assert is_num or label in PROFILES[:-1]
            key = tuple(config['case']), label
            assert key not in index
            index[key] = config
    return index


def check(item, target, profile):
    source, goal, m = target
    k = len(goal)
    if profile == 'number':
        labels = item['labels_5_is_failure']
        assert len(labels) == m and all(type(x) is int and 0 <= x < k for x in labels)
        R = np.eye(k)[labels]
        net = item['network']
    else:
        assert type(item['modes']) is int and item['modes'] == m
        distance(np.asarray(item['input']), source)
        R = np.asarray(item['readout'], dtype=float)
        net = item['optical_network']
    assert R.shape == (m, k) and np.all((0 <= R) & (R <= 1))
    distance(R.sum(axis=1), np.ones(m))
    if profile != 'classical':
        assert np.all((R == 0) | (R == 1))
    U = transfer(net, m)
    unitarity = max(distance(U.conj().T @ U, np.eye(m)), distance(U @ U.conj().T, np.eye(m)))
    V = U[:, :3]
    actual = np.array([V.conj().T @ np.diag(r) @ V for r in R.T])
    # Direkte Klickwahrscheinlichkeiten für 9 unabhängige Eingangszustände
    # und den Standardsignaleingang. Insbesondere kein Konjugieren der Inputs.
    probes = np.vstack((PROBES, source))
    clicks = (np.abs(probes @ V.T)**2) @ R
    predicted = np.einsum('ti,oij,tj->to', probes.conj(), goal, probes)
    err = distance(actual, goal)
    return unitarity, err, distance(clicks[:-1], predicted[:-1]), distance(clicks[-1], predicted[-1])


def negative_tests(binlist, numbers, nets, cases):
    def reject(fun):
        try:
            fun()
        except AssertionError:
            return
        raise AssertionError("Fehlerhafte Netzliste akzeptiert")
    reject(lambda: inventory(binlist[:-1]+binlist[:1], numbers))
    def sample(profile):
        key = (1, 0, 1), profile
        return deepcopy(nets[key]), cases[key]
    a, target = sample('A')
    # Positivkontrolle. Eine gemeinsame Phase ändert die Effekte nicht.
    net = a['optical_network']
    net['input_phases'] = [x+0.31 for x in net['input_phases']]
    check(a, target, 'A')
    # Konjugation verfälscht keine einzige reelle Eingangssonde.
    # Eine komplexe Sonde erkennt sie. Auch der Matrixvergleich muss scheitern.
    v = transfer(net, a['modes'])[:, :3]
    net['input_phases'] = [-x for x in net['input_phases']]
    for mixer in net['mixers']:
        mixer[3:] = [-x for x in mixer[3:]]
    z = transfer(net, a['modes'])[:, :3]
    distance(z, v.conj())
    probes = np.vstack((PROBES, target[0]))
    diff = ((np.abs(probes @ v.T)**2-np.abs(probes @ z.T)**2) @ np.asarray(a['readout']))[:, 0]
    assert np.max(np.abs(diff[np.isreal(probes).all(axis=1)])) < EPS
    assert diff[4] > 0.15
    reject(lambda: check(a, target, 'A'))
    c, tc = sample('classical')
    c['readout'][1], c['readout'][2] = c['readout'][2], c['readout'][1]
    reject(lambda: check(c, tc, 'classical'))
    b, tb = sample('B')
    b['optical_network']['mixers'][0][2] += 0.01
    reject(lambda: check(b, tb, 'B'))
    joint, tj = sample('joint')
    joint['optical_network']['input_phases'][0] = float('nan')
    reject(lambda: check(joint, tj, 'joint'))
    q, tq = sample('number')
    # Das Vertauschen von 0 und 1 erhält die gesamte Erfolgswahrscheinlichkeit.
    labels = q['labels_5_is_failure']
    assert labels[:2] == [0, 1]
    labels[:2] = [1, 0]
    reject(lambda: check(q, tq, 'number'))
    return diff[4]


def main(root):
    model = root/'modell'
    cases, err = targets(model/'original')
    binary, resolved = read(model/'Netze.json'), read(model/'Zahlnetze.json')
    nets = inventory(binary, resolved)
    assert cases.keys() == nets.keys()
    print('NumPy', np.__version__, '| 921 Endrecords. Max. Abweichung zum Archiv %.3g' % err)
    for group in (PROFILES[:-1], ('number',)):
        result = [check(item, cases[key], key[1]) for key, item in nets.items() if key[1] in group]
        count = sum(len(e) for (_, profile), (_, e, _) in cases.items() if profile in group)
        print(f'PASS | {len(result)} Netze, {count} Effekte, {9*count} Testwahrscheinlichkeiten.')
        print('Maximalfehler Unitarität / Effekte / 9 Sonden / Standard %.3g %.3g %.3g %.3g' %
              tuple(np.max(result, axis=0)))
    gap = negative_tests(binary, resolved, nets, cases)
    print('PASS | 6 Änderungen erkannt. Globale Phase akzeptiert. Konjugationsabstand %.9f' % gap)


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1])

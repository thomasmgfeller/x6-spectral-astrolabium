# SPDX-License-Identifier: Apache-2.0
"""Prüft die Datenvoraussetzungen aus X6/Frueh.lean mit exakten Brüchen.

Eingabe ist ein entpacktes X6_Metrik-Verzeichnis, alternativ das Original-ZIP.
Die Zeitintervalle und der Ausschluss des späten Zweigs bei 18 stammen aus
#525 und #527. Ihre Begründung wird im Volltest der Vorstudie nachgerechnet.
Hier werden keine Programme aus den ZIP-Archiven ausgeführt.
"""
from ast import literal_eval
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile
import json
import re
import sys

HERE = Path(__file__).resolve().parent
PIVOT = {4: 1, 5: 1, 6: 1, 11: 3, 12: 6, 13: 4, 14: 6,
         16: 1, 18: 2, 19: 2, 21: 15}
BASE = 'X6_Autonomie_Schritt_5_Pruefpaket.zip'
SHA = '57f1d9012a455ae76d4f388b545ddce9df6380bbebcfa3face5ef60589c87ae0'


def read(path, name):
    if path.is_dir():
        return (path / name).read_bytes()
    with ZipFile(path) as z:
        return z.read('X6_Metrik/' + name)


def groups():
    text = (HERE / 'X6' / 'Frueh.lean').read_text(encoding='utf-8')
    part = text.split('def grouped (p S F : ℝ) : Prop :=')[1].split('theorem grouped_inequality')[0]
    found = re.findall(r'\(p ≤ ([0-9.]+) ∧ S ≤ ([0-9.]+) ∧ F ≤ ([0-9.]+)\)', part)
    assert len(found) == 5
    return [tuple(map(Q, row)) for row in found]


def table_data():
    text = (HERE / 'X6' / 'FruehDaten.lean').read_text(encoding='utf-8')
    assert 'if i = 22 then 20225 / 256 else 1' in text
    assert '((t.other.lookup i).getD 0 : ℕ) / (1000000 : ℝ)' in text
    assert '(t.gap : ℝ) / 1000000' in text
    records = re.findall(r'^  [|] [.](s[0-9]+[HG]?) => ⟨(.*)⟩$', text, re.M)
    assert len(records) == 10
    data = {name: literal_eval(row) for name, row in records}
    assert set(data) == {'s456', 's11', 's12', 's13', 's14', 's16', 's18',
                         's19', 's21H', 's21G'}
    return data


def check_site(data, j, h, series, T, c, rest, near):
    name = 's456' if j in (4, 5, 6) else ('s21' + series if j == 21 else 's' + str(j))
    pivot, coeff, gap, other, after = data[name]
    assert pivot == h and c[h] <= coeff
    assert T[j][1] - T[h][0] <= Q(gap, 10**6)
    assert [i for i, _ in other] == rest and after == near
    for i, distance in other:
        assert T[j][1] - T[i][0] <= Q(distance, 10**6)
        assert c[i] <= (Q(20225, 256) if i == 22 else 1)


def assign(site, series):
    if site in (4, 5, 6, 11, 14, 16, 19):
        return 0
    if site in (12, 13):
        return 1
    if site == 18:
        return 2
    assert site == 21
    return 3 if series == 'H' else 4


def verify(path):
    if not __debug__:
        raise ValueError('Ohne -O starten')
    path = Path(path)
    payload = read(path, BASE)
    assert sha256(payload).hexdigest() == SHA
    for n in (5, 4):
        with ZipFile(BytesIO(payload)) as arc:
            payload = arc.read(f'X6_Autonomie_Schritt_{n}/X6_Autonomie_Schritt_{n-1}_Pruefpaket.zip')
    with ZipFile(BytesIO(payload)) as arc:
        source = 'X6_Autonomie_Schritt_3/'
        models, _ = json.loads(arc.read(source + 'Vorstudie/Eingaben/Modell.json'))
        boxes = json.loads(arc.read(source + 'Daten/Robust.json'))['cuts']
    table = json.loads(read(path, 'Ortspruefung.json'))
    assert table['denominator'] == 10**6
    assert sorted((r['n'], r['series']) for r in boxes) == [
        (25, 'G'), (25, 'H'), (26, 'G'), (26, 'H')]
    limits = groups()
    data = table_data()
    epsilon = Q(1, 10**11)
    changes = {(15, 16): -epsilon, (16, 18): -epsilon, (17, 18): -epsilon,
               (18, 7): -epsilon, (22, 7): -Q(89, 8), (22, 21): Q(19969, 256)}
    counts = [0]*5
    computed = []
    for box in boxes:
        n, series = box['n'], box['series']
        table_row, = [b for b in table['cases'] if b['n'] == n and b['series'] == series]
        assert sorted(r['site'] for r in table_row['early']) == sorted(PIVOT)
        edges = set(map(tuple, models[str(n)]['E']))
        assert all(i != j for i, j in edges)
        assert all((i, k) in edges for i, j in edges for h, k in edges if j == h)
        T = {int(k): [Q(z, 10**18) for z in interval] for k, interval in box['bounds'].items()}
        T[18][1] = min(T[18][1], Q('5.037'))  # #527, Zweigausschluss
        assert all(lo <= hi for lo, hi in T.values())
        for j, h in PIVOT.items():
            saved, = [r for r in table_row['early'] if r['site'] == j]
            g = assign(j, series)
            counts[g] += 1
            c, a = {}, {}
            for i in range(n):
                if (i, j) not in edges:
                    continue
                level = sum((i, k) in edges and (k, j) in edges for k in range(n))
                coeff = (1, -9, 16, -8, 0)[min(4, level)] + changes.get((i, j), Q(0))
                if coeff > 0:
                    assert T[j][0] > T[i][1]
                    c[i] = coeff
                    a[i] = coeff * (T[j][1] - T[i][0])**2 / 19
            rest = sorted(set(c) - {h})
            near = [i for i in rest if (h, i) in edges]
            check_site(data, j, h, series, T, c, rest, near)
            assert saved['pivot'] == h and saved['after'] == near
            assert all(T[h][1] < T[i][0] for i in near)
            # d_h/d_i - 1 = (t_i - t_h)/d_i. Ein Faktor d_i kürzt sich.
            B = sum((c[i]*(T[j][1]-T[i][0])*(T[i][1]-T[h][0])/19 for i in near), Q(0))
            p = a[h]
            S = sum((a[i] for i in rest), Q(0))
            F = sum((a[i] for i in rest if i not in near), Q(0))
            assert all(0 <= z <= top for z, top in zip((p, S, F), limits[g]))
            L = 2*sum((a[i]*a[k] for i in rest for k in rest if i != k), Q(0)) + 4*p*F
            cap = (p + S + L)/(1 + p + S)
            assert B <= Q(saved['B_upper'], 10**6) <= 1
            assert L <= Q(saved['L_upper'], 10**6) < 1
            assert cap <= Q(saved['cap_upper'], 10**6) < Q('0.926')
            computed.append((B, L, cap, (p + S + S**2 + 4*p*F)/(1 + p + S)))
    assert len(computed) == 44 and counts == [28, 8, 4, 2, 2]
    maxima = [-(-max(column)*10**6//1) for column in zip(*computed)]
    assert max(maxima[2:]) < 926000
    return dict(status='PASS', series_count=2, sites_per_series=22, group_counts=counts,
                upper_x1e6=dict(zip(('B', 'L', 'cap', 'coarse_cap'), maxima)))


if __name__ == '__main__':
    default = HERE.parent / 'X6_Metrik'
    print(json.dumps(verify(Path(sys.argv[1]) if len(sys.argv) > 1 else default), sort_keys=True))

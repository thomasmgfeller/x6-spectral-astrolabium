"""Exact one-birth channels, causal routing and conditional continuation weights.

The preparation prior is a declared uniform comparison design.  It is not a
probability of spontaneous formation of a prefix or of the subsequent N23 stem.
Only the explicitly declared record is supplied to each information decoder.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'quellen'))
from ordnung import bits, future, ideals, induce, join, maxima, read
from wachstum import MODELS, normalization, reverse_paths, signature, step

SIZES = (23, 25, 26)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def manifest(name):
    for row in (ROOT / name).read_text().splitlines():
        digest, filename = row.split(maxsplit=1)
        assert sha256((ROOT / filename).read_bytes()).hexdigest() == digest, filename


def provenance():
    info = json.loads((ROOT / 'Herkunft.json').read_bytes())
    for path, source in info['dateien'].items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == source['sha256'], path
    return info['quellcommit']


def channel(rows):
    """Optimal equal-prior single-record decision, and a decoder with abstention."""
    outputs = sorted(set().union(*(set(row) for row in rows)))
    assert all(sum(row.values()) == 1 for row in rows)
    success = Q()
    safe = [Q(), Q(), Q()]
    detail = {}
    for z in outputs:
        likelihoods = [row.get(z, Q()) for row in rows]
        total = sum(likelihoods)
        if not total:
            continue
        best = max(likelihoods)
        success += best / 3
        support = [k + 1 for k, value in enumerate(likelihoods) if value]
        if len(support) == 1:
            safe[support[0] - 1] += total
        detail[z] = {
            'likelihoods_k_1_2_3': list(map(str, likelihoods)),
            'posterior_bei_gleichem_prior': [str(value / total) for value in likelihoods],
            'MAP_k': [k + 1 for k, value in enumerate(likelihoods) if value == best],
            'sicherer_code': support[0] % 3 if len(support) == 1 else None,
        }
    return {
        'MAP_erfolg': str(success),
        'MAP_fehler': str(1 - success),
        'zufallsbasis': '1/3',
        'sicher_je_k': list(map(str, safe)),
        'sicher_im_mittel': str(sum(safe) / 3),
        'enthaltung_im_mittel': str(1 - sum(safe) / 3),
        'ausgaenge': detail,
    }


def coefficient_bounds(counts):
    support = set().union(*(set(row) for row in counts.values()))
    largest = {s: max(row.get(s, 0) for row in counts.values()) for s in support}
    numerator = [sum(c * comb(r - m, i - m) for (r, m), c in largest.items()
                     if m <= i <= r) for i in range(7)]
    denominator = [comb(6, i) for i in range(7)]
    ratios = [Q(n, 3 * d) for n, d in zip(numerator, denominator)]
    bound = max(ratios)
    slack = [3 * bound * d - n for n, d in zip(numerator, denominator)]
    # t0=1 makes the strict inequality hold, including when some other ti vanish.
    assert slack[0] > 0 and all(c >= 0 for c in slack)
    binary_slack = [denominator[i] - (6 if i in (1, 2) else 0) for i in range(7)]
    assert binary_slack[0] > 0 and all(c >= 0 for c in binary_slack)
    return {
        'annahmen': 'Gemeinsame endliche ti >= 0, t0=1; gleichverteilter Präparationsprior.',
        'lambda_6_0_koeffizienten': denominator,
        'lambda_6_0_minus_6_t1_t2': binary_slack,
        'B_striktes_supremum': '4/9',
        'Z_MAP_zaehler_vor_faktor_ein_drittel': numerator,
        'Z_koeffizientenquotienten': list(map(str, ratios)),
        'Z_striktes_supremum': str(bound),
        'Z_positive_luecke_koeffizienten': list(map(str, slack)),
        'supremumsrichtungen': {'B': 't1 -> infinity', 'Z': 't2 -> infinity'},
        'erreichbarkeit_der_praeparation':
            'Die Präfixe sind vorgegeben. Positive übrige Kopplungen dürfen fixiert bleiben, '
            'während t1 bzw. t2 wächst; die Supremumsgrenzen sind dieselben.',
    }


def birth_channels(prefixes):
    counts = {}
    expanded = {}
    inputs = {}
    for k, prefix in prefixes.items():
        norm = normalization(prefix)
        hist = Counter({(r, m): c for (n, r, m), c in norm.items()})
        counts[k] = hist
        assert hist[2, 1] == k
        for permutation in (list(reversed(range(6))), [3, 5, 0, 4, 2, 1]):
            renamed = induce(prefix, permutation)
            assert Counter((len(list(bits(past))), len(maxima(renamed, past)))
                           for past in ideals(renamed)) == hist
        inputs[str(k)] = {
            'code': k % 3,
            'idealzahl': len(ideals(prefix)),
            'signaturanzahlen': {f'{r},{m}': c for (r, m), c in sorted(hist.items())},
            'normierung_koeffizienten': [comb(6, i) for i in range(7)],
        }
        for past in ideals(prefix):
            expanded[k, past] = prefix + (past,)
    results = {}
    for model in MODELS:
        full_rows = [{f'{r},{m}': c * step(6, r, m, model)
                      for (r, m), c in counts[k].items()} for k in (1, 2, 3)]
        binary_rows = [{'0': 1 - row['2,1'], '1': row['2,1']} for row in full_rows]
        full = channel(full_rows)
        binary = channel(binary_rows)
        assert Q(binary['MAP_erfolg']) == (1 + 2 * step(6, 2, 1, model)) / 3
        # Duplicating one record at 18 sites is an injective recoding of ONE draw.
        copies = [{','.join([z] * 18): value for z, value in row.items()} for row in binary_rows]
        duplicate = channel(copies)
        assert duplicate['MAP_erfolg'] == binary['MAP_erfolg']
        results[model] = {
            'treffer_frueh_n6': [str(k * step(6, 2, 1, model)) for k in (1, 2, 3)],
            'treffer_spaet_n29': [str(k * step(29, 2, 1, model)) for k in (1, 2, 3)],
            'B': binary,
            'Z': full,
            'MAP_erfolg_18_kopien_von_B': duplicate['MAP_erfolg'],
        }
    assert results['p=1/2']['B']['MAP_erfolg'] == '17/48'
    assert results['p=1/2']['Z']['MAP_erfolg'] == '9/16'
    assert results['p=1/2']['Z']['sicher_im_mittel'] == '19/96'
    return {
        'prior': ['1/3', '1/3', '1/3'],
        'k_reihenfolge': [1, 2, 3],
        'code_reihenfolge': [1, 2, 0],
        'eingaben': inputs,
        'modelle': results,
        'allgemeine_schranken': coefficient_bounds(counts),
    }, expanded


def routing(prefixes, expanded, orders, sites):
    cases = {}
    for (k, past), grown in sorted(expanded.items()):
        for n in SIZES:
            early = join(grown, orders[n])
            new_event = 6
            reached = [i for i in sites[n] if early[len(grown) + i] & (1 << new_event)]
            assert reached == sites[n]
            assert induce(early, list(range(7, n + 7))) == orders[n]
            # The late control uses an otherwise identical ideal of the original prefix.
            late_seed = join(prefixes[k], orders[n])
            assert past in ideals(late_seed)
            late = late_seed + (past,)
            late_event = len(late_seed)
            late_reached = [i for i in sites[n] if late[6 + i] & (1 << late_event)]
            assert not late_reached and not future(late)[late_event]
            cases[f'{k}/{past}/N{n}'] = {
                'frueh_alle_18_erreichbar': True,
                'spaet_keine_alte_quelle_erreichbar': True,
                'alte_ordnung_unveraendert': True,
                'geburtsvergangenheit': list(bits(past)),
                'signatur': list(signature(prefixes[k], past)[1:]),
            }
    return {
        'umfang': 'Konstruktiver ordinaler Anschluss; keine dynamische Übertragung bewiesen.',
        'praefixe': len(expanded),
        'geometrien': len(cases),
        'alte_stellplaetze': sites[23],
        'faelle': cases,
    }


def tail_weights(expanded, orders, sites):
    """Condition on the prepared marked J+N23 stem, as in the predecessor study."""
    cases = {}
    common = None
    for (k, past), prefix in sorted(expanded.items()):
        seed = join(prefix, orders[23])
        one = {}
        for n in SIZES:
            target = join(prefix, orders[n])
            # Later dust births never precede any of the retained old actuators.
            for event in range(23, n):
                assert all(not (target[7 + i] & (1 << (7 + event))) for i in sites[23])
            paths, automorphisms = reverse_paths(seed, target, marked=True)
            assert paths
            rows = [{'schritte': [list(sig) for sig in path], 'vielfachheit': count}
                    for path, count in sorted(paths.items())]
            probs = {}
            for model in MODELS:
                p = Q()
                for path, count in paths.items():
                    value = Q(count)
                    for sig in path:
                        value *= step(*sig, model)
                    p += value
                probs[model] = {'bei_festem_H': str(p), 'mit_Stopp': str(p / 4)}
            one[str(n)] = {'pfade': rows, 'gewichte': probs}
            assert automorphisms['aut_start'] == 1
        if common is None:
            common = one
        else:
            assert one == common
        cases[f'{k}/{past}'] = True
    balance = {}
    for model in MODELS:
        selected = [Q(common[str(n)]['gewichte'][model]['mit_Stopp']) for n in SIZES]
        balance[model] = {
            'N23_N25_N26': list(map(str, selected)),
            'rest': str(1 - sum(selected)),
            'summe_mit_rest': '1',
        }
        assert 0 < sum(selected) < 1
    assert balance['p=1/2']['N23_N25_N26'] == ['1/4', '1/33554432', '1/1099511627776']
    return {
        'bedingung': 'J+N23 vorgegeben, alte Platzidentitäten erhalten; H unabhängig uniform 0,1,2,3.',
        'nicht_berechnet': 'Spontane Erzeugungsgewichte des ganzen N23-Stamms nach der Frühgeburt.',
        'alle_32_praefixe_identisch': cases,
        'gemeinsame_endtypen': common,
        'bilanz': balance,
        'allgemeine_aussage': 'Identische (n,r,m)-Pfadprofile und Vielfachheiten für alle 32 Präfixe; '
                             'damit identische Zielgewichte für jede gemeinsame Kopplungsfolge.',
        'spaeter_staubrecord_vor_alten_stellorten': False,
        'rueckkopplungsgrenze': 'Die neuen Staubereignisse von N25/N26 liegen vor keinem der 18 '
                               'alten Stellereignisse. Ein kausaler späterer Record kann die '
                               'Befehle dieser bereits vorhandenen Ereignisse nicht informieren.',
    }


def run():
    manifest('VORAB.sha256')
    source = provenance()
    prefixes = {k: read(ROOT / 'daten' / f'Fruehideal_{k}.json') for k in (1, 2, 3)}
    orders = {n: read(ROOT / 'daten' / f'N{n}.json') for n in SIZES}
    sites = {n: json.loads((ROOT / 'daten' / f'N{n}.json').read_bytes())['sites'] for n in SIZES}
    assert all(len(sites[n]) == 18 and sites[n] == sites[23] for n in SIZES)
    birth, expanded = birth_channels(prefixes)
    return {
        'basiscommit': source,
        'geburtskanal': birth,
        'kausaler_anschluss': routing(prefixes, expanded, orders, sites),
        'fortsetzungen': tail_weights(expanded, orders, sites),
        'physikalische_grenzen': {
            'markierung_des_messereignisses': 'Protokollannahme; relationale Realisierung offen.',
            'quelle_aus_gemeinsamer_wirkung': 'NOT_RUN',
            'retardierter_informationstransport': 'NOT_RUN',
            'P3': 'HOLD', 'pilotradien_8': 'NOT_RUN', 'P3_pruefpunkte_60': 'NOT_RUN',
        },
    }


def main():
    if not __debug__:
        raise SystemExit('Die Prüfer benötigen Python ohne -O.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--erzeugen', action='store_true')
    args = parser.parse_args()
    if not args.erzeugen:
        manifest('SHA256SUMS')
    result = run()
    path = ROOT / 'Pruefregister.json'
    payload = encoded(result)
    if args.erzeugen:
        path.write_bytes(payload)
    else:
        assert path.read_bytes() == payload
    print('Frühe Geburt: alle 32 Ideale exakt normiert.')
    for model, row in result['geburtskanal']['modelle'].items():
        print(model, 'Treffer', row['treffer_frueh_n6'],
              'MAP B/Z', row['B']['MAP_erfolg'], row['Z']['MAP_erfolg'],
              'sicher mit Enthaltung', row['Z']['sicher_im_mittel'])
    print('96 frühe/späte Anschlusskontrollen PASS; 32 identische bedingte Fortsetzungen.')
    print('P3 HOLD; acht Pilotradien und 60 P3-Prüfpunkte NOT_RUN.')


if __name__ == '__main__':
    main()

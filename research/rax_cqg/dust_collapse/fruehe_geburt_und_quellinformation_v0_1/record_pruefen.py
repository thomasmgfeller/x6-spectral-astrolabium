"""Replay the local record classifier on every declared birth and extension."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'quellen'))
from ordnung import bits, ideals, join, read
from record_auslesen import read_record


def document(order):
    return {'nodes': list(range(len(order))),
            'edges': [[a, b] for b, mask in enumerate(order) for a in bits(mask)]}


def main():
    if not __debug__:
        raise SystemExit('Die Record-Prüfung benötigt Python ohne -O.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--erzeugen', action='store_true')
    args = parser.parse_args()
    result, example = {}, None
    for k in (1, 2, 3):
        prefix = read(ROOT / 'daten' / f'Fruehideal_{k}.json')
        for past in ideals(prefix):
            born = prefix + (past,)
            doc = document(born)
            answer = read_record(doc, 6)
            assert k in answer['kandidaten_k']
            if answer['status'] == 'EINDEUTIG':
                assert answer['code'] == k % 3
            for n in (23, 25, 26):
                later = document(join(born, read(ROOT / 'daten' / f'N{n}.json')))
                assert read_record(later, 6) == answer
            names = {i: f'ort_{103 - 7 * i}' for i in range(7)}
            renamed = {'nodes': [names[i] for i in reversed(doc['nodes'])],
                       'edges': [[names[a], names[b]] for a, b in reversed(doc['edges'])]}
            assert read_record(renamed, names[6]) == answer
            result[f'{k}/{past}'] = answer
            if k == 1 and answer['status'] == 'EINDEUTIG':
                example = doc
    assert len(result) == 32 and example is not None
    outputs = [('Recordregister.json', result, True), ('Beispiel_Record.json', example, False)]
    for name, data, sort in outputs:
        payload = json.dumps(data, ensure_ascii=False, sort_keys=sort, indent=2) + '\n'
        if args.erzeugen:
            (ROOT / name).write_text(payload)
        else:
            assert (ROOT / name).read_text() == payload
    print('Record-Leser: 32 Geburten, 96 Zukunftserweiterungen, 32 Umlabelungen bestätigt.')


if __name__ == '__main__':
    main()

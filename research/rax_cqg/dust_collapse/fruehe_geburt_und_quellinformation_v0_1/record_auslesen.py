"""Read only the intrinsic (r,m) signature of a marked early measurement event.

An output identifies a member of the THREE declared preparations, not an
arbitrary causal set.  The event marker is supplied by the protocol; a physical
implementation must establish it relationally.  No whole-prefix code is read.
"""
import argparse
import json
from pathlib import Path


# Supports of the independently enumerated one-birth channels, not fitted data.
# Multiplicities and probabilities are separately reconstructed in both checkers.
def support_table():
    register = json.loads((Path(__file__).resolve().parent / 'Pruefregister.json').read_bytes())
    result = {}
    for k, row in register['geburtskanal']['eingaben'].items():
        for signature in row['signaturanzahlen']:
            result.setdefault(tuple(map(int, signature.split(','))), []).append(int(k))
    return {sig: sorted(candidates) for sig, candidates in result.items()}


def read_record(doc, marked_event):
    nodes = doc['nodes']
    if marked_event not in nodes or len(nodes) != len(set(nodes)):
        raise ValueError('A unique declared measurement event and distinct nodes are required.')
    edges = set(map(tuple, doc['edges']))
    if any(a not in nodes or b not in nodes for a, b in edges):
        raise ValueError('Edge endpoint is missing from nodes.')
    # Obtain the causal past solely by following predecessor links from e.
    past = set()
    frontier = {marked_event}
    while frontier:
        following = {a for a, b in edges if b in frontier} - past
        past.update(following)
        frontier = following
    if marked_event in past:
        raise ValueError('The measurement event lies on a directed cycle.')
    local = {(a, b) for a, b in edges if a in past and b in past}
    changed = True
    while changed:
        expanded = local | {(a, d) for a, b in local for c, d in local if b == c}
        changed = expanded != local
        local = expanded
    if any(a == b for a, b in local):
        raise ValueError('The measurement past is not a strict order.')
    maxima = {a for a in past if not any(u == a for u, v in local)}
    sig = (len(past), len(maxima))
    candidates = support_table().get(sig, [])
    return {
        'beobachtung': {'r': sig[0], 'm': sig[1]},
        'kandidaten_k': candidates,
        'status': 'EINDEUTIG' if len(candidates) == 1 else 'HOLD' if candidates else 'AUSSERHALB_MODELL',
        'code': candidates[0] % 3 if len(candidates) == 1 else None,
        'bedeutung': 'Nur Klassifikation innerhalb der drei deklarierten Präparationen; keine Endtyp-Auswahl.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='JSON nodes/edges with a protocol-marked early event.')
    parser.add_argument('--ereignis', required=True, help='Event label encoded as a JSON value, e.g. 6.')
    args = parser.parse_args()
    result = read_record(json.loads(args.input.read_bytes()), json.loads(args.ereignis))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

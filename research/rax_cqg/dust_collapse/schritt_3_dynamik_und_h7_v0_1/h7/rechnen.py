"""H7-Zeugentest, ohne Projektcode oder externe Python-Pakete. Python 3.10+."""
import argparse
from itertools import permutations
import json
from pathlib import Path


def relation(zeilen):
    n = len(zeilen)
    if n != 7 or any(not isinstance(row, str) or len(row) != n or set(row) - {'0', '1'}
                     for row in zeilen):
        raise ValueError('Jede Matrix muss aus sieben Zeilen mit je sieben Bits bestehen.')
    kanten = {(i, j) for i in range(n) for j in range(n) if zeilen[i][j] == '1'}
    if any(i == j for i, j in kanten):
        raise ValueError('Die Relation enthält eine Schleife.')
    if any((i, k) not in kanten for i, j in kanten for u, k in kanten if j == u):
        raise ValueError('Die Matrix enthält nicht die volle transitive Relation.')
    return kanten


def chi(matrix):
    """Entwickle det(t I − M) nach Permutationen direkt über Z[t]."""
    n = len(matrix)
    summe = [0] * (n + 1)
    for p in permutations(range(n)):
        invers = sum(p[i] > p[j] for j in range(n) for i in range(j))
        # Koeffizienten während der Rechnung in aufsteigender Potenzreihenfolge.
        summand = [(-1)**invers]
        for i, j in enumerate(p):
            if i != j and matrix[i][j] == 0:
                summand = []
                break
            konstant = [-matrix[i][j] * a for a in summand]
            if i == j:
                konstant.append(0)
                for k, a in enumerate(summand):
                    konstant[k + 1] += a
            summand = konstant
        for k, a in enumerate(summand):
            summe[k] += a
    return list(reversed(summe))


def signatur(n, e):
    indizes = range(n)
    vor = [{j for j in indizes if (j, i) in e} for i in indizes]
    nach = [{j for j in indizes if (i, j) in e} for i in indizes]
    s = [[int((i, j) in e) + int((j, i) in e) for j in indizes] for i in indizes]
    a = [[int((i, j) in e) - int((j, i) in e) for j in indizes] for i in indizes]
    # Die Skalarprodukte der Ein-/Ausgangsspalten sind Schnittzahlen.
    k = [[2 * (len(vor[i] & vor[j]) - len(nach[i] & nach[j])) for j in indizes]
         for i in indizes]
    kommutator = [[sum(s[i][h]*a[h][j] - a[i][h]*s[h][j] for h in indizes)
                   for j in indizes] for i in indizes]
    if k != kommutator:
        raise ArithmeticError('K in den zwei Darstellungen widersprüchlich.')
    def gabeln(mengen):
        return sum(len(m) * (len(m)-1) // 2 for m in mengen)
    return dict(n=n, chi_S=chi(s), chi_A=chi(a), chi_K=chi(k),
                n_min=sum(not m for m in vor), n_max=sum(not m for m in nach),
                W_future=gabeln(nach), W_past=gabeln(vor))


def bijektionen(n, quelle, ziel):
    if len(quelle) != len(ziel):
        return 0
    return sum(all((p[i], p[j]) in ziel for i, j in quelle) for p in permutations(range(n)))


def diagnose(n, e):
    isolierte = [v for v in range(n) if all(v != i and v != j for i,j in e)]
    erweiterungen = sum(all(rang[i] < rang[j] for i,j in e) for rang in permutations(range(n)))
    return dict(Relationen=len(e), isolierte_Labels=isolierte, lineare_Erweiterungen=erweiterungen,
                Automorphismen=bijektionen(n, e, e))


def auswerten(paar):
    if set(paar) != {'P', 'Q'}:
        raise ValueError('Erwartet werden die Matrizen P und Q.')
    p, q = (relation(paar[key]) for key in ('P','Q'))
    n = len(paar['P'])
    sig = {label:signatur(n, e) for label,e in [('P',p),('Q',q)]}
    return {'Signaturen':sig, 'Signaturgleichheit':sig['P'] == sig['Q'],
            'Isomorphismen_P_nach_Q':bijektionen(n,p,q),
            'Isomorphismen_P_nach_Q_op':bijektionen(n,p,{(j,i) for i,j in q}),
            'Diagnostik':{label:diagnose(n,e) for label,e in [('P',p),('Q',q)]}}


def berechnen():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('matrizen', type=Path)
    args = parser.parse_args()
    result = auswerten(json.loads(args.matrizen.read_bytes()))
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))


if __name__ == '__main__':
    berechnen()

"""Vergleicht die Rechnung explizit mit dem archivierten Paar und prüft Kontrollen."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from rechnen import auswerten, bijektionen, chi, relation, signatur

ROOT = Path(__file__).resolve().parent
REF = ROOT/'abgleich'


def check(bedingung, text):
    if not bedingung:
        raise ValueError(text)


def as_rows(n, e):
    return [''.join('1' if (i,j) in e else '0' for j in range(n)) for i in range(n)]


def pruefen():
    pair = json.loads((ROOT/'auftrag/Matrizen.json').read_bytes())
    actual = auswerten(pair)
    source = json.loads((REF/'Quellen.json').read_bytes())
    for key, path in [('research/lorentz_n7_complete/results/counterexamples.json','Archiv_Gegenpaare.json'),
                      ('research/lorentz_n7_complete/contract.json','Archiv_Vertrag.json'),
                      ('NOTICE','NOTICE'),('LICENSE','LICENSE')]:
        check(sha256((REF/path).read_bytes()).hexdigest() == source['SHA256_Quelldateien'][key],
              'Abweichende Quelle '+path)
    archive = json.loads((REF/'Archiv_Gegenpaare.json').read_bytes())[0]
    check(archive['ids'] == [source['P'],source['Q']], 'IDs')
    check(not archive['isomorphic'] and not archive['dual_isomorphic'], 'Archivpaar')
    for label,side in [('P','left'),('Q','right')]:
        record = archive[side]
        check(record['relation_rows'] == pair[label], 'Übertragung '+label)
        f = record['features']
        poly_s,poly_a,poly_k = f['polynomials_S_A_K']
        nmin,nmax = f['minimal_maximal']
        expected = dict(n=record['n'],chi_S=poly_s,chi_A=poly_a,chi_K=poly_k,
                        n_min=nmin,n_max=nmax,W_future=f['W_future'],W_past=f['W_past'])
        check(expected==actual['Signaturen'][label], 'Archivsignatur '+label)
        diag=actual['Diagnostik'][label]
        check(diag['lineare_Erweiterungen']==record['linear_extensions'] and
              diag['Automorphismen']==record['automorphisms'] and diag['Relationen']==f['relations'] and
              len(diag['isolierte_Labels']) == f['degree_pairs'].count([0,0]), 'Archivdiagnose '+label)
    check(actual['Signaturgleichheit'] and actual['Isomorphismen_P_nach_Q']==0 and
          actual['Isomorphismen_P_nach_Q_op']==0, 'Hauptvergleich')
    p=relation(pair['P']);q=relation(pair['Q'])
    n=len(pair['P'])
    perm=(4,0,6,2,3,1,5)
    relabel={(perm[i],perm[j]) for i,j in p}
    pos = auswerten({'P':pair['P'],'Q':as_rows(n,relabel)})
    check(pos['Signaturgleichheit'] and pos['Isomorphismen_P_nach_Q']==2, 'Umbenennung')
    dual={(j,i) for i,j in p}
    sign_dual=signatur(n,dual)
    orig=actual['Signaturen']['P']
    check(bijektionen(n,p,dual)==0 and sign_dual['W_future']==orig['W_past'] and
          sign_dual['W_past']==orig['W_future'] and sign_dual['chi_A']==orig['chi_A'] and
          sign_dual['chi_S']==orig['chi_S'] and
          sign_dual['chi_K']==[(-1)**j*a for j,a in enumerate(orig['chi_K'])], 'Dualität')
    check(chi([[2,0,0],[0,-1,0],[0,0,3]]) == [1,-4,1,6], 'Diagonalmatrix')
    entfernt=q-{(0,6)}
    check(7==len(relation(as_rows(n,entfernt))) and signatur(n,entfernt)['chi_S']!=orig['chi_S'],
          'Bewusst geänderte gültige Ordnung')
    try:
        relation(as_rows(n,p-{(2,6)}))
    except ValueError:
        pass
    else:
        raise ValueError('Nichttransitive Eingabe irrtümlich akzeptiert')
    fresh=subprocess.check_output([sys.executable,'-I','-B',str(ROOT/'rechnen.py'),str(ROOT/'auftrag/Matrizen.json')])
    check(fresh==(REF/'Lokale_Nachrechnung.json').read_bytes(), 'Bytevergleich')
    print('PASS · archivierte Matrizen und acht Signaturfelder, Bijektionen, Dualität, '
          'Umbenennung, veränderte Ordnung, Nichttransitivität und isolierte Wiederholung.')


if __name__=='__main__':
    pruefen()

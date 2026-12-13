"""Offline replay and independent reconciliation of the declared scalar study."""
from contextlib import redirect_stdout
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import argparse
import io
import json
import sys

ROOT=Path(__file__).resolve().parent


def normalized(value):
    return json.loads(json.dumps(value))


def read(name):
    return json.loads((ROOT/name).read_text())


def replay(write_summary=False):
    if not __debug__:
        raise SystemExit('Prüfer ohne -O ausführen: Assertions gehören zum Vertrag.')
    manifest=ROOT/'SHA256SUMS'
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            expected,name=line.split(maxsplit=1)
            assert sha256((ROOT/name).read_bytes()).hexdigest()==expected,name
    elif not write_summary:
        raise SystemExit('SHA256SUMS fehlt.')
    with ZipFile(ROOT/'archiv/N19.zip') as archive:
        for path,local in [('Paar.json','N19_Paar.json'),('basis/zweig.json','N19_zweig.json'),
                           ('basis/vorversuch.json','N19_vorversuch.json')]:
            assert archive.read(path)==(ROOT/'eingaben'/local).read_bytes()
    import quellenlauf
    import unabhaengig_pruefen
    import audit_steuerung
    import variationspruefung
    import abgleichen
    print('1/5 Hauptlauf: kausale Vorwärtseinsetzung und Zielzertifikate.',flush=True)
    primary=quellenlauf.compute_report()
    assert normalized(primary)==read('Ergebnisse.json')
    print('2/5 Unabhängige Rekonstruktion: Fraction/Gauss, Umbenennungen und Ränge.',flush=True)
    model_raw=(ROOT/'eingaben/modell.json').read_bytes()
    with redirect_stdout(io.StringIO()):
        independent=unabhaengig_pruefen.audit(json.loads(model_raw))
    independent['model_sha256']=sha256(model_raw).hexdigest()
    independent['verifier_sha256']=sha256((ROOT/'unabhaengig_pruefen.py').read_bytes()).hexdigest()
    assert normalized(independent)==read('Unabhaengige_Ergebnisse.json')
    print('3/5 Steuerungsaudit: Empfängeridentität, Materialstütze, Quellenzeichen.',flush=True)
    steering=audit_steuerung.run()
    assert normalized(steering)==read('Steuerungspruefung.json')
    first=primary['response_classes']['N23/r11']
    nodes=first['free_nodes'];row=first['G'][nodes.index('v22')]
    restricted=[row[nodes.index(s)] for s in primary['source_sites']]
    assert restricted==[-1]+[0]*17
    print('4/5 Symbolische Variation und deklarierte Negativkontrollen.',flush=True)
    variation=variationspruefung.compute_report()
    assert normalized(variation)==read('Variationsregister.json')
    print('5/5 Exakter Abgleich der getrennten Rechenwege.',flush=True)
    comparison=abgleichen.run(write=False)
    assert normalized(comparison)==read('Abgleich.json')
    summary={
        'execution_status':'PASS',
        'contract_sha256':primary['contract_sha256'],
        'source_commit':primary['source_commit'],
        'response_geometries':primary['counts']['geometries'],
        'independently_matched_response_entries':comparison['counts']['G_entries'],
        'forbidden_response_entries_exact_zero':primary['counts']['forbidden_response_entries'],
        'single_attachment_feasible':'192/192',
        'both_attachments_per_endtype_feasible':'0/96',
        'shared_all_six_feasible':'0/32',
        'diagnostic_remove_v11_feasible':'32/32; phi(v11)=26',
        'strict_target_contract':'FAIL_BY_EXACT_CERTIFICATE',
        'symbolic_variation_checks':variation['mathematical_check_count'],
        'n19_reference_coefficients':121,
        'required_source_sign':'phi(v22)=1 forces normalized j(v1)=-1',
        'dust_geometry_dynamics':'NOT_IMPLEMENTED',
        'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN'}
    if write_summary:
        (ROOT/'Validierung.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
    else:
        assert summary==read('Validierung.json')
    print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True)
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-summary',action='store_true')
    replay(parser.parse_args().write_summary)

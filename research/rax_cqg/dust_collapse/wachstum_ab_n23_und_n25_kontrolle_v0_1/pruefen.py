"""Replay the prediction before opening the held-out order; Python standard library."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from ordnung import future,induce,isomorphisms,join,read
from wachstum import MODELS,SIZES,project,study

ROOT=Path(__file__).resolve().parent

def digest(data):
    return sha256(data).hexdigest()

def encode(obj):
    return (json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()

def manifest(name):
    for line in (ROOT/name).read_text().splitlines():
        h,p=line.split(maxsplit=1)
        assert digest((ROOT/p).read_bytes())==h,p

def short(out):
    for k,s in out.items():
        print('Code',k,'Zielgewichte', [s['faelle'][str(n)]['unmarkiert']['gewichte']['p=1/2']['mit_Stopp'] for n in SIZES],
              'Kontrolle',s['kontrolle_bedingt_auf_geburt']['p=1/2'])

def main():
    if not __debug__:
        raise SystemExit('Bitte ohne -O starten.')
    cli=argparse.ArgumentParser()
    cli.add_argument('--vorhersage-festlegen',action='store_true')
    cli.add_argument('--register-erzeugen',action='store_true')
    args=cli.parse_args()
    if not args.vorhersage_festlegen and not args.register_erzeugen:
        manifest('SHA256SUMS')
    manifest('VORAB.sha256')
    manifest('METHODEN.sha256')
    folder=ROOT/'daten'
    archive=lambda name: read(folder/(name+'.json'))
    prefixes={k:archive(f'Fruehideal_{k}') for k in (1,2,3)}
    old,larger=archive('N23'),archive('N26')
    predicted,mates,tip=project(old,larger)
    ans=study(prefixes,old,predicted,larger)
    prediction={'basis_ohne_N25':{p.name:digest(p.read_bytes()) for p in sorted(folder.glob('*.json')) if p.stem!='N25'},
                'entfernbare_geschwister':mates,'endort':tip,
                'vorhergesagte_ordnung':{'vorgaengermasken':list(predicted),'relationen':sum(mask.bit_count() for mask in predicted)},
                'erwartete_register':ans}
    pred_file=ROOT/'Vorhersage.json'
    expected=encode(prediction)
    if args.vorhersage_festlegen:
        assert not (folder/'N25.json').exists(), 'N25 darf beim ursprünglichen Festlegen noch nicht bereitgestellt sein.'
        assert not pred_file.exists()
        pred_file.write_bytes(expected)
        (ROOT/'VORHERSAGE.sha256').write_text(digest(expected)+'  Vorhersage.json\n')
        print('Vorhersage fixiert',digest(expected))
        short(ans)
        return
    manifest('VORHERSAGE.sha256')
    assert pred_file.read_bytes()==expected
    actual=archive('N25')
    assert isomorphisms(predicted,actual,len(old))>0 and isomorphisms(predicted,actual)>0
    result=study(prefixes,old,actual,larger)
    assert ans==result
    first=result['1']
    for r in result.values():
        for n in SIZES:
            for marking in ('markiert','unmarkiert'):
                for field in ['pfade','gewichte']:
                    assert r['faelle'][str(n)][marking][field]==first['faelle'][str(n)][marking][field]
    assert [result[str(k%3)]['kontroll_ideale'] for k in (1,2,3)]==[1,2,3]
    record=dict(quelle_N25_sha256=digest((folder/'N25.json').read_bytes()),vorhersage_sha256=digest(expected),
                vergleich_N25=dict(markierte_isomorphismen=isomorphisms(predicted,actual,len(old)),
                                   unmarkierte_isomorphismen=isomorphisms(predicted,actual),identische_relation=predicted==actual),
                ergebnis=result)
    path=ROOT/'Pruefregister.json'
    if args.register_erzeugen:
        path.write_bytes(encode(record))
    else:
        assert path.read_bytes()==encode(record)
    short(result)
    print('N25 und beide unabhängigen Zählwege bestätigt.')

if __name__=='__main__':
    main()

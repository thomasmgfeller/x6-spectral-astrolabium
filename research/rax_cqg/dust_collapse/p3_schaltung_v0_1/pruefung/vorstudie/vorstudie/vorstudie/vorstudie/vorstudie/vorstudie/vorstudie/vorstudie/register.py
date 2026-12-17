# SPDX-License-Identifier: Apache-2.0
"""Durchsuchbares Verzeichnis. Texttreffer sind keine physikalischen Prüffälle."""
from pathlib import Path
import json,re,hashlib,sys
H=Path(__file__).resolve().parent
S=H/'quellen'
def run():
    provenance=json.loads((S/'Herkunft.json').read_bytes())
    for name,a in provenance['dateien'].items():
        assert hashlib.sha256((S/name).read_bytes()).hexdigest()==a['sha256']
    rows=(S/'Archiv.md').read_text().splitlines()
    folders=json.loads((S/'Ordner.json').read_bytes())
    table=json.loads((H/'Katalog.json').read_bytes())
    assert sorted(table)==list(map(str,range(15,27)))
    matches={}
    for k,v in table.items():
        pat=re.compile(r'(?<![a-z0-9])N'+k+'(?![0-9])',re.I)
        hits=[j for j,line in enumerate(rows,1)if pat.search(line)]
        found=[s for s in folders if pat.search(s)]
        matches[k]=dict(zeilen=hits,ordner=found)
        for e in v:
            assert all(1<=j<=len(rows)for j in e['zeilen'])
            assert any(e['pfad']in rows[j-1]for j in e['zeilen'])
            assert e['pfad'].split('/')[0]in folders
            assert all(e[i].strip()for i in ('kurz','status','befund','grenze'))
    return dict(treffer=matches,ordner_gesamt=len(folders),zeilen_gesamt=len(rows),
                n_ordner=len(set(f for x in matches.values()for f in x['ordner'])),
                n_zeilen=len(set(f for x in matches.values()for f in x['zeilen'])),
                ausgewaehlt=sum(len(v)for v in table.values()))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    f=H/'daten/Fundstellen.json'
    data=(json.dumps(run(),indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    if '--generate'in sys.argv:f.write_bytes(data)
    assert f.read_bytes()==data
    print('PASS Herkunft, Textsuche, Belegstellen N15 bis N26')

# SPDX-License-Identifier: Apache-2.0
"""Trennt die Eingaben der Rechnung, die stationäre Kontrolle und den späteren Vergleich."""
import hashlib,json,sys,subprocess,tempfile,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
D=ROOT/'daten'
def read(p):return json.loads(p.read_bytes())
def check():
    for row in (ROOT/'Methodenstand.sha256').read_text().splitlines():
        h,p=row.split('  ')
        assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
    for name in ('intervall.py','vertrag.json'):
        assert (ROOT/'kern'/name).read_bytes()==(V/'kern'/name).read_bytes()
    plan=read(ROOT/'Plan.json')
    assert plan['lasten']==plan['gleiches_feld']==['-1/1000000','1/1000000']
    assert plan['orte']==[8,9,10]and plan['orte_voll']==[8]and plan['umgebung']=='1/10000'
def prepare():
    m=read(V/'daten/Eingaben.json')
    tags=sorted(m)
    assert tags==[f'{n}_{w}'for n in (25,26)for w in (2042,2045,2051,2054)]
    return tags,[dict(**m[t]['start'],B=m[t]['endkraft'])for t in tags]
def run():
    check()
    tags,src=prepare()
    with tempfile.TemporaryDirectory()as tmp:
        for name in ('intervall.py','vertrag.json','kraft.py'):shutil.copyfile(ROOT/'kern'/name,Path(tmp)/name)
        r=subprocess.check_output([sys.executable,'-IBS','kraft.py'],input=json.dumps(src).encode(),cwd=tmp)
    return dict(zip(tags,json.loads(r),strict=True))
def save(data,name,write):
    raw=(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True,default=str)+'\n').encode()
    if write:(D/name).write_bytes(raw)
    assert (D/name).read_bytes()==raw,name
if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne Optimierung starten')
    new='--generate'in sys.argv
    out=run()
    save(out,'Endantwort.json',new)
    print('PASS 8 Fortsetzungen | 24 Sektoren | 72 Parameterschläuche | 144 Endpunkte',flush=True)
    if '--kernel'in sys.argv:sys.exit(0)
    full=subprocess.check_output([sys.executable,'-IBS',str(ROOT/'gesamt.py'),str(int(sys.argv[1]))])
    assert (D/'Gesamt.json').read_bytes()==full
    print('PASS 24 stationäre Rechnungen mit freier Vorgeschichte',flush=True)
    sys.path.insert(0,str(ROOT))
    from abgleich import compare
    save(compare(out,json.loads(full)),'Abgleich.json',new)

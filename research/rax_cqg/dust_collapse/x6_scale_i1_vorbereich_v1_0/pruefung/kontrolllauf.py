# SPDX-License-Identifier: Apache-2.0
"""Prüflauf ohne Antworttafeln und ohne frühere Lösungszentren."""
from pathlib import Path
import sys,subprocess,tempfile,shutil,hashlib,json
if not __debug__:raise RuntimeError("Ohne -O starten.")
ROOT=Path(__file__).resolve().parent
def run(cwd,*args):
    p=subprocess.run([sys.executable,'-IBS',*args],cwd=cwd,stdout=subprocess.PIPE,check=True)
    return p.stdout.decode('utf-8').replace('\r\n','\n')
def isoliert():
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for name in ('schalter.py','feld.py','nachweis.py','regler.py','stufentest.py','beispiele.py','schnitt.py',
                     'old/entwurf.py','old/i13/Modell.json','old/i13/basis.py','old/i13/arithmetik.py',
                     'old/i13/intervalle.py','old/i13/modell.py'):
            (tmp/name).parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(ROOT/name,tmp/name)
        for name in ('schnitt.py','nachweis.py'):
            print(run(tmp,name).strip(),flush=True)
        data=run(tmp,'beispiele.py')
        assert data==(ROOT/'Beispiele.json').read_text(encoding='utf-8')
        for a in ('0','3/2000000000','-3/2000000000'):
            print(run(tmp,'regler.py','L','1941','-1','--',a).strip())
        print('PASS 84 Referenzfälle mit direkter Einsetzung. Keine Tafeln oder Lösungszentren im Prüfordner.')
        return json.loads(data)
def pruefe():
    records=isoliert()
    print(run(ROOT,'schalter.py').strip())
    sys.path.insert(0,str(ROOT/'old'))
    from empfaenger import antwort,signal,Q
    count=0
    for x in records:
        if x['a']!='0' or x['Variante']: continue
        mode=x['Modus']
        d=Q(x['D'])/10**6
        m,t=signal(mode,d)
        p=m-(2*x['N']-51)*t
        a,b=antwort(mode,d,p)
        for v,(l,h) in zip((x['x'],x['y']),(a,b),strict=True):
            assert l-Q('5.01e-25')<Q(v)<h+Q('5.01e-25')
        count+=1
    assert count==6
    print('PASS Nachträglicher Abgleich mit sechs Paaren der Vorstudie.')
if __name__=='__main__':pruefe()

# SPDX-License-Identifier: Apache-2.0
"""Messfolgen ausschliesslich aus den gespeicherten Anzeigen erneut lesen."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from leser import estimate,tick,ONE
R=Path(__file__).resolve().parent/'daten'
def forbidden(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('Beschädigte Daten durchgelassen')
def replay(log,n,e):
    g=None;hist=[];est=[];stop=None
    for i,a in enumerate(log['Messung']):
        try:r=estimate(hist,a,ONE/n,ONE/e,g)
        except ValueError as ex:
            stop={'Ort':str(i+8)if i<3 else 'X'+str(i-2),'Grund':str(ex)}
            break
        hist.append(a)
        if i==1:g=r['Gang']
        if i>=2:est.append(r['Prognose'])
    assert log['Abbruch']==stop
    # Erst jetzt werden die Vergleichswerte der Folge geöffnet.
    if est:
        ref=hist[1]['feld']
        for span,q in zip(est,log['Ergebnis'],strict=True):
            assert span.pack(24)==q['Prognose']
            err=span/(tick(q['Ziel'])-tick(ref))-1
            assert err.pack(24)==q['Fehler']
            ref=q['Ziel']
    else:assert not log['Ergebnis']
    return len(est)
def run():
    logs=[]
    for p in sorted(R.glob('Signale_*.json')):
        s=json.loads(p.read_bytes())
        for tag,u in s.items():
            n,e=map(int,tag.split('_'))
            logs.append((u,n,e))
    logs.extend((log,128,16384)for log in json.loads((R/'Transfer_Signale.json').read_bytes()).values())
    assert len(logs)==282
    count=sum(replay(*z)for z in logs)
    a,b,c=logs[-1][0]['Messung'][:3]
    K=ONE/128;eta=ONE/16384
    g=estimate([a],b,K,eta,None)['Gang']
    for bad in [dict(c,feld=100),dict(c,vorher=a['id']),dict(c,rad=c['rad'][:6]),dict(c,winkel=b['winkel']),dict(c,tempo=[3,4])]:
        forbidden(lambda:estimate([a,b],bad,K,eta,g))
    forbidden(lambda:estimate([a,b],c,K,eta,None))
    forbidden(lambda:estimate([a],b,K,eta,g))
    print('PASS 282 Messfolgen,',count,'Prognosen und sieben absichtlich unzulässige Eingaben')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

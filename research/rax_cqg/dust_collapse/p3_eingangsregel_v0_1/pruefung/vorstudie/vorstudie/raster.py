# SPDX-License-Identifier: Apache-2.0
"""Ein Vorwärtsschritt pro eindeutigem Präfix. Nur die Zählerwerte gelangen zum Leser."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import *
import ablesung as a
import probe
def quant(x):
    j=round(Q(x.mid()*N,B))
    assert (j-1)*B<=x.a*N<=x.b*N<=(j+1)*B
    return j
def flatten(z):
    return [z['q'],*z['Y'],*z['O'],z['S'],z['D'],z['M']]
def probecheck(actual,other):
    # Die Gegenrechnung führt alle Wärmeanteile gemeinsam.
    x=flatten(actual);y=flatten(other)
    x[6]+=actual['C']
    return max(abs(v.mid()/B-w)for v,w in zip(x,y,strict=True))
def blocked(rows):
    try:a.trial(rows)
    except ValueError:return
    raise AssertionError('Negativkontrolle nicht erkannt')
def test():
    results=[];raw=[];ids=[];ns=0;err=0
    ref=probe.probe()
    audit=load(ROOT/'daten/Bereiche.json')
    examples={};count=0
    for tag,mode,H,chain in h.cases():
        name=tag+'/'+mode
        states={'':initial()};dossier={};known={};test9={}
        # Die drei zulässigen Fortsetzungen verwenden dieselbe frühere Signatur.
        for key in h.KEYS:
            u=key[:-1];n=7+len(key)
            event,old,stock=chain[key]
            sid=h.a.seal([event,old,stock])
            prev=states[u]
            seal=h.a.seal(enc(prev,72))
            j,C=arrivals(event,H,n,num(h.L[key[-1]]))
            after=advance(prev,j,C)
            assert h.a.seal(enc(prev,72))==seal
            for field,items in stock.items():
                for adr,z in items.items():meet(after['P'][field+adr],read(z))
            states[key]=after
            record=after['records'][-1]
            known[key]=read(event['x'][0])
            if set(key)=={'0'}:
                err=max(err,probecheck(record,ref[name][n-8]));ns+=1
            for label in ('Y','O','D','W','M','V','S','q'):
                bound=audit[name]['Belastet'][n-8][label]
                inside=enc(record[label])
                def sub(v,g):
                    if isinstance(v[0],list):return all(sub(i,k)for i,k in zip(v,g,strict=True))
                    return g[0]<=v[0]<=v[1]<=g[1]
                assert sub(inside,bound),(name,key,label)
            obs=dict(Ereignis=n,Reihe=name,Last=key,Vorher=dossier[u]['Siegel']if u else None,
                Feld=quant(known[key]),Winkel=list(map(quant,record['J'])),Tempo=list(map(quant,record['P'])),
                Rad=list(map(quant,record['T'])))
            obs['Siegel']=h.a.seal([sid,enc(after,72),obs])
            dossier[key]=obs;raw.append(obs)
            v=key[:2]
            if n==9:
                # Zuerst A im ersten Fenster festlegen. Kein Datensatz von 10 ist verfügbar.
                test9[v]=a.first([dossier[v[0]],obs])
            if n<9:continue
            if n==10:
                triple=[dossier[key[:m]]for m in (1,2,3)]
                y=a.second(triple,test9[v]);reading=y['ZweitesFenster']
                assert y['RelativerFehler'].a>num('.1').b
                x=test9[v]
                assert min(r.a for r in x['Gang'])>max(r.b for r in reading['Gang'])
                assert all(z.b<reading['Dauer'][2].a for z in reading['OhneKorrektur'])
                if key=='000':
                    examples[name]=dict(Eingabe=triple,Phasen=[r['Y']for r in after['records']],
                       Abschluss=[dict(q=r['q'],O=r['O'],M=r['M'],D=r['D'],C=r['C'],E=r['E'],V=r['V'])for r in after['records']],
                       Ausgabe=dict(ErstesFenster=x,**y))
                if name=='26_2042/Quelle'and key=='000':
                    write('Beispiel',triple)
                    write('ErsteAblesung',triple[:2])
                    write('Ableseergebnis',a.trial(triple))
                    one,two,three=triple
                    blocked([one,dict(two,Ziel=1)]);blocked([one,two,dict(three,Reihe='fremd')])
                    blocked([one,two,dict(three,Vorher='anderer Zustand')])
                    blocked([one,dict(two,Rad=two['Rad'][:-1])]);blocked([one,dict(two,Winkel=[None,1])])
                    blocked([one,two,dict(three,Last='+00')])
                    # Geänderte Zeigerimpulse bei konstantem Feld müssen auffallen.
                    damaged=dict(three,Winkel=[three['Winkel'][0]+10000,three['Winkel'][1]])
                    assert not a.second([one,two,damaged],x)['ZweitesFenster']['Vertraeglich']
                err0=1-reading['OhneKorrektur'][1]/record['S']
                results.append((y['RelativerFehler'],err0))
            else:reading=test9[v]
            assert reading['Vertraeglich']
            for idx,dur in enumerate(reading['Dauer']):
                assert dur.a<=record['S'].a<=record['S'].b<=dur.b
                delta=known[key]-known[u];r=delta/record['S']
                g=reading['Gang'][idx]
                assert g.a<=r.a<=r.b<=g.b
                ids.append((idx,(g/r-1).norm()))
            count+=1
        assert len(test9)==9
    assert ns==168 and len(raw)==2184 and len(results)==1512 and count==2016
    assert err<1e-9
    maximum=[max(w for i,w in ids if i==k)for k in range(3)]
    assert max(maximum)<B//10000
    print('PASS 2184 unveränderte Präfixe, 504 erste Vergleiche, 1512 Fortsetzungen, 3 mechanische Anzeigen je Fenster')
    print('PASS 168 unabhängige Quadraturen, grösste Differenz',err)
    print('Relative Gangunsicherheit',*[x/B for x in maximum])
    print('Prognosefehler und naive Zeitunterschätzung',*[hull(col)for col in zip(*results)])
    print('PASS 6 ungültige Pakete gesperrt, absichtlich verschobene Anzeige im Vergleich erkannt')
    write('Vergleich',dict(Praefixe=len(raw),Erste=504,Zweite=1512,Lesefehler=[I(0,x)for x in maximum],
                Prognosefehler=hull(x[0]for x in results),NaiveZeitunterschaetzung=hull(x[1]for x in results)))
    write('Nullfolgen',examples)
    f=ROOT/'daten'/'Messungen.jsonl'
    source=b''.join(h.a.raw(row)+b'\n'for row in raw)
    if '--generate' in sys.argv:f.write_bytes(source)
    else:assert f.read_bytes()==source
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    test()

# SPDX-License-Identifier: Apache-2.0
"""Getrennte Kontrolle der Bilanz, Sperrregel, Erreichbarkeit und RK4-Sonden."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sys,json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import probe
D=10**24
def eintritt(obj,f,n=2,rate=F(1)):
    # Nur vor dem Einschalten anwenden. Unsicher bedeutet keine Freigabe.
    if not obj['zulaessig']:return 'Ordnung'
    p=obj[f]['Perioden'][n-1]
    if p['Zeitband'][0]>rate*p['Zeit'][1]:return 'passt'
    if obj['start']['Abstand'][1]<rate*p['Zeit'][0]:return 'zu kurz'
    return 'offen'
def arbeitsgrenze(h):
    mu=F(h['Perioden'][0]['muVor'][1],D)
    alpha=-F(h['Steigung'][1],D)
    assert 0<alpha<F(1,2)
    x=min(F(h['Grenze'][1],D),mu/alpha)
    return mu*x-alpha*x*x/2

def pruefe(r):
    prev=json.loads((ROOT/'vorstudie/daten/Bereiche.json').read_bytes())
    assert set(prev)==set(r) and len(r)==280
    count=Counter()
    for key,y in r.items():
        e=y['start']
        assert y['zulaessig']==prev[key]['zulaessig']
        if not y['zulaessig']:
            assert set(y)=={'zulaessig','start'} and e['Abstand'][1]<0
            count['gesperrt']+=1
            continue
        assert e['Abstand'][0]>0 and e['P'][1]<-7*D
        for f in ['1','4']:
            h=y[f]
            assert h['Lip24']<D//50
            assert -D//2<h['Steigung'][0]<=h['Steigung'][1]<0
            assert 0<h['Grenze'][0]<=h['Grenze'][1]<4*D
            assert h['Grenze'][1]*1000<(-e['P'][1])*(425 if f=='1' else 531)
            limit=arbeitsgrenze(h)
            assert limit<(F('6.658') if f=='1' else F('5.620'))
            minus=key.startswith('26_')and key.endswith('/10-25')and f=='4'
            if minus:
                assert limit<F('0.135')
                count['defizit']+=1
            for j,x in enumerate(h['Perioden'],1):
                assert 0<x['Neu'][0]<=x['I'][1]<h['Grenze'][0]
                if j==2:assert h['Perioden'][0]['I'][1]<x['I'][0]
                assert x['I']==[-x['Empfaenger'][1],-x['Empfaenger'][0]]
                assert x['Rest'][1]<0 and x['Schlupf'][0]>0 and x['Reibung'][0]>0
                assert x['VBand'][0]>(F('15.38') if f=='1' else F('11.85'))*D
                assert x['Zeitband'][0]>0 and x['VBand'][1]<38*D
                assert x['Schalt']==[j*D//4]*2 and x['Feder'][0]>0
                # Wärmeanteile, mechanische Energie, Gesamtenergie und Impuls.
                for keys,right in [
                    (['Reibung','Schalt','Feder'],'Q'),
                    (['Rotorenergie','Q','Netto'],'Abgabe'),
                    (['Feder','Schalt','Netto'],'Arbeit'),
                    (['Rest','Empfaenger'],'P')]:
                    value=e[right] if right=='P' else x[right]
                    assert sum(x[k][0]for k in keys)<=value[1]
                    assert sum(x[k][1]for k in keys)>=value[0]
                a,b=[sum(x[k][i]for k in ('V','Q','Altenergie','Rotorenergie'))+e['Q'][i]for i in (0,1)]
                assert a<=64*D<=b
                for k in ['Netto','DeltaV']:
                    assert (x[k][1]<0 if minus else x[k][0]>0)
                assert x['Arbeit'][1]>0 or minus
                # Ohne Übergabe: gespiegelt wie #556 und dieselbe Zusatzbarriere.
                no=prev[key][f]['Ende']['Resetverlust']
                assert D//4<no[0]+D//8<=no[1]+D//8<F('0.251')*D
                rule=eintritt(y,f,j)
                stop25=key.startswith('25_') and key.endswith('/10-24')
                assert rule==('zu kurz' if stop25 or (j==2 and minus) else 'passt')
                count[(f,j,rule)]+=1
                if rule=='passt':
                    assert x['Zeitband'][0]-x['Zeit'][1]>(F('0.032')if f=='1'else F('0.00089'))*D
                assert eintritt(y,f,j,F('0.1'))=='passt'
                if j==2:
                    lo,hi,c,d=(('0.1691','0.2470','2.618','3.205')if f=='1'else
                               ('0.2053','0.3874','-0.557','2.836'))
                    assert F(lo)*D<x['Anteil'][0]<=x['Anteil'][1]<F(hi)*D
                    assert F(c)*D<x['Netto'][0]<=x['Netto'][1]<F(d)*D
                    if minus:assert x['Netto'][1]<F('-0.534')*D
                    if rule=='passt' and f=='4':
                        assert x['Anteil'][1]<F('0.3116')*D and x['Netto'][0]>F('0.956')*D
                    if f=='1':
                        assert x['Q'][0]>F('3.909')*D and x['Q'][1]<F('6.788')*D
    assert count['gesperrt']==4 and count['defizit']==28
    assert [count[f,i,'passt']for f in '14'for i in [1,2]]==[252,252,252,224]
    print('PASS 4 Ordnungssperren · 1104 Periodenenden · Bilanz, Sättigung, 28 strikte Energiedefizite')
    print('PASS Zeitprüfung 1:1 · je 252 erste Perioden · 252 bzw. 224 vollständige Doppelperioden')
    print('PASS Nullversuch · Verlust je Periode zwischen 0,250 und 0,251 ohne Kupplungsmoment')

def vergleich(r):
    low,high=probe.probe(128),probe.probe(256)
    assert len(low)==len(high)==40
    diff=0.;n=0
    for (k,f,i),x in high.items():
        for v,t in x.items():
            diff=max(diff,abs(t-low[k,f,i][v]))
            a,b=r[k][f]['Perioden'][i-1][v]
            assert a/D<=t<=b/D,(k,f,i,v,t,a/D,b/D)
            n+=1
    assert diff<1.e-7 and n==200
    print('PASS 40 RK4-Endzustände · 200 Intervallvergleiche · maximale Differenz 128/256 < 10⁻⁷')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    r=json.loads((ROOT/'daten/Perioden.json').read_bytes())
    pruefe(r)
    vergleich(r)

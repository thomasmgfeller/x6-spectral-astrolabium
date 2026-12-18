# SPDX-License-Identifier: Apache-2.0
"""Synthetische Geräteprüfung. Erzeuger und Leser sind getrennt, Testdaten nie Archivmessungen."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import leser
from fenster import *
N=leser.N
assert N==plan['Sensor']['Nenner']
def ticks(x):
    k=round(Q(x.mid()*N,B))
    # Für jeden exakten Wert der Einschliessung beträgt der Fehler höchstens einen Schritt.
    assert (k-1)*B<=x.a*N<=x.b*N<=(k+1)*B
    return k
def asI(s):
    return I(num(s[0]).a,num(s[1]).b)
def fake(row,v,dt,rate):
    return dict(row,Phase=ticks(v*dt/num(rate)))
def checkfail(rows):
    try:leser.process(rows)
    except ValueError:return
    raise AssertionError('Fehlerhafte Daten angenommen')
def frac(k):return I((k-1)*(B//N),(k+1)*(B//N))
def relative(past,A,B2):
    # Test beider Intervalle ohne den gemeinsamen frequenzbestimmenden Faktor 8 w8.
    dt=frac(A['Feld'])/frac(B2['Feld'])
    y=frac(B2['Phase'])/frac(A['Phase'])
    return past*dt*y
def run():
    boxes=early()
    limits=thresholds(boxes)
    src=load(h.a.OLD/'daten/Eingaben.json')
    sets={z:dict(n=0,e=[0,0],y=[[],[]])for z in plan['NurSimulation']['Raten']}
    drift=Q(plan['NurSimulation']['Gangwechsel'])
    no=0;control=0;common=0
    for tag,mode,H,series in h.cases():
        hist=tag+'/'+mode
        past={i:read(t) for i,t in src[tag]['start']['zeit'].items()}
        ratio=(past['17']-past['16'])/(past['20']-past['11'])
        for word in h.WORDS:
            chain=[series[word[:i]] for i in (1,2,3)]
            # Die Hashes kennzeichnen die archivierten Zustände ohne die ergänzten Versuchsdaten.
            ids=[h.a.seal(list(x))for x in chain]
            times=[read(x[0]['x'][0]) for x in chain]
            dt=[y-x for x,y in zip(times,times[1:])]
            v=speed({'t'+k:read(z)for k,z in chain[0][2]['t'].items()})
            for i,o in enumerate(v):
                parent=boxes[hist]['Frequenz'][i]
                assert parent.a<=o.a<=o.b<=parent.b
            assert (v[0]/v[1]-ratio).zero()
            def record(i):
                return dict(Lauf=hist+'/'+word[:2],Start=ids[i],Ende=ids[i+1],Weg=['8-9','9-10'][i],
                    Paar=list(map(int,PAIRS[i])),Feld=ticks(dt[i]),Impuls=ticks(v[i]),Phase=None)
            a=record(0);b=record(1)
            assert leser.fit(a)is None and leser.process([a,b])['Status']=='Ablesung fehlt'
            no+=1
            for key,z in sets.items():
                rho=Q(key)
                A=fake(a,v[0],dt[0],rho)
                fit=leser.fit(A)
                assert fit[0]<=rho<=fit[1]
                # Erst nach Festlegung des ersten Resultats kommt das zweite Paket hinzu.
                D=fake(b,v[1],dt[1],rho)
                status,s2=leser.compare(fit,A,D)
                assert status=='Gang vereinbar' and s2[0]<=rho<=s2[1]
                assert (relative(ratio,A,D)-ONE).zero()
                for i,s in enumerate((fit,s2)):
                    z['e'][i]=max(z['e'][i],max(abs(k/rho-1) for k in s))
                    z['y'][i].append([A,D][i]['Phase'])
                E=fake(b,v[1],dt[1],rho*drift)
                assert leser.compare(fit,A,E)[0]=='Gang unvereinbar'
                g=relative(ratio,A,E)
                assert not (g-ONE).zero()and(g-num(1/drift)).zero()
                control+=1
                # Ein gemeinsamer Fehler in beiden Impulsanzeigen kann unbemerkt bleiben.
                F=dict(A,Impuls=ticks(v[0]*num(drift)))
                G=dict(D,Impuls=ticks(v[1]*num(drift)))
                biased=leser.fit(F)
                assert biased[0]>rho and biased[0]<=rho*drift<=biased[1]
                assert leser.compare(biased,F,G)[0]=='Gang vereinbar'
                common+=1
                z['n']+=1
                if (hist,word,key)==('26_2042/Quelle','000','1'):
                    write('OhneWinkel',[a,b])
                    write('Simulation',[A,D])
                    write('Gangwechsel',[A,E])
                    checkfail([dict(A,X=1),D]);checkfail([dict(A,Rate=key)])
                    checkfail([A,dict(D,Lauf='anderer Lauf')]);checkfail([A,dict(D,Start='fremder Schnitt')])
                    checkfail([dict(A,Phase=0)]);checkfail([D,A])
                    assert leser.process([A])['Eichintervall']==leser.process([A,E])['Eichintervall']
    out={}
    assert no==1512 and control==common==4536
    for rate,z in sets.items():
        assert z['n']==1512
        # Hüllintervall aller Ausgaben von Leser A. Für jede Entscheidung prüfen.
        err=max(z['e'][0],Q(0));rr=Q(rate)
        envelope=asI([rr*(1-err),rr*(1+err)])
        n=sum(gate(q,envelope)==gate(q,num(rate))!='offen' for q in limits.values())
        assert n==1104
        # Für den kontinuierlichen Bereich maximale Abweichung jedes Intervallendes.
        # Wenn Anzeige um einen Schritt abweichen darf und ±1 gemeldet wird, insgesamt ±2.
        bounds=[]
        for i in [0,1]:
            w=min(x['Frequenz'][i].a for x in boxes.values())
            t=min(x['Feld'][i+1].a for x in boxes.values())
            ew=Q(2*B,N*w);et=Q(2*B,N*t);ey=Q(2*B*B,N*w*t)*rr
            assert max(ew,et,ey)<1
            eps=max((1+ew)*(1+et)/(1-ey)-1,1-(1-ew)*(1-et)/(1+ey))
            assert eps>=z['e'][i]
            bounds.append(eps)
        # Diese Fehlerschranke gilt auch zwischen den Rasterpunkten.
        broad=asI([rr*(1-max(bounds)),rr*(1+max(bounds))])
        assert all(gate(q,broad)==gate(q,num(rate))!='offen'for q in limits.values())
        out[rate]=dict(Anzahl=z['n'],FehlerRelativHoch=[num(x).pack(24)[1] for x in z['e']],
             KontinuierlichHoch=[num(x).pack(24)[1] for x in bounds],Entscheidungen=n,
             Winkelschritte=[[min(y),max(y)] for y in z['y']])
        print('Rate',rate,'relative Fehler beider Leser unter',*(float(z)for z in bounds))
    write('Sensortest',dict(OhneMessung=no,GangwechselErkannt=control,GemeinsamerFehlerUnerkannt=common,Simulation=out))
    print('PASS 1512 ohne Ablesung, 4536 synthetische Paare, 4536 Gangwechsel verworfen')
    print('PASS 4536 gemeinsame Skalenfehler bleiben unentdeckt, 3 × 1104 Fensterentscheidungen unter der Prüftoleranz stabil')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

# SPDX-License-Identifier: Apache-2.0
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import *
def delay(z,old):
    # Auf jedem offenen Halbabschnitt ist W konstant und V konkav.
    # Das Verhältnis der Integranden minus 1 wird ohne Subtraktion
    # zweier breiter Zeitintervalle nach oben und unten eingeschlossen.
    delta=ZERO
    for i,(w,t) in enumerate(zip(z['Radlast'],old['Halbzeiten']+[old['Freilauf']],strict=True)):
        assert w.b<0
        v=I(min(a.a for a in z['Vfrei'][i:i+2]),64*B)
        extra=(ONE/(ONE+w/v)).sqrt()-1
        assert extra.a>0
        delta+=extra*t
    return meet(delta/old['S'],z['S']/old['S']-1)
def coeff(d,e,T,U,q,g1=ONE,g2=ONE):
    a,b,c=q
    return [g1*d*U-g2*e*T,g1*d/b-g2*e/a,g1*d/c-g2*e/b]
def line(v):
    A,L,R=v
    assert L.b<0 and R.a>0 and A.a>0
    return [A/(-L),R/(-L)]
def run():
    archived=l.early()
    G=num('1.06')
    m=num('19.97')
    assert (sq(G)*(m-1)-(m+1)).a>0
    # Nachprüfung für dieselben Sensoren bei beliebigen Freilaufpositionen.
    # 14 Abgriffe, je V <= 64, nur 3 Winkelstösse und eine Tempomessung pro Paar.
    debit=14*128*eta
    assert (64*(1-ONE/sq(ONE+eta))-128*eta).b<0
    tmax=3*turn/(2*(m-debit)).sqrt()
    assert tmax.b<num('3.01').a
    reduction=6*K*num('3.01')+beta/(1+beta)
    assert reduction.b<num('.624').a
    results={}
    for name,seq in boxes():
        u=initial();x=initial()
        for _,j,C in seq:
            x=advance(x,j,C)
            u=advance(u,j,C,False)
        loaded=x['records'];old=u['records']
        assert all(o['Aenderung'].norm()<num('0.18').a for o in loaded)
        _,p,r=loaded
        d=seq[1][0]-seq[0][0];e=seq[2][0]-seq[1][0]
        q=[o['q']for o in old]
        ref=archived[name]
        _,T,U=ref['Kontakt']
        for j,y in enumerate(old):meet(y['S']-y['Freilauf'],ref['Kontakt'][j])
        meet(d,ref['Feld'][1]);meet(e,ref['Feld'][2])
        a=d/p['S'];b=e/r['S']
        shift=[delay(z,f)for z,f in zip(loaded[1:],old[1:])]
        ratio=a/b-1
        assert ratio.a>num('0.1').b
        # Selbst mit vorgegebenen identischen Zeitfenstern und unbelasteter Mechanik.
        terms=coeff(d,e,T,U,q)
        A,L,R=terms
        assert A.a>0 and L.b<0 and R.a>0 and (L+R).a>0
        unr=line(terms)
        # Für b >= a: drei Quotienten jeweils über einer gemeinsamen Schranke.
        minratio=h.minimum(d*U/(e*T),d*(ONE/q[1]+ONE/q[2])/(e*(ONE/q[0]+ONE/q[1])),d*q[1]/(e*q[2]))
        assert minratio.a>num('1.0055').b
        mode=name.split('/')[1]
        bounds=None;distributed=None
        if mode=='Quelle':
            bounds=line(coeff(d,e,T,U,q,G,ONE))
            assert bounds[0].b<num('2.03').a and bounds[1].b<num('2.52').a
        elif mode=='Eingang':
            bounds=line(coeff(d,e,T,U,q,ONE,G))
            assert bounds[0].a>num('8.8').b and bounds[1].a>num('8.6').b
            # Verstärkung nach Auswertung des Hauptversuchs. Der freie Winkel
            # darf beliebig in beiden aktiven Programmen verteilt werden.
            qmin=(2*h.minimum(*old[1]['Vfrei'])).sqrt()
            assert qmin.a>num('11.109').b
            R0=d*(U+free/num(128).sqrt())/(e*(T+free/qmin))
            guard=R0*((m-1)/(m+1)).sqrt()
            energyfloor=m*(sq(R0)-1)/(sq(R0)+1)
            assert R0.a>num('1.1104').b and guard.a>num('1.0561').b and energyfloor.a>num('2.08').b
            omega=dif(seq[0][1])
            credit=total(sq(o)for o in omega)/4
            assert credit.b<num('.00019').a and all(o.a>0 and (o*tmax).b<B for o in omega)
            own=R0*((m-debit)/(m+credit)).sqrt()
            assert own.a>num('1.1042').b
            distributed=dict(EigeneLeser=own,RueckgabeMax=credit,EntnahmeMax=debit,qklein=qmin,Ohne=R0,Mit=guard,NotwendigeAbweichung=energyfloor)
        results[name]=dict(d=[d,e],Belastet=loaded,OhneLeser=[z['S']for z in old],
            Gang=[a,b],Fehler=ratio,Folgeprognose=a*r['S'],Verzoegerung=shift,
            OhneLast=[d/old[1]['S'],e/old[2]['S']],Gerade=unr,Koeffizienten=terms,
            Quotientengrenze=minratio,Robust=bounds,Verteilt=distributed)
    assert len(results)==56
    write('Bereiche',results)
    for group in ['Quelle','Bilanz','Eingang','alle']:
        rr=[v for k,v in results.items()if group=='alle'or k.split('/')[1].startswith(group)]
        print(group,len(rr),'rel. Fehler',hull(r['Fehler']for r in rr),'Gang',*[hull(v)for v in zip(*(r['Gang']for r in rr))])
        if group in ('Quelle','Eingang'):print('Schranken',*[hull(v) for v in zip(*(r['Robust']for r in rr if r['Robust']))])
    print('Verzögerung',*[hull(v)for v in zip(*(r['Verzoegerung']for r in results.values()))])
    for key in ('D','M','W','kleinsteReserve'):print(key,hull(r['Belastet'][2][key]for r in results.values()))
    assert sum(o['Verteilt']is not None for o in results.values())==8
    print('PASS unveränderte 14 Radabgriffe und 6 Winkelzeiger, freie Verteilung in der Eingangsregel, Fehler > 10,42 Prozent')
    print('PASS 8 Eingangsbereiche, beliebige Aufteilung der freien Winkel, erforderliche Vorratsabweichung > 2,08')
    print('PASS 56 kontinuierliche Lastbereiche, Energie, Impuls, Gangtest und Unvereinbarkeit fester Freilaufwinkel')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

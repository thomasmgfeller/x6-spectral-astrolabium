# SPDX-License-Identifier: Apache-2.0
"""I1.15 · 216 Lösungskandidaten ohne Tabelle, danach rationaler Vergleich."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import sys
if not __debug__:raise SystemExit('Ohne Optimierung starten.')
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT.joinpath(*(['ref']*12)))]
from auswahl import berechne,regel,quellen,S,K,H,TAU,AUS,EPS
from schalter import schalte,GRENZEN
from punktbeweis import zertifiziere

def kandidaten():
    for typ,s in product('LBU',(-1,1)):
        l,h=GRENZEN[typ]
        for d,a,W in product((Q(1941),l,(l+h)/2,h),(Q(),Q('-1.5e-9'),Q('1.5e-9')),
                             (Q(2049),Q('2048.99'),Q('2049.01'))):
            j=schalte(typ,d,s,0)[:3]
            t,w,k=berechne(j,s,d,a,W)
            yield typ,s,d,a,W,j,t,w,k

def _dezimal(v,k):
    r=abs(v)*10**k+Q(1,2)
    return ('-' if v<0 else '')+f"{r//10**k}.{int(r%10**k):0{k}d}"

def anzeige(rechnungen=None):
    """Eingaben wie in I1.14. Ausgabe mit Dezimalpunkt und 20 Nachkommastellen."""
    out={}
    for typ,s,d,a,W,j,t,w,k in (kandidaten() if rechnungen is None else rechnungen):
        key=typ+str(25+(s+1)//2)
        feld=dict(Z=S*(t[3]-Q(19,6)),w16=w[16],w19=w[19],t3=t[3])
        v={name:_dezimal(x,20) for name,x in feld.items()}
        # Auch die gerundeten Ausgaben sind stabil unter dem bewiesenen Fehler.
        for name,x in feld.items():
            assert _dezimal(x-S*Q('8e-65'),20)==v[name]==_dezimal(x+S*Q('8e-65'),20)
        out.setdefault(key,[]).append(dict(d=_dezimal(d,5),a=_dezimal(a,10),W=_dezimal(W,2),k=k,**v))
    return out

def punktpruefung(rechnungen):
    schranken=[Q()]*5
    for typ,s,d,a,W,j,t,w,k in rechnungen:
        e,c,f,fix=regel(s)
        p=quellen(a,d/10**6)
        soll={**dict(enumerate(j)),**p,3:S*(t[3]-Q(19,6))-(W-2048),7:S*(t[7]-7)}
        werte=zertifiziere(t,w,soll,c,f,fix)
        schranken=list(map(max,schranken,werte))
    assert all(x<Q(y) for x,y in zip(schranken,('9.06e-89','8.76e23','4.15e-62','9.18e-24','7.83e-65'),strict=True))
    assert schranken[-1]/(1-schranken[-2])<Q('7.83e-65')
    print('PASS | 216 rationale Punktzertifikate. Radius 1e-50, q < 9.18e-24, Abstand < 7.83e-65.')
    daten=anzeige(rechnungen)
    assert len(daten)==6 and all(len(r)==36 for r in daten.values())

def kontrolliere(rechnungen):
    sys.path.insert(0,str(ROOT/'ref'))
    from vorwaerts import struktur,feld,wert,FENSTER
    assert GRENZEN==FENSTER
    alle=0
    for s in (-1,1):
        e,graph,f,fix=regel(s)
        n=e+1
        P,team,kinder,c=struktur(n)
        assert {(i,j):v for (i,j),v in c.items() if j<n}==graph
        assert f==(4,5,6,11,12,13,14,16,18,19,21,*sorted(kinder))
        for typ in 'LBU':
            pol=feld(typ,s)
            anzahl=zeilen=sek=0
            maxrest=maxab=maxx=maxy=Q()
            for m,z,d,a,W,j,t,w,k in rechnungen:
                if (m,z)!=(typ,s):continue
                anzahl+=1
                sek=max(sek,k)
                assert all(w[i]==v for i,v in fix.items())
                assert set(t)==set(w)==set(range(n))
                assert t[0]==0 and t[1]==1 and t[2]==2+Q(32,S)
                p=quellen(a,d/10**6)
                assert all(t[i]==TAU[i]+p[i]/K for i in TAU)
                # Jetzt erst folgt die separate Auswertung der früheren Polynome.
                for key,p0 in pol.items():
                    i=int(key[1:])
                    assert key[0] in ('t','w','X')
                    ist=t[i] if key[0]=='t' else w[i] if key[0]=='w' else t[i]*w[i]
                    diff=abs(ist-wert(p0,d,a,W,*GRENZEN[typ]))
                    if key=='w16':maxx=max(maxx,diff)
                    if key=='w19':maxy=max(maxy,diff)
                    maxab=max(maxab,diff)
                # Die beiden offenen Enden tragen H/2. Die mittlere Zeit bleibt T.
                u=t[23]
                delta=Q(999,1000)*(t[e]-u)
                t={**t, e:t[e]+delta, n:t[e]-delta}
                w={**w, e:H/2, n:H/2}
                assert all(w[i]==0 if i in TAU else 0<w[i]<1 for i in w)
                assert all(t[i]<t[j] for i,j in c)
                soll={**dict(enumerate(j)),**p,3:S*(t[3]-Q(19,6))-(W-2048),7:S*(t[7]-7)}
                J={i:-soll.get(i,0) for i in range(e) if i not in AUS}
                F={i:Q(19) for i in f}
                for (i,k2),ck in c.items():
                    dt=t[k2]-t[i]
                    fluss=ck*w[k2]*dt
                    if i in J:J[i]+=fluss
                    if k2 in J:J[k2]-=fluss
                    if k2 in F:F[k2]+=ck*dt**2
                assert len(F)+len(J)==2*n-17
                zeilen+=len(F)+len(J)
                maxrest=max(maxrest,abs(J[20]-J[17])/EPS,*map(abs,J.values()),*map(abs,F.values()))
            assert anzahl==36 and sek<=7 and maxrest<Q('9.06e-89')
            assert maxx<Q('7.91e-24') and maxy<Q('1.97e-25') and maxab<Q('5.19e-20')
            print(typ,n,'| Fälle',anzahl,'| Zeilen',zeilen,'| Schritte ≤',sek,
                  '| Rest × 1e92 ≤',-(-maxrest*10**92//1),
                  '| Differenzen w16 und w19 × 1e28 ≤',-(-maxx*10**28//1),-(-maxy*10**28//1),flush=True)
            alle+=zeilen
    assert alle==7344

if __name__=='__main__':
    ergebnisse=list(kandidaten())
    assert len(ergebnisse)==216
    punktpruefung(ergebnisse)
    kontrolliere(ergebnisse)
    print('PASS | 216 Fälle, 7344 geschlossene Gleichungen mit geteiltem Ende und I1.6-Vergleich.')

"""Nachrechnung allein aus den Zählregistern. Kein Import des Raumzeitgenerators."""
import csv
import io
import json
import math
import sys
from collections import Counter
from pathlib import Path

from scipy.stats import beta, binomtest
from leser import trainieren, kalibrieren, lesen

MUS = (4,12,32,128)
RADII = (1024,2048)
SPALTEN = ('mu','rolle','welt','lauf','N','K','K_partner')


def kodieren(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()


def anteil(k,n):
    lo = beta.ppf(.025,k,n-k+1) if k else 0.
    hi = beta.ppf(.975,k+1,n-k) if k<n else 1.
    return {'Anzahl':int(k),'Nenner':int(n),'Quote':round(k/n,8),
            'MC_95':[round(float(lo),8),round(float(hi),8)]}


def auswerten(raw):
    data = {}
    for row in csv.DictReader(io.StringIO(raw.decode())):
        mu,rolle,welt,i,n,k,k2 = (int(row[s]) for s in SPALTEN)
        bank = data.setdefault((mu,rolle,welt),[])
        assert i==len(bank) and 0<=k<=n
        assert (k<=k2<=n) if rolle==0 else (k2==-1)
        bank.append((n,k,k2))
    erwartet = {(mu,rolle,welt) for mu in MUS for rolle in range(4)
                for welt in (range(1) if rolle==0 else range(2))}
    assert set(data)==erwartet
    for (_,rolle,_),rows in data.items():
        assert len(rows)==(2048,512,1023,2048)[rolle]
    ergebnis = {}
    for mu in MUS:
        def satz(rolle,welt):return [(n,k) for n,k,_ in data[mu,rolle,welt]]
        schwelle = trainieren([satz(1,w) for w in range(2)])
        grenzen = kalibrieren([satz(2,w) for w in range(2)],schwelle)
        paare = data[mu,0,0]
        d = [k2-k for _,k,k2 in paare]
        h = sum(x>0 for x in d)
        soll = -math.expm1(-mu/4)
        p = float(binomtest(h,len(d),soll).pvalue)
        ein = {}
        for welt,r in enumerate(RADII):
            c = Counter()
            test = satz(3,welt)
            for n,k in test:
                punkt,menge = lesen(n,k,schwelle,grenzen)
                assert punkt in menge
                c['fehler'] += punkt!=welt
                c['ueberdeckt'] += welt in menge
                c['richtig_einzeln'] += menge==(welt,)
                c['beide'] += len(menge)==2
            ein[str(r)] = {key:anteil(c[key],len(test)) for key in
                           ['fehler','ueberdeckt','richtig_einzeln','beide']}
            assert c['ueberdeckt']==c['richtig_einzeln']+c['beide']
        ergebnis[str(mu)] = dict(Dichte=round(mu/(256*math.pi),10),
            Schwelle=str(schwelle),Kalibriergrenzen=list(map(str,grenzen)),
            Paar=dict(mindestens_ein_Bit=anteil(h,len(d)),Soll_Quote=soll,
                      Soll_kein_geaendertes_Bit=math.exp(-mu/4),
                      Mittel_Differenzbits=round(sum(d)/len(d),6),Soll_Mittel=mu/4,
                      exakter_p_Wert=round(p,8),Test_vierfach_1_Prozent=p>=.01/len(MUS)),
            Einzelwelt=ein)
    return dict(Stufen=ergebnis,Alte_Auslese={'Kandidaten':[1024,2048],
                'Ueberdeckung':1,'Richtige_Einzelentscheidung':0,'balancierter_Punktfehler':.5},
                feste_Praezision='Zwei diskrete Hypothesen',Pilotradien={'Anzahl':8,'Status':'NOT_RUN'},
                P3={'Anzahl':60,'Status':'NOT_RUN'})


if __name__=='__main__':
    sys.stdout.buffer.write(kodieren(auswerten(Path(sys.argv[1]).read_bytes())))

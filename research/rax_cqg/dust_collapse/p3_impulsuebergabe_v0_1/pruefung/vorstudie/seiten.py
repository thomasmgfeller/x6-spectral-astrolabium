# SPDX-License-Identifier: Apache-2.0
"""Seitenzeiten der unbelasteten Präparation. Unabhängiger Test aus den Eingängen.

#552, gesamt.py study(tag) mit Eintrag 'frei' verwendet die Feldlösung von #549
mit Radius 10^-48. Die beiden Neugleichgewichte mit Zeitlast an 8 gehören
nicht zum unverändert mitgeführten Seitenzustand. Die Kontrolle erhält die
frühen Zeiten aus #551, die lokale Geometrie und die frühere Materialeichung.
Die Wahl an 21 ist ein Merkmal der jeweiligen Präparation. Beide Wurzeln
sind lokal kausal. Die Ordnung allein bestimmt dieses zusätzliche Bit nicht.
"""
import sys
from functools import lru_cache
from pathlib import Path

ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
if not (V/'historie.py').is_file():
    V=ROOT/'X6_Entladung'
sys.path.insert(0,str(V))
import historie as h
from intervall import B,I,Q,num

RAD=Q('1e-48')
ERR=Q('1e-62')
WT=Q(1,2**20)
# Festgelegte Zweige der archivierten Eingänge. Die Zellgleichung an 21
# bekommt nur dieses Bit und die eigenen Vorgängerdaten.
ZWEIG={25:0,26:1}

def box(x,r=RAD):
    return I(num(Q(x)-r).a,num(Q(x)+r).b)

@lru_cache(None)
def quelle():
    return h.load(h.a.V/'daten/Gesamt.json')

def seiten(tag):
    """Frische, nach aussen gerundete Intervalle der Seitenorte aus #552."""
    n=int(tag.split('_')[0])
    assert n in (25,26)
    x=quelle()[tag]['frei']['x']
    return {i:box(x[i]) for i in (21,*range(23,n))}

def innerhalb(x,y):
    assert y.a<=x.a<=x.b<=y.b

def berechnen(n,start,bit,geometrie,parameter):
    # Keine Zeiten nach dem vorbereiteten Schnitt im Eingabepaket.
    _,_,E,_=h.a.graph0(n)
    t={int(i):h.read(v) for i,v in start['zeit'].items()}
    assert set(t)==h.a.past(E,7)
    T=n-1
    # Kalibrierung aus t3pair/edge.json. Das Unsicherheitsintervall gilt
    # für die skalierten Grössen k, H=k*m, C=H*gamma wie in #549 und #551.
    k0,m0,_,_,gamma=map(Q,parameter)
    k,H,C=(box(x,ERR) for x in (k0,k0*m0,k0*m0*gamma))
    for x,y in ((k,start['k']),(H,start['H'])):
        assert [x.a,x.b]==y
    assert (H-2*k).a>0
    K=k*(H-k)/(64*(H-2*k))
    result={}
    for i in (21,*range(23,n)):
        past=h.a.past(E,i)-{i}
        assert past<=t.keys() and not past.intersection({7,8,9,10})
        # Der alte Träger endet bei 10. Auf der Seite gilt das ursprüngliche
        # Koeffizientenregister einschliesslich der Korrektur an 22 -> 21.
        c={p:num(v) for p,j,v in geometrie if j==i}
        assert c.keys()<=past
        if i==21:assert c[22].a==c[22].b==20225*B//256
        a=sum(c.values())
        b=sum(v*t[p] for p,v in c.items())
        if i!=T:
            # 19 + Summe C_pi (t_i - t_p)^2 = 0.
            e=19+sum(v*h.sq(t[p]) for p,v in c.items())
            disc=h.sq(b)-a*e
            assert a.a>0 and disc.a>0
            root=disc.sqrt()
            lo,hi=(b-root)/a,(b+root)/a
            assert lo.b<hi.a
            if i==21:
                assert bit in (0,1) and lo.a>max(t[p].b for p in past)
                y=(lo,hi)[bit]
            else:
                assert lo.b<max(t[p].a for p in past)
                y=hi
            assert (19+sum(v*h.sq(y-t[p])for p,v in c.items())).zero()
        else:
            # Sonderstufe T aus modell.py mit festem w_T. Die Materialzeile
            # (H-2k)U+k e=C hat e=(t_T-t_0)/8-1. Einsetzen in die Zeitzeile
            # -w_T(a t_T-b)+k(U-e)/8=0 lässt genau eine Lösung.
            w=num(WT)
            assert (w*a+K).a>0
            y=(w*b+k*C/(8*(H-2*k))+K*(t[0]+8))/(w*a+K)
            e=(y-t[0])/8-1
            u=(C-k*e)/(H-2*k)
            assert (-w*(a*y-b)+k*(u-e)/8).zero()
        assert y.a>max(t[p].b for p in past)
        result[i]=t[i]=y
    return result

def check():
    data=h.load(h.a.OLD/'daten/Eingaben.json')
    geo=h.load(next(h.a.OLD.rglob('leser/struktur.json')))
    cal=h.load(next(h.a.OLD.rglob('t3pair/edge.json')))
    assert len(data)==8 and data.keys()==quelle().keys()
    count=0
    for tag,d in data.items():
        n=int(tag.split('_')[0])
        y=berechnen(n,d['start'],ZWEIG[n],geo[str(n)],cal[f'V{n}-']['p'])
        # Erst hier erscheinen die Referenzwerte. Kontrolle der Herkunft,
        # der gespeicherten Kontraktionsschranke und aller Eingangsintervalle.
        ref=quelle()[tag]['frei']
        z=ref['grenze']
        assert Q(z['beta'])+RAD*Q(z['alpha'])<RAD
        assert Q(ref['x'][2*n-1])==WT
        for p,t in d['start']['zeit'].items():
            innerhalb(box(ref['x'][int(p)]),h.read(t))
        s=seiten(tag)
        assert s.keys()==y.keys()
        for i,v in s.items():
            innerhalb(v,y[i])
            count+=1
        if n==26:
            assert s[23].meet(s[24]) is not None
    assert count==28
    print('PASS 28 Seitenzeiten in 8 Präparationen, je zwei kausale Wurzeln an 21')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    check()

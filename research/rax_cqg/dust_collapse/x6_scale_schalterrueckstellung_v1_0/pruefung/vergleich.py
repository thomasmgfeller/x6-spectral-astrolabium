# SPDX-License-Identifier: Apache-2.0
"""Vergleich am langsamen R+-Rand. Freie Fortsetzung endet am ersten verfehlten Fenster."""
from fractions import Fraction as F
import anlauf
from vertrag import E

def probe(modus,schritte=512):
    e=float(E)
    s=a=e
    hs=ha=0.
    if modus=='Archivphase':hs=e
    if modus=='Archivgang':ha=e/5
    if modus=='Archivfehler':blank=-e
    elif modus=='Einfacher_Fehler':blank=15*e/16
    else:blank=0.
    qalt=dalt=0.
    zeilen=[]
    for i in range(1,4 if modus=='Alter_Zeiger' else 9):
        (phi,p,d,q),drift,_,_=anlauf.flug((s,a,e,e),schritte)
        assert drift<1e-9 and phi-(1+p)/56<0 and phi+(1+p)/4>1/16
        F1=phi+p*19/28
        # Beide Leser sind vor dem nächsten Puls frei. Hier gilt W0.
        ok=F1<1/112
        if not ok or modus=='Ohne':
            x,r=phi,p
        elif modus=='Alter_Zeiger':
            x,r=dalt+5*qalt,qalt
        elif modus.startswith('Frisch'):
            x=r={'Frisch':0.,'Frisch_1024':1/1024,'Frisch_512':1/512}[modus]
        else:
            (f,v,y,b),err,_,_=anlauf.flug((hs,ha,blank,blank),schritte)
            assert err<1e-9
            if modus!='Einfacher_Fehler':
                f,v,y,b=y,b,f,v
            hs,ha=f+4.25*v,v
            x,r=y-1.25*b,b
        if modus=='Alter_Zeiger' and max(abs(x),abs(r))>1/64:break
        if ok:
            assert max(abs(phi),abs(p),abs(x),abs(r))<=1/64
        zeilen.append((i,s,a,phi,p,F1,int(ok),x if ok else None,r if ok else None,
                        hs if ok else None,ha if ok else None))
        if not ok:break
        s,a=x+4.25*r,r
        dalt,qalt=d,q
    return zeilen

def run():
    result={}
    vorlage={'Ohne':3,'Frisch':None,'Frisch_1024':None,'Frisch_512':2,
             'Archiv':None,'Archivphase':None,'Archivgang':None,
             'Einfacher_Fehler':4,'Archivfehler':4,'Alter_Zeiger':None}
    kopf='Variante;Nr;sigma;alpha;phi;p;Vorlauf;Voll;nach_phi;nach_p;Archiv_s_neu;Archiv_gang_neu'
    zeilen=[kopf]
    for m,ziel in vorlage.items():
        u=probe(m,512)
        v=probe(m,1024)
        assert len(u)==len(v)
        for a,b in zip(u,v,strict=True):
            for x,y in zip(a,b,strict=True):
                assert (x is None and y is None) or abs(x-y)<1.e-10
            zeilen.append(m+';'+';'.join('' if w is None else str(w) if isinstance(w,int)
                else '%.12f'%(w if abs(w)>5e-13 else 0) for w in b))
        verfehlt=None if v[-1][6] else v[-1][0]
        assert verfehlt==ziel
        if m=='Archivgang':
            for i,j in zip(v,v[1:]):
                assert abs(j[-1])<.108*abs(i[-1])+1e-14
        if m=='Archivphase':
            assert all(abs(a[7]-float(E))<1e-12 and abs(a[8])<1e-12 for a in v)
        result[m]=dict(Zeilen=len(v),Erste_verfehlte_Freigabe=verfehlt)
    # Relative Daten eines frei mitverschobenen Zustands sind identisch.
    delta=F(1,2**18)
    assert 0<delta<E
    t=F(5,2)
    beobachtungen=[]
    for dt in (0,delta):
        # Gemeinsame freie Verschiebung für den nominalen Kontakt bei w=1.
        phi=eta=dt
        T=t-eta
        beobachtungen.append((phi+T,F(1),T-F(1,8)+eta,F(1)))
    assert beobachtungen[0]==beobachtungen[1]
    return dict(Varianten=result,Zeilen=len(zeilen)-1,Gittervergleich_unter='1e-10',
        Zeitverschiebung=str(delta),Gleiche_Messwerte=[str(x) for x in beobachtungen[0]]),('\n'.join(zeilen)+'\n').encode()


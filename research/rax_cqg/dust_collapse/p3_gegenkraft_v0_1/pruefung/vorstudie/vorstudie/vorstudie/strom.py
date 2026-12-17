# SPDX-License-Identifier: Apache-2.0
"""Ein lokaler Schritt. Eingaben sind nur direkte Vorgänger und die örtliche Rolle."""
from fractions import Fraction as Q
from typing import NamedTuple
M=Q(3,4)
A=Q(1,16)
class Paket(NamedTuple):
    art:str
    menge:Q
    marke:Q
    anteil:Q|None
    seite:Q
class Ort(NamedTuple):
    leer:bool
    aus:tuple
    anzeige:tuple=()
class Konflikt(ValueError):pass
def start(anteil=Q(1,2),seite=Q(0)):
    assert 0<=anteil<=1 and 0<=seite<=1
    return Ort(False,(Paket('Relais',M,A,anteil,seite),))
def schritt(leer,eltern):
    # Kein Zugriff auf die Nummer dieses Ortes, seine Zukunft oder die spätere Lesereinstellung.
    inhalt={}
    for pos,r in enumerate(eltern):
        for j,a in enumerate(r.aus):
            inhalt.setdefault(a.art,[]).append((pos,j,a))
    def hat(k):return k in inhalt
    def nimm(k):
        if len(inhalt[k])!=1:raise Konflikt('Mehrdeutige Einlösung')
        i,j,p=inhalt[k][0]
        benutzt.append((i,j));return p
    benutzt=[];out=[];lesung=()
    def sende(p,k,f=Q(1)):
        out.append(p._replace(art=k,menge=p.menge*f,marke=p.marke*f))
    if leer and hat('Relais'):sende(nimm('Relais'),'Gabel')
    elif not leer and hat('Gabel'):
        p=nimm('Gabel')
        for k,r in [('Mit',p.anteil),('Ohne',1-p.anteil)]:
            out.append(Paket(k,p.menge/2,p.marke*r,None,p.seite))
    elif not leer and (hat('Mit') or hat('Ohne')):
        # Erst der Empfänger klassifiziert sich anhand seiner direkten Vorgänger.
        mit=any(r.leer for r in eltern)
        k='Mit'if mit else 'Ohne'
        if hat(k):
            p=nimm(k)
            if mit:sende(p,'PaarA')
            else:
                sende(p,'PaarB',1-p.seite)
                if p.seite:sende(p,'Seite',p.seite)
    elif not leer and hat('PaarA') and hat('PaarB'):
        a=nimm('PaarA');b=nimm('PaarB')
        assert a[3:]==b[3:]
        out.append(Paket('Weiter1',a.menge+b.menge,a.marke+b.marke,*a[3:]))
        lesung=(a.marke,b.marke)
    elif not leer and hat('Seite') and not hat('PaarA') and sum(not r.leer for r in eltern)==1:
        sende(nimm('Seite'),'Lager')
    elif not leer:
        for k,h in [('Weiter1','Weiter2'),('Weiter2','Weiter3'),('Weiter3','Ziel')]:
            if hat(k):sende(nimm(k),h);break
    for p in out:assert 0<=p.marke<=p.menge
    for feld in [1,2]:
        assert sum(eltern[i].aus[j][feld]for i,j in benutzt)==sum(p[feld]for p in out)
    return Ort(leer,tuple(out),lesung),tuple(benutzt)
def lesen(ort,wahl):
    if len(ort.anzeige)!=2:raise Konflikt('Keine vollständige Paarquittung')
    links,rechts=ort.anzeige
    if wahl=='aus':return Q(0)
    if wahl=='A':return links/A
    if wahl=='B':return -rechts/A
    raise Konflikt('Ungültige Wahl')

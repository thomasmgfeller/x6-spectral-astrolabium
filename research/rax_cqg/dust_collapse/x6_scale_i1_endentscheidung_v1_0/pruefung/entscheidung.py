# SPDX-License-Identifier: Apache-2.0
"""Auslesen vor der Geburt von 16, dann getrennte Prüfung im gewachsenen Modell."""
from pathlib import Path
import sys,json
from fractions import Fraction as Q
from functools import cache
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from bindung import lese_s,uebertragung,runde,fmt
from wachstum import wachse,quelle, S
from abschluss import eltern
sys.path.insert(0,str(ROOT/'ref'/'ref'/'ref'/'ref'))
from schalter import schalte
if not __debug__:raise SystemExit('Ohne -O ausführen.')
TOTAL=Q(1,2**20)
LIMIT=Q('7e-21')
Z=(15,17,20,22)
FEST={(15,16):-Q('1e-11'),(16,18):-Q('1e-11'),(17,18):-Q('1e-11'),
      (18,7):-Q('1e-11'),(22,7):-Q(89,8),(22,21):Q(19969,256)}

def vor16(c,d):
    """Die zwei Beträge sind bereits bei 15 vorhanden. Kein Modellzugriff."""
    if min(c,d)<=0:raise ValueError('Die Vorwärtsregel sendet positive Beträge.')
    return lese_s(c,d)==1

def vorlauf(info):
    u=uebertragung(info)
    gerundet=runde(u,4)
    zusatz=vor16(*gerundet)
    assert zusatz==vor16(*u)
    return zusatz,gerundet

@cache
def graph(n,fehlt):
    # Kontrollrechnung an beiden expliziten Ausgängen, ohne Mittelung.
    p,_,_=wachse('L',Q(1941),Q(),2*n-51,Q(2049),0)
    t=n-1
    p[t]=p.pop('T')
    p[n]=p[t]-({13} if fehlt else set())
    assert set(p)==set(range(n+1))
    assert all(i!=j and p[i]<p[j]for j in p for i in p[j])
    c={(i,j):(1,-9,16,-8,0)[min(4,sum(i in p[k]for k in p[j]))]+FEST.get((i,j),0)
       for j in p for i in p[j]}
    assert set(FEST)<=set(c)
    return p,c

def kontrolliere(info,p,f,fehlanteil=None):
    m,D,a,s,W=info
    n=(51+s)//2; T=n-1
    mu=Q(1,2) if fehlanteil is None else fehlanteil
    assert 0<mu<1 and (fehlanteil is None or n==26)
    order,c=graph(n,fehlanteil is not None)
    assert p['T']==order[T] and all(p[i]==order[i] for i in range(T))
    t={i:f[i][0]for i in range(T)}; w={i:f[i][1]for i in range(T)}
    t[n]=t[T]=f['T'][0]
    w[T]=(1-mu)*TOTAL; w[n]=mu*TOTAL
    assert f['T'][1]==w[T]+w[n]==TOTAL and all(t[i]<t[j] for i,j in c)
    assert all(w[i]==0 if i in Z else 0<w[i]<1 for i in order)
    F={j:Q(19)for j in (4,5,6,11,12,13,14,16,18,19,21,*range(23,T))}
    J={i:Q(0)for i in range(T)if i not in (8,9,10)}
    for (i,j),aij in c.items():
        if not aij:continue
        d=t[j]-t[i]; fluss=aij*w[j]*d
        if j in F:F[j]+=aij*d*d
        if i in J:J[i]+=fluss
        if j in J:J[j]-=fluss
    for i,h in enumerate(schalte(m,D,s,0)[:3]):J[i]-=h
    for i in Z:J[i]-=quelle(i,D,a)
    J[3]-=S*(t[3]-Q(19,6))-(W-2048)
    J[7]-=S*(t[7]-7)
    z=max(map(abs,[*F.values(),*J.values()]))
    assert len(F)+len(J)==(33 if n==25 else 35)
    return z,len(F)+len(J)

def raster():
    # Phase 1. Alle Ausgaben werden vor dem Aufbau der Fortsetzungen bestimmt.
    from itertools import product
    from wachstum import FENSTER,A
    vor=[]
    for m,s in product('LBU',(-1,1)):
        l,h=FENSTER[m]
        for k,(D,a,W) in enumerate([(Q(1941),Q(),Q(2049)),*product(
                (l,(l+h)/2,h),(-A,Q(),A),map(Q,['2048.99','2049','2049.01']))]):
            info=(m,D,a,s,W)
            b,(v,u)=vorlauf(info)
            vor.append(dict(m=m,s=s,k=k,D=str(D),a=str(a),W=str(W),C16=fmt(v,4),C19=fmt(u,4),
                            R=fmt(19*u-v,4),dreiermeldung=b))
    return vor

def haupt(schreiben=False):
    vor=raster()
    assert len(vor)==168 and sum(a['dreiermeldung'] for a in vor)==84
    pfad=ROOT/'Entscheidungen.json'
    daten=(json.dumps(vor,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    if schreiben:pfad.write_bytes(daten)
    else:assert daten==pfad.read_bytes()
    # Phase 2. Originalkanal und sein Abschluss werden erst jetzt abgeglichen.
    z=Q();zeilen=0
    for j,r in enumerate(vor):
        info=(r['m'],Q(r['D']),Q(r['a']),r['s'],Q(r['W']))
        p,f,k=wachse(*info,seed=91+j)
        assert k[15]==uebertragung(info)
        assert (13 in eltern(p['T'],p))==r['dreiermeldung']
        assert list(p).index(15)<list(p).index(16)
        rest,anz=kontrolliere(info,p,f)
        assert rest<LIMIT
        z=max(z,rest);zeilen+=anz
    assert zeilen==5712
    print('PASS | 168 Frühentscheidungen, 5712 Gleichungsprüfungen, alle Reste < 7e-21.')
    # Sondertest ausserhalb der hälftigen Teilung. Das seltene Ende verliert 13.
    info=('L',Q(1941),Q(0),1,Q(2049))
    p,f,_=wachse(*info)
    klein=Q(1,2**60)
    x,_=kontrolliere(info,p,f,klein)
    y,_=kontrolliere(info,p,f,Q(1,2))
    assert 0<x<LIMIT and y>Q('1.72e-5')
    print('N26 L Referenz | Zweites Ende ohne 13, mit 11. Anteil 2^-60 besteht die Restgrenze, 1/2 überschreitet 1.72e-5.')
if __name__=='__main__':
    if sys.argv[1:]==['--erzeugen']:haupt(True)
    elif len(sys.argv)==1:haupt()
    else:
        import argparse
        parser=argparse.ArgumentParser(description='Entscheidung aus den beiden I1.6-Beträgen am Ort 15.')
        parser.add_argument('C16',type=Q)
        parser.add_argument('C19',type=Q)
        opt=parser.parse_args()
        u,v=opt.C16,opt.C19
        print('Für gültige I1.6-Kanalwerte und feste innere Felder gilt')
        print('Zusätzliche Dreiermeldung erforderlich.' if vor16(u,v) else 'Keine Dreiermeldung.')

# SPDX-License-Identifier: Apache-2.0
"""Testgerüst. Nur hier werden Stammfelder als Eingabefälle eingelesen."""
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'lauf'))
from geburt import *
sys.path.insert(0,str(ROOT/'schluss'))
from schluss import struktur,feld,schalte,TAU as QUELLEN,FENSTER
from itertools import product
def lauf(m,n,d,a,W,eta,netz):
    P,team,Hs,c=netz
    s=2*n-51
    info=(m,d,a,s,W)
    e=n-1
    P=dict(P)
    P[e]=P[n]=frozenset(team).union(*(P[i] for i in team))
    dat={k:v for k,v in feld(m,s).items() if int(k[1:])<23}
    x=(2*d-sum(FENSTER[m]))/(FENSTER[m][1]-FENSTER[m][0])
    v=a/Q('1.5e-9')
    z=100*(W-2049)
    def stimme(key):
        return sum(q*x**(k%32)*v**(k//32%32)*z**(k//1024) for k,q in dat[key].items())
    t,w,b={},{},{}
    for j in sorted(P,key=lambda j:(len(P[j]),j)):
        if j in Hs:
            t[j],w[j],b[j]=kind({i:P[i] for i in P[j]},{i:t[i] for i in P[j]},w[21],s)
        elif j>=e:
            ((u,imp),)=set((t[k],b[k]) for k in Hs)
            assert all(t[k]==u and b[k]==imp and k in P[j] for k in Hs)
            t[j],w[j]=ausgang(u,imp,eta if j==e else -eta)
        else:
            w[j]=Q(1,8) if j<4 else Q() if j in QUELLEN else stimme('w'+str(j))
            t[j]=Q(0) if j==0 else stimme('X'+str(j))/w[j] if j in (8,9,10) else stimme('t'+str(j))
    soll=dict(enumerate(schalte(m,d,s,0)[:3]))
    soll[3]=S*(t[3]-TAU)-(W-2048)
    soll[7]=S*(t[7]-7)
    for k,q in QUELLEN.items():soll[k]=2*S*(t[k]-q)
    F={i:Q(19) for i in (4,5,6,11,12,13,14,16,18,19,21,*Hs)}
    R={i:-soll.get(i,0) for i in range(e) if i not in (8,9,10)}
    f={}
    for (i,j),ck in c.items():
        assert t[i]<t[j]
        f[i,j]=ck*w[j]*(t[j]-t[i])
        if i in R:R[i]+=f[i,j]
        if j in R:R[j]-=f[i,j]
        if j in F:F[j]+=ck*(t[j]-t[i])**2
    return t,w,P,soll,R,F,f

def test(m,n,netz,d,a,W,et,alle=False):
    t,w,P,soll,R,F,f=lauf(m,n,d,a,W,et,netz)
    assert max(map(abs,R.values()))<Q('6.91e-21') and max(map(abs,F.values()))<Q('1.8e-27')
    assert abs(R[20]-R[17])<Q('5.01e-42') and all(R[k]==0 for k in (*netz[2],21))
    assert all(0<w[i]<1 for i in w if i not in QUELLEN)
    assert schalte(m,d,-1,0)[:2]==schalte(m,d,+1,0)[:2]
    meld={}
    empfang={}
    ideals=[frozenset()]
    for j in sorted(P,key=lambda i:(len(P[i]),i)):
        vergangen={i:P[i] for i in P[j]}
        felder={i:(t[i],w[i]) for i in P[j]|{j}}
        start,ab=nachricht(j,vergangen,felder,soll.get(j,Q(0)))
        assert ab=={i:v for (i,k),v in f.items() if k==j and i in U}
        meld[j]=(start,ab)
        eltern=P[j]-frozenset().union(*vergangen.values())
        empfang[j]=zusammen({j:meld[j]},*(empfang[i] for i in eltern))
        assert set(empfang[j])==P[j]|{j}
        if alle:ideals.extend([A|{j} for A in ideals if P[j]<=A])
    if not alle:ideals=[frozenset(U),frozenset(P)]
    g=gamma16({i:P[i] for i in P[16]},{i:t[i] for i in P[16]|{16}})
    assert Q('.052456483687')<g<Q('.052456483688')
    maximal=set(P)-set().union(*P.values())
    assert maximal=={10,n-1,n}
    assert zusammen(*(empfang[j] for j in maximal))==meld
    treffer={j for j in P if U<=P[j]}
    assert {j for j in treffer if not treffer&P[j]}=={7,*netz[2]}
    aktiv={k for (i,k),v in f.items() if i in U and k not in U and v}
    assert maximal<=aktiv and not any(aktiv<=P[j]|{j} for j in P)
    ist,gesamt,rest=moment(meld)
    assert rest=={i:-R[i] for i in U}
    assert all(abs(v)<Q('6.91e-21') for v in rest.values())
    sollwert=projiziere(gesamt,g)
    fertig=projiziere(ist,g)
    # Nur die drei Anfangsreaktionen, W, t3 und w19. Keine Eingabe eines späteren Felds.
    qk=frueh(tuple(soll[i] for i in (0,1,2)),W,t[3],w[19])
    assert sollwert[0]==qk[0] and abs(sollwert[1]-qk[1])<Q('1e-47')
    assert abs(fertig[0]-sollwert[0])<Q('4.84e-20') and abs(fertig[1]-sollwert[1])<Q('7.74e-19')
    assert Q('-.334')<sollwert[0]<Q('-.205')
    # Der erste gemeinsame Nachfolger empfängt jede U-Meldung über die Eltern.
    for i in treffer:
        assert moment(empfang[i])[1]==gesamt
    # Rohwerte ändern sich beim Hinzufügen eines einzelnen Endes.
    for i in (n-1,n):
        assert sum(meld[i][1].values())!=0
    beobachtet=0
    for A in ideals:
        pkt={k:meld[k] for k in A}
        real,prognose,r=moment(pkt)
        # Unabhängig aus den Innenpaaren. Exakt auch für nichtstationäre Zwischenstände.
        B=U&A
        for k in range(3):
            ziel=sum(t[i]**k*soll.get(i,0) for i in B)+sum((t[j]**k-t[i]**k)*a for (i,j),a in f.items() if i in B and j in B)
            assert ziel==prognose[k]
        assert all(v==soll.get(i,0)+sum(f[j,i] for j in P[i])-sum(f.get((i,j),0) for j in A) for i,v in r.items())
        if U<=A:
            assert prognose==gesamt
            beobachtet+=1
            if U==A:assert real==(0,0,0)
    if alle:
        # Anzahl aller linearen Erweiterungen ohne Aufzählung jeder einzelnen Reihenfolge.
        pfade={frozenset():1}
        for A in sorted(ideals,key=len)[1:]:
            pfade[A]=sum(pfade.get(A-{i},0) for i in A)
        assert len(pfade)==len(ideals)
        print('N',n,m,'Präfixe',len(ideals),'ab U',beobachtet,'Folgen',pfade[frozenset(P)],
              'minimale Leser',sorted(j for j in treffer if not treffer&P[j]))
    return sollwert,fertig

if __name__=='__main__':
    anzahl=0
    for n in (25,26):
        netz=struktur(n)
        for m in 'LBU':
            l,r=FENSTER[m]
            for d,a,W in product([l,(l+r)/2,r],[Q('-1.5e-9'),Q(),Q('1.5e-9')],[Q('2048.99'),Q(2049),Q('2049.01')]):
                test(m,n,netz,d,a,W,Q(-1 if anzahl%2 else 1)*Q(999,1000))
                anzahl+=1
            result=[test(m,n,netz,Q(1941),Q(0),Q(2049),et,et==0) for et in [Q(0),Q(-1,3),Q(2,3)]]
            assert len(set(result))==1
            anzahl+=3
    print('PASS |',anzahl,'Läufe mit Signalen aus der Vergangenheit, alle Präfixe an sechs Kontrollpunkten')

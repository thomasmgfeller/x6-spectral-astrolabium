# SPDX-License-Identifier: Apache-2.0
"""I1.10. Erst zwei lokale Aufzeichnungen, dann drei Abschlussvarianten."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import sys, json
from hashlib import sha256
if not __debug__:raise SystemExit('Ohne -O ausführen.')
ROOT=Path(__file__).resolve().parent
SYS=ROOT/'ref'/'ref'/'ref'/'ref'
sys.path[:0]=[str(ROOT),str(SYS)]
from antwort import antwort3,antwort19,rueckweg,P3,P19,B,LAMBDA
from wachstum import (FENSTER, A, TAU, S, vorbereiten, ausgabe, ALPHA, BETA,
                       ELL, T16, T19, BASIS, quelle,wachse)

def anfang(info,reihenfolge):
    # Ausschliesslich der Vorlauf I1.6 und der gemeinsame Anfang. Keine Endvariable.
    c,d=vorbereiten(info)
    f={i:(BASIS[i],Q(1,8)) for i in range(3)}
    assert f[2][0]==B
    ant={}
    for j in reihenfolge:
        if j==3:
            f[j]=(ausgabe(info,'t3'),Q(1,8))
            ant[j]=antwort3({i:f[i] for i in P3})
        elif j==15:
            f[j]=(TAU[j],Q())
        elif j==16:
            assert 15 in f
            f[j]=(T16,c/ALPHA)
        elif j==19:
            assert 16 in f
            f[j]=(T19,d/(BETA+ELL))
            ant[j]=antwort19({i:f[i] for i in P19})
    assert rueckweg(ant[3],ant[19])==(f[3][0],f[19][1])
    return f,ant

def raster():
    for m,s in product('LBU',(-1,1)):
        l,h=FENSTER[m]
        for D,a,W in [(Q(1941),Q(0),Q(2049)),*product((l,(l+h)/2,h),(-A,Q(0),A),
                         (Q('2048.99'),Q(2049),Q('2049.01')))]:
            yield m,D,a,s,W

def pruefe(info,eltern,felder,delta):
    from entscheidung import FEST,schalte
    m,D,a,s,W=info
    n=(51+s)//2
    P={j:v for j,v in eltern.items() if j!='T'}
    F={j:Q(19)for j in (4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1))}
    J={j:Q()for j in P if j not in (8,9,10)}
    t={i:felder[i][0] for i in P}
    w={i:felder[i][1] for i in P}
    grenzen=felder['T']
    assert grenzen[1]==Q(1,2**20)
    P[n-1]=eltern['T']
    t[n-1],w[n-1]=grenzen
    if delta is not None:
        P[n]=eltern['T']
        t[n-1]-=delta
        t[n]=grenzen[0]+delta
        w[n]=w[n-1]=grenzen[1]/2
    assert all(P[i]<v and t[i]<t[j]for j,v in P.items()for i in v)
    assert all(w[j]==0 if j in (15,17,20,22) else 0<w[j]<1 for j in P)
    for j,v in P.items():
        for i in v:
            k=sum(i in P[l] for l in v)
            c=(1,-9,16,-8,0)[min(k,4)]+FEST.get((i,j),Q())
            if not c:continue
            x=t[j]-t[i]
            if j in F:F[j]+=c*x*x
            y=c*w[j]*x
            if i in J:J[i]+=y
            if j in J:J[j]-=y
    for i,z in enumerate(schalte(m,D,s,0)[:3]):J[i]-=z
    for i in (15,17,20,22):J[i]-=quelle(i,D,a)
    J[3]-=S*(t[3]-Q(19,6))-(W-2048)
    J[7]-=S*(t[7]-7)
    assert max(map(abs,(*F.values(),*J.values())))<Q('7e-21')
    assert abs(J[20]-J[17])<Q('5e-42')
    assert min(w[j]for j in range(23,n-1))>Q('1e-20')
    return F,J

def main():
    # Reproduzierbarkeit der ursprünglichen unmodifizierten Laufzeitdateien.
    sig=json.loads((SYS.parent/'Prognosen.json').read_bytes())['I1.6']
    for name in ('wachstum.py','abschluss.py','Felder.json'):
        assert sha256((SYS/name).read_bytes()).hexdigest()==sig[name]
    vor=[];liste=[15,16,19]
    for info in raster():
        ergebnisse=[anfang(info,liste[:i]+[3]+liste[i:])for i in range(4)]
        assert ergebnisse.count(ergebnisse[0])==4
        f,r=ergebnisse[0]
        vor.append((info,f,r))
    assert len(vor)==len({v[0]for v in vor})==168
    quelle_alt=json.loads((SYS.parent/'Prognosen.json').read_bytes())['Prognosen']
    assert len(quelle_alt)==168
    for a,(info,f,_) in zip(quelle_alt,vor,strict=True):
        assert (a['Modus'],Q(a['D']),Q(a['a']),a['s'],Q(a['W']))==info
        assert (Q(a['x']),Q(a['y']))==(f[16][1],f[19][1])
    print('PASS | 168 Eingaben, je vier Reihenfolgen, 672 Auswertungen. Beide Gewichte wie in I1.7.')
    sys.path.insert(0,str(SYS.parent.parent))
    from entscheidung import eltern
    summe=0
    for k,(info,feld,antwort) in enumerate(vor):
        p,f,kanal=wachse(*info,seed=k+2026)
        assert all(f[i]==v for i,v in feld.items())
        assert all(kanal[2][j]==v for j,v in ((3,info),(15,vorbereiten(info))))
        assert eltern(p['T'],p)==({23} if info[3]==-1 else {11,13,23,24})
        rest=[pruefe(info,p,f,d)for d in (None,Q(),Q(1,128))]
        assert rest[0]==rest[1]==rest[2]
        summe+=sum(len(g)+len(j)for g,j in rest)
        if k==28:
            assert info==('L',1941,0,1,2049)
            print('Beispiel N26 L | t3,w19,R3,R19 gerundet auf 20 Stellen')
            print(*(round(x*10**20)for x in (f[3][0],f[19][1],antwort[3],antwort[19])))
    assert summe==17136
    print('PASS | 504 Abschlüsse, 17136 Gleichungsprüfungen. Residuen unverändert. Differenz < 5e-42.')

if __name__=='__main__':main()

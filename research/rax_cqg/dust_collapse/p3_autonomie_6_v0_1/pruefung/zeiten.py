# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Kontrolle der Zeitbereiche im Modell Autonomie 5, Variante A.

Aufruf mit Python 3.11+ ohne Fremdbibliotheken
    python3 -IBS zeiten.py X6_Anfangsreaktionen_Pruefpaket.zip
Ein Verzeichnis mit Modell.json und Zertifikate.json ist ebenfalls zulässig.
Aus dem ursprünglichen Nachweis wird kein Programm importiert oder ausgeführt.

Die Zeitvariablen sind ganze Zahlen in Einheiten 1/D. Alle Modellkoeffizienten
sind ganzzahlige Vielfache von 1/C. Die Wurzeln werden durch strikte Vorzeichen
des ursprünglichen Polynoms an rationalen Teststellen nachgewiesen. Die Wahl
der Teststellen ist unerheblich für die Gültigkeit. Bei nur einer erlaubten
Wurzel wird eine mögliche zweite durch das Vorzeichen beim spätesten unteren
Vorgängerwert ausgeschlossen. Beide möglichen Wurzeln bei 18 und 21 werden
zunächst eingeschlossen. Die Zweigwahl erfolgt erst nach den Bilanztests.

Für die enge Kontrolle von t3 wird die Stellergleichung mit |J3|<24 verwendet.
Statt t3-Ableitungen und Monotonie genügen direkt geprüfte Teilintervalle.
Die Aussagen gelten für sämtliche Lösungen der vorausgesetzten Gleichungen.
Weder Existenz noch die Trennung der J-Tripel folgt allein aus dieser Datei.
"""
import argparse
import json
from fractions import Fraction
from hashlib import sha256
from math import isqrt
from pathlib import Path
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError('Ohne -O oder -OO ausführen.')

MODEL = '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
D = 6*10**40
C = 10**11
S = 2**21
Z = (15,17,20,22)
INNER = (4,5,6,11,12,13,14,23)
SCALE = 10**18
assert D%(6*S*10**7)==0 and C%256==0 and D%SCALE==0


def lese(p):
    p = Path(p)
    if p.is_dir():
        model,rows = ((p/file).read_bytes() for file in ('Modell.json','Zertifikate.json'))
    else:
        with ZipFile(p) as z:
            model,rows = (z.read('X6_Anfangsreaktionen/'+file)
                          for file in ('Modell.json','Zertifikate.json'))
    assert sha256(model).hexdigest()==MODEL
    return *json.loads(model),json.loads(rows)


def graph(n,model):
    E = model[str(n)]['E']
    H = [[0]*n for _ in range(n)]
    for i,j in E:
        assert 0<=i<n and 0<=j<n and i!=j and not H[i][j]
        H[i][j]=1
    # Das Quadrat der Relationsmatrix zählt die offenen Intervalle.
    R = [[sum(H[i][k]*H[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    assert all(H[i][j] or not R[i][j] for i in range(n) for j in range(n))
    assert sum(H[0])==n-1
    extra={(15,16):-1,(16,18):-1,(17,18):-1,(18,7):-1,
           (22,7):-89*C//8,(22,21):19969*C//256}
    assert all(H[i][j] for i,j in extra)
    P=[{i for i in range(n) if H[i][j]} for j in range(n)]
    F=[{} for _ in range(n)]
    O=[{} for _ in range(n)]
    for i,j in E:
        c = C*(1,-9,16,-8,0)[min(4,R[i][j])]+extra.get((i,j),0)
        if c:
            F[j][i]=c
            O[i][j]=c
    return P,F,O


def point(v):
    return (v,v)


def line(v, terms):
    """Extremwerte einer Linearkombination auf v."""
    lo = hi = 0
    for i,c in terms.items():
        a,b = v[i]
        lo += c*(a if c>0 else b)
        hi += c*(b if c>0 else a)
    return lo,hi


def G(v,F,j):
    return line(v,{**{i:-c for i,c in F[j].items()},j:sum(F[j].values())})


def Fwerte(v,row,x):
    """Extremwerte direkt aus 19 + Summe c*(x-t_i)^2, auch innerhalb der Box."""
    l = h = 19*C*D**2
    for i,c in row.items():
        a,b = v[i]
        xx,yy = (x-a)**2,(x-b)**2
        u = 0 if a<=x<=b else min(xx,yy)
        w = max(xx,yy)
        l += c*(u if c>0 else w)
        h += c*(w if c>0 else u)
    return l,h


def stelle(v,row,sg,mode):
    # Bloss ein Vorschlag, keine Wurzeleinschliessung durch diese Formel.
    a=b=0
    f=19*C*D**2
    for i,c in row.items():
        x=v[i][int(c*mode>0)]
        a+=c
        b+=c*x
        f+=c*x*x
    if a==0:
        return f//(2*b)
    return (b+sg*isqrt(b*b-a*f))//a


def nullstelle(v,P,F,j):
    """Zertifiziert sämtliche nach der Zeitordnung zulässigen Nullstellen."""
    row=F[j]
    assert set(row)<=P[j]<=v.keys()
    unten=max(v[i][0] for i in P[j])
    oben=max(v[i][1] for i in P[j])
    a=sum(row.values())
    if j in (18,21):
        assert a>0
        signs=(-1,1)
    elif a:
        # Am Wert unten stimmt das Vorzeichen nicht mit dem Leitkoeffizienten
        # überein. Eine Wurzel liegt zwingend links davon und scheidet aus.
        l,h=Fwerte(v,row,unten)
        assert (h<0 if a>0 else l>0),(j,l,h)
        signs=(1 if a>0 else -1,)
    else:
        # Bei A=0 erzwingt der nachfolgende Vorzeichenwechsel eine einfache
        # Nullstelle und schliesst das identisch verschwindende Polynom aus.
        signs=(-1,)
    result=[]
    for sg in signs:
        r=[stelle(v,row,sg,m) for m in (-1,1)]
        lo=min(r)-2
        hi=max(r)+2
        assert oben<lo<hi
        L=Fwerte(v,row,lo)
        H=Fwerte(v,row,hi)
        assert (L[1]<0<H[0] if sg==1 else H[1]<0<L[0]),(j,a,sg,L,H)
        result.append((lo,hi))
    if len(result)==2:
        assert result[0][1]<result[1][0]
        assert G(v|{j:result[0]},F,j)[1]<0<G(v|{j:result[1]},F,j)[0]
    return result


def innen(v,P,F,intervall):
    v=v|{3:intervall}
    for j in INNER:
        v[j],=nullstelle(v,P,F,j)
    assert v[4]==v[5]==v[6]
    return v


def vorlauf(g,k,tau,P,F):
    assert tau[1]==tau[2]
    v={0:point(0),1:point(D),2:point(2*D+k*(D//S))}
    for i,z in zip(Z,tau,strict=True):
        u=Fraction(z)*D
        # Zum Sollwert kommt höchstens 5*10^-7/S hinzu.
        delta=5*D//(10**7*S)
        v[i]=(u//1-delta,-((-u)//1)+delta)
    zweige={}
    for j in (16,19,18,21):
        r=nullstelle(v,P,F,j)
        v[j]=(r[0][0],r[-1][1])
        if len(r)==2:
            zweige[j]=r
    assert all(0<l<=h<6*D for i,(l,h) in v.items() if i)
    return v,zweige


def struktur(n,P,F,O):
    T=n-1
    # Kanten, die in den analytischen Abschätzungen benutzt werden.
    def ganz(row):
        return {k:C*v for k,v in row.items()}
    assert all(F[j]==ganz({0:-8,1:16,2:-9,3:1}) for j in (4,5,6))
    assert F[3]==ganz({0:16,1:-9,2:1})
    assert F[13]==ganz({3:-8,4:1,5:1,6:1})
    assert O[3]==ganz({4:1,5:1,6:1,11:16,13:-8,**{j:-8 for j in range(23,T)}})
    assert O[11]==ganz({7:16,8:-8,12:1,14:-9})
    assert O[12]==ganz({7:-9,8:16,9:-8,14:1})
    assert [sum(map(abs,F[j].values()))//C for j in (11,12,14)]==[26,20,43]
    assert all(sum(map(abs,F[j].values()))<=a*C for j,a in ((11,26),(12,20),(14,43)))
    assert O[7]==ganz({8:1,9:-9,10:16}) and sum(map(abs,F[7].values()))<120*C
    assert all(i in P[j] for i,j in ((11,12),(12,14),(14,7),(7,8),(8,9),(9,10),(23,T)))
    # Aus J11=J12=J14=0 folgen nacheinander obere Grenzen für 8*X_i/t7
    # mit X_i=w_i*t_i. An den Ausgängen wird keine Endzeit vorausgesetzt.
    assert 16+1+26+8<8*7 and 16*7+1+20+8<8*18 and 1+16*18+43+8<8*43
    assert 7+9*18+16*43+120<1000 and 7000*10**4<34*(S-1000)
    h=ganz({7:1,8:-9,9:16,10:-8})
    a,b={25:(16,-9),26:(-8,16)}[n]
    assert O[14]==h and O[18]==h|{7:C-1}
    assert O[19]==h|ganz({21:1,T:a,**{j:-9 for j in range(23,T)}})
    assert O[21]==ganz({T:b,**{j:1 for j in range(23,T)}})
    assert all(F[j]==F[23] and P[j]==P[23] and O[j]=={T:C} for j in range(23,T))
    # L=wT*(tT-t23)>0. In J21 sind die beiden Terme gleichsinnig. Für
    # 1<x<1.5, G23>19 folgt |b+nu*x/G23|>8 und |b|*x>9.
    assert (abs(b)-8)*19*2>3*(n-24) and abs(b)>=9
    # In B19 gilt a-9*nu*y/G23>-10 sowie a*y>-12 bei 0<y<1.5.
    assert (a+10)*19*2>27*(n-24) and 3*a>=-24
    assert 3*10<=4*8 and 3*12<=4*9 and 3*(200-110)>4*67
    # t17 und t20 unterscheiden sich nur durch die Impulsdifferenz/K.
    assert sum(map(abs,O[20].values()))<=67*C
    assert all(O[20].get(j,0)-O[17].get(j,0)==int(j==18) for j in range(n))
    assert 191*5*S<1000*(S-67)


def grob(v,rr,P,F):
    b=v[2][0]
    assert 1999*D<1000*b<2001*D
    # Für z>=4 verletzt F4 die Zeitordnung. F4(z) sinkt dann und ist schon
    # bei z=4 negativ. Seine Steigung in x bei festem z ist ebenfalls negativ.
    assert 35*D**2<9*(4*D-b)**2 and 18*b-32*D<8*D
    # F13 liefert 5*(t13-z)^2<19. So liegen t4..6 und t13 unter 6.
    assert 19<5*(6-4)**2
    u=v|{3:(D,4*D),4:(D,6*D),5:(D,6*D),6:(D,6*D)}
    for j,oben in ((11,25),(23,30)):
        # Direkte Vorzeichen an der rechten Grenze.
        assert sum(F[j].values())>0 and Fwerte(u,F[j],oben*D)[0]>0
        assert G(u|{j:point(oben*D)},F,j)[0]>0
    assert 3*6+16*25+8*6+16*30+26*4==1050
    assert 19*D//6-(2048+1050)*D//S>3165*D//1000
    assert 19*D//6+(2048+1050)*D//S<3169*D//1000
    # Alle Eingaben des aktuellen (g,k), jeweils mit BEIDEN Zweigen.
    assert G(v,F,19)[1]<-99*C*D//100
    a,b=G(v,F,21)
    assert -67*C*D<1000*a<=1000*b<67*C*D
    assert v[21][0]-v[19][1]>D//5 and v[19][1]<v[18][0]
    assert rr[18][0][1]<5037*D//1000 and v[17][0]>4846*D//1000
    # Die Vorzeichen der nach J21 erzwungenen Wurzel sind sgN=(-,+).
    # B19>0.11*w21, G19<0 und G14<0 erzwingen H0(t18)<0 durch Affinität.
    # Wegen O18[7]=C-1 ist folglich G18<0. Die Vorzeichen der beiden
    # Wurzelintervalle wurden direkt in nullstelle() kontrolliert.
    assert 67*2000<1000*8*19   # w23 < 1/2000
    for idx in range(8):
        l=(3165*D//1000)+idx*D//2000
        z=innen(v,P,F,(l,l+D//2000))
        assert G(z,F,23)[0]>19*C*D and G(z,F,14)[1]<-10*C*D
        assert z[18][1]<z[14][0] and z[23][0]>635*D//100
        assert D<z[23][0]-z[21][1] and 2*(z[23][1]-z[21][0])<3*D
        assert 0<z[23][0]-z[19][1] and 2*(z[23][1]-z[19][0])<3*D
        # Einseitige Stellerschranken. Auf der positiven Seite den Abzug
        # w3*G3 behalten, statt ihn wegzulassen. Das ergibt |J3|<24.
        g0,g1=G(z,F,3)
        assert g0>0
        positiv=3*(z[4][1]-l)+16*(z[11][1]-l)
        negativ=8*(z[13][1]-l)*2000+16*(z[23][1]-l)
        assert 8*C*positiv-g0<24*8*C*D
        assert 8*C*negativ+2000*g1<24*8*C*D*2000


def zelle(d,n,v,rr,P,F):
    box=d['t'+str(n)]
    assert len(box)==n and all(type(l) is type(h) is int and l<=h for l,h in box)
    box=[(l*(D//SCALE),h*(D//SCALE)) for l,h in box]
    a,b=d['W']
    v=v|{18:rr[18][0],21:rr[21][n-25],7:(69966*D//10000,70034*D//10000)}
    # Untere Hilfswerte, keine Behauptung, alle Ausgänge seien fest.
    for i in (8,9,10,n-1):
        assert box[i][0]==box[i][1]<=(v[7][0] if i!=n-1 else 635*D//100)
    l=19*D//6+(a-2048-24)*D//S
    h=19*D//6+(b-2048+24)*D//S
    assert 3165*D//1000<l<h<3169*D//1000
    anzahl=0
    intervalle=[(l,h)]
    while intervalle:
        l,h=intervalle.pop()
        t=innen(v,P,F,(l,h))
        if n==26:
            t[24]=t[23]
        assert set(t)==set(range(n))-{8,9,10,n-1}
        if all(box[i][0]<=a0<=b0<=box[i][1] for i,(a0,b0) in t.items()):
            anzahl+=1
        else:
            assert h-l>D//10**10,(d['g'],d['k'],n,d['W'],
                   [(i,box[i],t[i]) for i in t if not box[i][0]<=t[i][0]<=t[i][1]<=box[i][1]])
            m=(l+h)//2
            intervalle.extend([(l,m),(m,h)])
    return anzahl


def pruefe(p):
    modell,tabelle,daten=lese(p)
    graphen={n:graph(n,modell) for n in (25,26)}
    for n in graphen:
        struktur(n,*graphen[n])
    assert all(graphen[25][j][i]==graphen[26][j][i]
               for j in (0,1) for i in (*INNER,3,16,18,19,21))
    P,F,_=graphen[25]
    katalog={(d['g'],d['k'],*d['W']):d for d in daten}
    assert len(katalog)==len(daten)==1408
    teil=0
    for g,lim,breite in [('H',32,256),('G',6,128)]:
        keys=set(range(-lim,lim+1))-{0}
        assert set(tabelle[g])==set(map(str,keys))
        for k in sorted(keys):
            v,rr=vorlauf(g,k,tabelle[g][str(k)],P,F)
            grob(v,rr,P,F)
            for a in range(0,4096,breite):
                d=katalog.pop((g,k,a,a+breite))
                assert type(d['k']) is int and all(type(w) is int for w in d['W'])
                for n in (25,26):
                    teil+=zelle(d,n,v,rr,*graphen[n][:2])
    assert not katalog
    print('PASS | 76 Tabellenzeilen, beide Zweige bei 18 und 21, |J3|<24.')
    print('PASS | 1408 reelle W-Intervalle, 2816 Zeitquader,',teil,'enge Teilintervalle.')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('paket',type=Path)
    pruefe(cli.parse_args().paket)

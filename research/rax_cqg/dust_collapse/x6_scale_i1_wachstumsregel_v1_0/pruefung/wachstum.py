# SPDX-License-Identifier: Apache-2.0
"""Vorwärtslauf. Nur Felder.json und abschluss.py. Keine Graphdatei, keine Lösungssuche am Endrand."""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
from functools import lru_cache
from random import Random
import sys,json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from abschluss import meldung, angebote
if not __debug__:raise SystemExit('Bitte ohne -O starten.')
S=2**21
A=Q('1.5e-9')
FENSTER={'L':(Q('1938.81'),Q('1948.07')),'B':(Q(1901),Q(2050)),'U':(Q('1940.9995'),Q('1941.002'))}
GEW7=Q(786361718748578919257229775609,2*10**32)
TAU={15:Q(196609,65536),17:Q(39,8),20:Q(39,8),22:Q(3103509814784168160466873,604462909807314587353088)}
RATEN={(d['modus'],d['s']):{k:tuple((i,j,l,Q(c)) for i,j,l,c in ps) for k,ps in d['felder'].items()}
        for d in json.loads((ROOT/'Felder.json').read_bytes())}

def konstant(key):
    a={p[key]for p in RATEN.values()}
    (werte,)=a
    ((i,j,l,c),)=werte
    assert i+j+l==0
    return c
T16,T19=konstant('t16'),konstant('t19')
# Die zwei Beträge beziehen sich auf die lokalen, hier endlich genauen Uhren.
BASIS={0:Q(),1:Q(1),2:2+Q(32,S),15:TAU[15],16:T16}
ALPHA=-sum(c*(T16-BASIS[i])for i,c in [(0,-8),(1,16),(2,-9),(15,1-Q(1,10**11))])
BETA=-sum(c*(T19-BASIS[i]) for i,c in [(1,-8),(2,16),(15,-9),(16,1)])
ELL=T19-T16
assert ALPHA>0 and BETA>0 and ELL>0

def parameter(m,D,a):
    L,H=FENSTER[m]
    assert L<=D<=H and -A<=a<=A
    return (2*D-L-H)/(H-L),a/A

@lru_cache(maxsize=12000)
def ansatz(m,D,a,s,key):
    u,v=parameter(m,D,a)
    co=[Q()]*5
    for i,j,k,c in RATEN[m,s][key]:co[k]+=c*u**i*v**j
    return tuple(co)

def horner(co,z):
    w=Q()
    for c in reversed(co):w=w*z+c
    return w

def ausgabe(info,key):
    m,D,a,s,W=info
    return horner(ansatz(m,D,a,s,key),100*(W-2049))

def vorbereiten(info):
    return ALPHA*ausgabe(info,'w16'),(BETA+ELL)*ausgabe(info,'w19')

def quelle(j,D,a):
    d=D/10**17
    return {15:Q(),17:(a-d)/2,20:(a+d)/2,22:-a}[j]

def uhren(t17,t20):
    # p17,p20 aus ihren lokalen, ungerundeten Uhren. Keine Kenntnis von s oder W.
    links,rechts=(2*S*(t-TAU[17]) for t in (t17,t20))
    return 10**17*abs(rechts-links),links+rechts

def wiederfinden(co,y):
    """Einzige Nullstelle der monotonen lokalen Gleichung. Exakt für rationale Eingaben."""
    b=[co[0]-y,*co[1:]]
    while b and not b[-1]:b.pop()
    assert len(b)>=2
    den=lcm(*(v.denominator for v in b))
    g=[int(v*den) for v in b]
    # Nach dem rationalen Nullstellensatz teilt der gekürzte Nenner den Leitkoeffizienten.
    h=abs(g[-1])
    # Alle Kandidaten sind also k/h. Binärsuche in diesem Gitter.
    c=[v*h**(len(g)-1-i) for i,v in enumerate(g)]
    l,r=-h,h
    while l<=r:
        k=(l+r)//2
        z=0
        for v in reversed(c):z=z*k+v
        if z==0:return Q(k,h)
        if z<0:l=k+1
        else:r=k-1
    raise ValueError('Kein erzeugtes rationales Signal. Für gestörte Werte gilt diese Regel nicht.')

def lese(grund,v,key):
    assert key in ('w16','w19')
    hits=[]
    for s in (-1,1):
        c=ansatz(*grund,s,key)
        if horner(c,-1)<=v<=horner(c,1):hits.append((s,c))
    ((s,c),)=hits
    z=wiederfinden(c,v)
    return (*grund,s,2049+z/100)

# Namen bezeichnen Ports des vorgegebenen Stamms. 4 und 5 haben identische
# Rollen, ebenso die zwei gemeinsamen Kinder. Keine Reihenfolge nach Nummer.
STAMM={0:(),1:(0,),2:(1,),3:(2,),4:(3,),5:(3,),6:(3,),7:(14,18,19,22),8:(7,),9:(8,),10:(9,),
       11:(4,5),12:(6,11),13:(4,5,6),14:(12,13),15:(2,),16:(15,),17:(0,),18:(16,17,20),
       19:(16,),20:(0,),21:(19,22),22:(1,17,20)}
def rolle(j):
    return {5:4,24:23}.get(j,j)

def wachse(m,D,a,s,W,seed=0):
    """Nur die erste Präparation und die Wahl bei 2 gehen als Eingaben ein."""
    D,a,W=map(Q,(D,a,W))
    parameter(m,D,a)
    assert s in (-1,1) and abs(W-2049)<=Q('.01')
    rng=Random(seed)
    past={}; post=[]; felder={}; kanal={}; plan=dict(STAMM)
    # Die Warteschlange dient nur der Wahl unter aktivierten Geburten.
    # Die Ausgaben lesen ausschliesslich die jeweils angegebenen Eltern.
    while plan or 'T' not in past:
        optionen=angebote(post) if 'T' not in past else set()
        assert len(optionen)<=1
        erlaubt=[j for j,eltern in plan.items() if all(i in past for i in eltern)]
        if optionen:erlaubt.append('T')
        j=rng.choice(erlaubt)
        eltern=next(iter(optionen)) if j=='T' else plan.pop(j)
        past[j]=frozenset(eltern).union(*(past[i]for i in eltern))
        eingang={i:(kanal[i][j] if i==2 else kanal[i])for i in eltern}
        if j==0:
            t,w,out=Q(0),Q(1,8),(m,D,a)
        elif j==1:
            t,w,out=Q(1),Q(1,8),eingang[0]
        elif j==2:
            # Grundpräparation über 1, lokales Ergebnis s, W einschliesslich der Kalibrierung.
            info=(*eingang[1],s,W)
            t,w,out=BASIS[2],Q(1,8),{3:info,15:vorbereiten(info)}
        elif j in (17,20):
            out,d0,a0=eingang[0]
            t=TAU[j]+quelle(j,d0,a0)/(2*S)
            w=Q()
        elif j==22:
            d0,a0=uhren(felder[17][0],felder[20][0])
            out=(eingang[17],d0)
            t,w=TAU[22]-a0/(2*S),Q()
        elif j==15:
            t,w,out=TAU[15],Q(),eingang[2]
        elif j==16:
            c,d=eingang[15]
            t,w,out=T16,c/ALPHA,d
        elif j==19:
            t,w,out=T19,eingang[16]/(BETA+ELL),None
        else:
            if j==18:
                assert eingang[17]==eingang[20]
                info=lese((eingang[17],*uhren(felder[17][0],felder[20][0])),felder[16][1],'w16')
            elif j==21:
                info=lese((*eingang[22],2*S*(TAU[22]-felder[22][0])),felder[19][1],'w19')
            elif j==3:info=eingang[2]
            else:
                daten={h for h in eingang.values()if isinstance(h,tuple)and len(h)==5}
                (info,)=daten
            out=info
            k=23+(3+info[3])//2 if j=='T' else rolle(j)
            w=(Q(1,8) if j==3 else GEW7 if j==7 else Q(1,2**20) if j=='T'
               else ausgabe(info,'w'+str(k)))
            t=ausgabe(info,'X'+str(k))/w if j in (8,9,10) else ausgabe(info,'t'+str(k))
            if j==21:
                # Lokales Anfordern von einem oder zwei gemeinsamen Kindern.
                for v in range(23,23+(3+info[3])//2):plan[v]=(4,5,6,21)
        kanal[j]=out
        felder[j]=(t,w)
        # Jede Meldung verwendet nur die eigene Vergangenheit. Die Marke kommt
        # über die 3-Linie oder wurde an einer Zusammenführung lokal rekonstruiert.
        if j!='T' and isinstance(out,tuple) and len(out)==5:
            meld=meldung(j,{i:past[i]for i in past[j]},{2:out[3]} if 2 in past[j] else {})
            if meld is not None:post.append(meld)
    return past,felder,kanal

def fmt(x,n=16):
    a=round(x*10**n)
    return ('-'if a<0 else '')+str(abs(a)//10**n)+'.'+str(abs(a)%10**n).zfill(n)
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('modus',choices=list('LBU'))
    ap.add_argument('D',type=Q)
    ap.add_argument('s',type=int,choices=(-1,1))
    ap.add_argument('--a',type=Q,default=Q())
    ap.add_argument('--W',type=Q,default=Q(2049))
    ap.add_argument('--seed',type=int,default=0)
    opt=ap.parse_args()
    past,f,k=wachse(opt.modus,opt.D,opt.a,opt.s,opt.W,opt.seed)
    print('Geburtsfolge',*past)
    print('Eltern von T',sorted(past['T']-frozenset().union(*(past[i] for i in past['T']))))
    for j in (16,19):
        print(j,'t',fmt(f[j][0]),'w',fmt(f[j][1]))
    for j in (18,21):
        print('rekonstruiert an',j,'s',k[j][3],'W',k[j][4])

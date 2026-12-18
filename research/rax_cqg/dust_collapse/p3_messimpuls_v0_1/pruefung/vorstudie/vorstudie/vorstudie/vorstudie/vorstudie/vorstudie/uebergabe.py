# SPDX-License-Identifier: Apache-2.0
"""Zwei Perioden bei offenem X. Zertifikate für ganze Lastbereiche."""
from pathlib import Path
import sys, hashlib, json, copy
from concurrent.futures import ProcessPoolExecutor
BASIS=Path(__file__).resolve().parent
ALT=BASIS/'vorstudie'
sys.path.insert(0,str(ALT))
import lauf as alt
from zelle import (I,num,B,ZERO,ONE,pt,span,sq,total,energy,read,join,Lip)
from speicher import minimum
from intervall import Q

def vonpaar(p):
    return I(p[0]*10**48,p[1]*10**48)
def schneide(x,y):
    z=x.meet(y)
    assert z is not None,(x,y)
    return z
def hull(x,y):
    return span([x,y])
def skalare(d):
    return {k:v.pack(24) for k,v in d.items()}
def mit(c,i):
    t=copy.copy(c)
    t.P={**c.P,'u10':c.P['u10']+i}
    t.Pu=c.Pu+i
    return t
def pi():
    # Alternierende Reihen, Machin-Formel.
    def atan(x):
        t=total((-1)**j*ONE/((2*j+1)*x**(2*j+1))for j in range(56))
        return t+I(0,(ONE/(113*x**113)).b)
    return 16*atan(5)-4*atan(239)
REST=pi()-3
assert num('0.14159').a<REST.a<REST.b<num('0.14160').b
def Eminus(x):
    # Alternierende Exponentialreihe zwischen S25 und S26.
    assert 0<=x.a<=x.b<=2*B
    t=S=ONE
    for j in range(1,26):
        t=-t*x/j
        S=S+t
    return hull(S,S-t*x/26)
def sprung(schlupf,abfall,dose):
    # (1-exp(-k d))/k steigt mit d und fällt mit k.
    def f(k,d):return (ONE-Eminus(k*d))/k
    lo=f(pt(abfall.b),pt(dose.a))
    hi=f(pt(abfall.a),pt(dose.b))
    return schlupf*join(lo,hi)

def steigung(c,box,lip,faktor):
    # a = kumuliert übertragener Betrag. Im Fixpunkt steht a nur explizit
    # im dritten Zähler. Der Rest wird mit gewichteten Zeilensummen begrenzt.
    L=pt(lip)
    alpha=ONE/(faktor+2)
    bound=alpha/(ONE-L)
    vec=[bound.b]*3
    for _ in range(3):
        y=c.bild(tuple(Lip(v,m) for v,m in zip(box,vec)),ONE,ZERO,faktor)
        err=y[2].l
        vec=[min(m,z.l+(alpha.b if j==2 else 0))for j,(m,z)in enumerate(zip(vec,y))]
    k=-alpha+I(-err,err)
    assert -B//2<k.a<=k.b<0
    return k

def feld(c,s,h,f,box,x0,steps):
    x=c.fest(s,h,f,box,steps)
    y=c.bilanz(x,s,h,f,x0)
    alt.kontrolliere(c,y)
    return y

def programm(c,f,box,x0,N):
    # Ein und dieselbe Tabelle dient für Hin- und Rückweg mit derselben Belegung.
    ende=feld(c,ONE,ZERO,f,box,x0,12)
    strecke=[]
    for j in range(N):
        l,r=num(j)/N,num(j+1)/N
        s0,h0=alt.profil(l)
        s1,h1=alt.profil(r)
        s,h=join(s0,s1),hull(h0,h1)
        y=feld(c,s,h,f,box,x0,5)
        strecke.append((s,y['Last'],y['abstand'],y['C'],h0-h1))
    return ende,strecke

def takt(prog,vor,N,rueck=False):
    end,strecke=prog
    lag=end['Last'] if rueck else ZERO
    qf=zeit=ZERO
    vband=[];luecken=[]
    for s,k,gap,C,dh in (reversed(strecke) if rueck else strecke):
        if rueck:dh=-dh
        nach=qf+(C*dh/16 if dh.a>0 else ZERO)
        v=vor+lag-k-(ONE-s if rueck else s)/16-join(qf,nach)
        assert v.a>B and v.b<64*B,(v,rueck)
        zeit=zeit+ONE/N/(2*v).sqrt()
        qf=nach
        vband.append(v);luecken.append(gap)
    stand=vor+(lag if rueck else -end['Last'])-ONE/16-qf
    return stand,qf,zeit,span(vband+[stand,vor]),span(luecken)

def gTafel(N):
    def g(x):return num(64*x**3*(1-x)**3)
    def prim(x):return 64*x**4*(Q(1,4)-3*x/5+x*x/2-x**3/7)
    for j in range(N):
        a,b=Q(j,N),Q(j+1,N)
        g0,g1=g(a),g(b)
        def last(x):return x+(x if 2*j<N else 2-x)/16
        yield last(g0),last(g1),prim(b)-prim(a),b-a
KUPP=tuple((a,b,num(w),num(d))for a,b,w,d in gTafel(96))
assert (sum(w for _,_,w,_ in KUPP)-num(Q(16,35))).zero()

def mitte(v):
    dose=zeit=ZERO
    assert (v-17*ONE/16).a>B
    for g0,g1,w,dt in KUPP:
        speed=(2*(v-hull(g0,g1))).sqrt()
        dose=dose+4*w/speed
        zeit=zeit+dt/speed
    return dose,zeit,join(v-17*ONE/16,v)

def lauf(c,f,x0,free,V0,Q0,record,N):
    erweitert=mit(c,I(0,4*B))
    box,lip=erweitert.kontraktion(f)
    assert lip<B//40
    slope=steigung(erweitert,box,lip,f)
    k=2+slope
    p=c.P['u10'];gap=free['abstand']
    z=programm(c,f,box,x0,N)
    mu0=z[0]['mu']
    schneide(mu0,vonpaar(record[str(f)]['Ende']['mu']))
    delta0=-p-mu0
    assert delta0.a>0 and (delta0-4*k).b<0
    lim=delta0/k
    assert lim.b<4*B and (p+lim).b<0
    v=V0
    a=zeit=heat=impulsArbeit=slipHeat=feder=ZERO
    lastDelta=delta0
    results=[]
    alleLuecken=[gap];alleV=[v]
    for j in [1,2]:
        oldV=v
        v1,h1,t1,b1,l1=takt(z,v,N)
        dose,t2,b2=mitte(v1)
        d=schneide(lastDelta,-p-2*a-z[0]['mu'])
        assert d.a>0
        inc=sprung(d,k,dose)
        after=a+inc
        assert 0<inc.a and after.b<4*B and (p+after).b<0
        # Zusammenhängender Ast inklusive aller Zwischenbelegungen.
        pl=feld(mit(c,join(a,after)),ONE,ZERO,f,box,x0,8)
        nxt=programm(mit(c,after),f,box,x0,N)
        post=nxt[0]
        lastDelta=schneide(-p-2*after-post['mu'],d*join(Eminus(pt((dose*k).b)),Eminus(pt((dose*k).a))))
        assert lastDelta.a>0
        arbe=z[0]['mu']*inc+slope*sq(inc)/2
        lost=d*inc-k*sq(inc)/2
        # Zweite Auswertung über die Plateau-Endenergien.
        freiE=(-p-2*a-inc)*inc
        arbe=schneide(arbe,post['Last']-z[0]['Last'])
        lost=schneide(lost,freiE-arbe)
        assert lost.a>0
        v2=v1-ONE/8
        v3,h3,t3,b3,l3=takt(nxt,v2,N,True)
        h=h1+h3
        costs=ONE/4+h
        dv=arbe-costs
        v=schneide(v3,oldV+dv)
        zeit=zeit+t1+t2+t3+REST/(2*v).sqrt()
        a=after
        feder=feder+h
        slipHeat=slipHeat+lost
        impulsArbeit=impulsArbeit+arbe
        heat=slipHeat+j*ONE/4+feder
        netto=schneide(v-V0,impulsArbeit-j*ONE/4-feder)
        # Vollständige Endbilanz einschliesslich aller unveränderten Rotoren.
        Ealt=energy(mit(c,a).P);Er=sq(a)/2
        schneide(v+Ealt+Er+Q0+heat,num(64))
        schneide(netto,-p*a-sq(a)-heat)
        schneide(impulsArbeit,mu0*a+slope*sq(a)/2)
        schneide(total(x for n,x in mit(c,a).P.items()if n.startswith('u'))-a,ZERO)
        schneide(total(x for n,x in c.P.items()if n.startswith('t')),ZERO)
        alleLuecken.extend([l1,l3,pl['abstand']]);alleV.extend([b1,b2,b3,v])
        la=span(alleLuecken);vb=span(alleV)
        assert la.a>0 and vb.a>B
        rec=dict(I=a,Neu=inc,Rest=p+a,Empfaenger=-a,Anteil=a/(-p),V=v,Q=heat,Zeit=zeit,
                 Netto=netto,DeltaV=dv,Feder=feder,Schalt=j*ONE/4,Reibung=slipHeat,
                 Rotorenergie=Er,Altenergie=Ealt,Abgabe=-p*a-sq(a)/2,Arbeit=impulsArbeit,
                 Dosis=dose,Schlupf=lastDelta,muVor=z[0]['mu'],muNach=post['mu'],
                 VBand=vb,Zeitband=la,Restzeit=gap-zeit,Schwelle=gap/zeit,
                 FeldVor=z[0]['Feld'],FeldNach=post['Feld'])
        results.append(skalare(rec))
        z=nxt
    return dict(Lip24=-(-lip//10**48),Steigung=slope.pack(24),Grenze=lim.pack(24),N=N,Perioden=results)
def rechne(args):
    tag,m,el,c,doc=args
    name=alt.gruppe(tag+'/'+m,el)
    x0,y,j=c.frei()
    Q0=total(read(v['C'])for v in doc['Reihe'])/16
    V0=64-Q0-energy(c.P)
    ref=QUELLE[name]
    schneide(V0,vonpaar(ref['Vorrat']))
    assert ref['zulaessig']==(y['abstand'].a>0)
    valid=ref['zulaessig']
    row=dict(zulaessig=valid,start=skalare(dict(P=c.P['u10'],V=V0,Q=Q0,Abstand=y['abstand'],t=y['t'],w=y['w'],U=y['U'])))
    if valid:
        for f in [1,4]:
            for n in (16,64,256):
                res=lauf(c,f,x0,y,V0,Q0,ref,n)
                if all(t['Restzeit'][0]>0 or t['Restzeit'][1]<0 for t in res['Perioden']):break
            row[str(f)]=res
    else:
        assert y['abstand'].b<0
    return name,row
QUELLE=json.loads((ALT/'daten/Bereiche.json').read_bytes())
def run(jobs):
    assert hashlib.sha256((BASIS/'Plan.json').read_bytes()).hexdigest()==(BASIS/'Versuchsvorgabe.sha256').read_text().split()[0]
    with ProcessPoolExecutor(max_workers=jobs)as pool:
        data=dict(pool.map(rechne,alt.start(),chunksize=3))
    assert len(data)==280 and set(data)==set(QUELLE)
    f=BASIS/'daten/Perioden.json'
    raw=(json.dumps(data,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    if '--generate' in sys.argv:f.write_bytes(raw)
    else:assert raw==f.read_bytes()
    print('PASS 280 Bereiche · beide Faktoren · je zwei gekoppelte Perioden mit Wärme, Reserve und Laufzeit')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run(int(sys.argv[1]))

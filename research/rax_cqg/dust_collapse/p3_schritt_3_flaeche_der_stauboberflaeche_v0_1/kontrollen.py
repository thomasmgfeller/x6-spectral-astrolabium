"""Erzeuger, Zeitbudget und gezielte Gegenkontrollen im sphärischen Referenzmodell."""
from decimal import ROUND_FLOOR
from intervall import I,iv
from auslese import lesen

T_STAR=5*iv(5).sqrt()/6
PROFILE={'ideal':('0','0','0'),'standard':('0.0001','0.000001',str(1/4096)),
         'fein':('0.000001','0.00000001',str(1/65536))}
STATIONEN={'fern':(16,32),'nah':('10.03125','10.0625')}


def radius(m,t,r0):
    v=iv(r0)*iv(r0).sqrt()-iv('1.5')*(2*m).sqrt()*t
    assert v.lo>0
    return (v.log()*2/3).exp()


def strecke(r,s,m):
    return s-r+2*m*((s-2*m)/(r-2*m)).log()


def intervallprofil(data,name):
    rel,absz,tick=map(iv,PROFILE[name])
    out={}
    for k,v in data.items():
        eps=(v*rel).hi if k in ('a1_quad','a2_quad') else absz.hi if k=='z_quad' else tick.hi
        out[k]=v+I(eps.copy_negate(),eps)
    return out


def signale(m,r,s,R):
    f1=1-2*m/r;f2=1-2*m/s
    assert R.lo>2*m.hi and R.hi<r.lo<s.lo
    g=iv('1.4')
    return {'a1_quad':(g*m)**2/(r**4*f1),'a2_quad':(g*m)**2/(s**4*f2),
            'z_quad':f1/f2,'Basis':f1.sqrt()*strecke(r,s,m),
            'Echo1':f1.sqrt()*strecke(R,r,m),'Echo2':f2.sqrt()*strecke(R,s,m)}


def zeitbudget(m,r,s,R,t):
    r0=iv(10)
    # Eingehende Nullzeit am bewegten Rand, relativ zur Anfangsschale.
    def prim(u):return 4*m*(u**3/3-u**2/2+u-(1+u).log())
    fortschritt=prim((r0/(2*m)).sqrt())-prim((R/(2*m)).sqrt())
    # Unabhängiger Einschluss durch die Endwerte des monotonen Integranden.
    assert (I((t/(1+(2*m/R).sqrt())).lo,(t/(1+(2*m/r0).sqrt())).hi)).umfasst(fortschritt)
    hin1=fortschritt-strecke(r0,r,m)
    d12=strecke(r,s,m)
    hin2=hin1-d12
    rate=(iv(1)/16)/(1-2*m/r).sqrt()
    # Innerer Sender nach Rückkehr des zweiten Basispulses. Äusserer nach Erhalt seiner Bestätigung.
    fertig=2*d12+rate
    puffer=hin2-(fertig+d12)
    assert (hin1-fertig).lo>=puffer.lo
    flag=lambda x:'JA' if x.lo>=0 else 'NEIN' if x.hi<0 else 'OFFEN'
    return dict(Startzeit_Code_innen=hin1.bericht(),Startzeit_Code_aussen=hin2.bericht(),
                ab_Start_beide_Strahlen_moeglich=flag(hin2),nach_lokal_bestaetigter_Eichung=flag(puffer),
                Zeitreserve=puffer.bericht())


def band(interval,truth,lo,hi):
    lower,upper=iv(lo)*truth,iv(hi)*truth
    if interval.lo>=lower.hi and interval.hi<=upper.lo:return 'PASS'
    if interval.hi<lower.lo or interval.lo>upper.hi:return 'FAIL'
    return 'HOLD'


def rechteckregel(a,b,m):
    # Der radiale Nullintegrand s/(s−2M) fällt. Linke und rechte Summen
    # schliessen beide reale Lichtwege unabhängig von der Logarithmusformel ein.
    n=256; h=(b-a)/n
    values=[]
    for i in range(n+1):
        s=a+i*h
        values.append(s/(s-2*m))
    lower=h*sum(values[1:],iv(0));upper=h*sum(values[:-1],iv(0))
    bounds=I(lower.lo,upper.hi)
    assert bounds.umfasst(strecke(a,b,m))
    return bounds


def einzeluhr(data,profile,referenzradius):
    # Dauer eines unabhängigen empfangenen Referenzpulsabstandes auf EINEM Raster.
    # Der gesendete innere Eigenzeitabstand ist exakt bekannt.
    tick=iv(PROFILE[profile][2]);periode=iv(1)/16
    abstand=periode/data['z_quad'].sqrt()
    index=abstand/tick+iv('0.5')
    n=index.lo.to_integral_value(rounding=ROUND_FLOOR)
    assert n==index.hi.to_integral_value(rounding=ROUND_FLOOR)
    delta=tick*iv((n-iv('0.5').lo,n+iv('0.5').hi))
    ersetzt=intervallprofil(data,profile)
    ersetzt['z_quad']=(periode/delta)**2
    v=lesen(ersetzt)
    return dict(Takte=int(n),Z=ersetzt['z_quad'].bericht(),Status=v['Status'],
                R=v['R'].bericht() if v['Status']=='INTERVALL' else None,
                Radiusband=band(v['R'],referenzradius,'0.95','1.05') if v['Status']=='INTERVALL' else 'HOLD')


def run():
    out={}
    for name,(a,b) in STATIONEN.items():
        r,s=map(iv,(a,b))
        for m0 in ('0.25','1','4'):
            m=iv(m0)
            for frac,t in [('halb',T_STAR/2),('stern',T_STAR)]:
                R=radius(m,t,10);A=4*R**2;data=signale(m,r,s,R)
                for a0,b0 in ((r,s),(R,r),(R,s)):rechteckregel(a0,b0,m)
                tmp={}
                for profile in PROFILE:
                    raw=intervallprofil(data,profile)
                    wire={k:x.bericht(34) for k,x in raw.items()}
                    inputs={k:iv(v) for k,v in wire.items()}
                    v=lesen(inputs)
                    if v['Status']=='INTERVALL':
                        assert v['R'].umfasst(R) and v['A_durch_pi'].umfasst(A) and v['M'].umfasst(m)
                        v=dict(Status=v['Status'],R=v['R'].bericht(),A_durch_pi=v['A_durch_pi'].bericht(),
                               M=v['M'].bericht(),Radiusband=band(v['R'],R,'0.95','1.05'),
                               Flaechenband=band(v['A_durch_pi'],A,'0.9025','1.1025'))
                    tmp[profile]={'Messung':wire,'Auslese':v}
                out[f'{name}/{m0}/{frac}']=dict(Zeit=zeitbudget(m,r,s,R,t),Profile=tmp,R_wahr=R.bericht(),
                                                  Flaeche_durch_pi_wahr=A.bericht(),
                       Frequenz_aus_einfachem_Takt={p:einzeluhr(data,p,R) for p in ('standard','fein')})
    # Überprüfung der Ereigniszuordnung: falsches zweites Echo mit unverträglicher Zeit.
    m,r,s=map(iv,(1,16,32));R=radius(m,T_STAR,10)
    signal=signale(m,r,s,R)
    falsch=intervallprofil(signal,'standard')
    falsch['Echo2']+=1
    assert lesen(falsch)['Status']=='ECHOS_UNVEREINBAR'
    small=radius(m,T_STAR,8)
    er=(R-small)/(R+small)
    ea=(R**2-small**2)/(R**2+small**2)
    # Im zweiten Modell bewegt sich der Testspiegel auf derselben äusseren Geodäte.
    def spiegel_meldung(r_ball,r_mirror):
        assert r_ball.hi<r_mirror.lo or r_ball==r_mirror
        return signale(m,r,s,r_mirror)
    assert spiegel_meldung(R,R)==spiegel_meldung(small,R)
    return out,dict(Signal_beider_Welten_gleich=True,R_klein=small.bericht(),R_gross=R.bericht(),
                    Flaechen_durch_pi=[(4*small**2).bericht(),(4*R**2).bericht()],
                    minimax_R=er.bericht(),minimax_A=ea.bericht(),
                    falsches_Echo=lesen(falsch)['Status'])

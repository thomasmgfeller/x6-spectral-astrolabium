"""X6-QGC-04. Vier-Schritt-Referenz, deterministische Modellprüfung ohne Geräte."""
import argparse
import cmath
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path
from math import pi, sin, cos, asin, sqrt, log, exp, radians, hypot, atan2

ROOT=Path(__file__).resolve().parent
Q=ROOT/'quelle'
B='research/rax_cqg/dust_collapse/'
F2=B+'x6_qgc_02_v0_1/pruefung/q02_stabil/'
F3=B+'x6_qgc_03_v0_1/pruefung/'
REFS={
 'phase.py':(F2,'ff323a75bf5136c1ab22ee6471c0cb2eab44252d718780b4d02fc4932085dcf6'),
 'Pruefplan.json':(F3,'a3a8a54d06cc0c0cb0b6e490652fe81d1e05b9b6b0ca77fd24b0e5741ed82223'),
 'Zeuge.txt':(F3,'192809d5b0c9c03585722dadebf15781413a339c9f0608f7a9b69869806f6aab'),
 'spektral.py':(F3+'q03_spektrum/','f1a6125df049871a0f0d0d562098ac9b38032dc81709d1f65d7f64f05c5a1fcd'),
 'quellen/spektrum.py':(F3+'q03_spektrum/','1fd2d47fff78b5622ce6cd8e35f008d9cc730052098b313d58e865e606dfa57f'),
 'quellen/original/design_inputs.json':(F3+'q03_spektrum/','2f4a42b850cf74887d11ec7226f7afd3eb3c974b3d2b22fcc9c0a9fbd7314928'),
 'quellen/original/LICENSE':(F3+'q03_spektrum/','cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'),
 'quellen/original/NOTICE':(F3+'q03_spektrum/','1699e29d2ca9ce0518f79446a7714fa41c2b8ce66451729eafe9657c589e760d')}
# Zahlen für Sensitivität, keine zertifizierten Istwerte.
PILOTS,N,ALPHA=100_000,10**9,.0005
GROUPS,NREF,AREF=9216,10**10,.00025
RMIN=.90
STEP,SWEEP,DETECTOR=1e-4,5e-5,5e-5
E_P=sqrt(2*log(4*PILOTS/ALPHA)/N)
U_P=asin(sqrt(2)*E_P/RMIN)
E_R=sqrt(2*log(8*GROUPS/AREF)/NREF)
U_R=asin(sqrt(2)*(E_R+STEP+SWEEP+DETECTOR)/RMIN)
EDGE,COMPARE,CHANGE,SWITCH=.001,.00025,.00020,.00025
V=.020
ERROR=1e-4      # relative spektrale Stabilität, zusätzlicher Betrag
WEIGHT=.00005
def need(flag,label):
    if not flag:raise ValueError(label)
def reference(d,s):
    need(type(s)is int and s in (-1,1),'branch')
    need(len(d)==4 and all(type(x)in (float,int) and abs(x)<=1 for x in d),'ports')
    z=complex(d[0]-d[2],d[3]-d[1])*s/2
    need(RMIN<=abs(z)<=1+sqrt(2)*(E_R+STEP+SWEEP+DETECTOR),'contrast')
    return cmath.phase(z)
def power(h,v):
    # Physische Leistungsdifferenz zweier linearer Analysen, inklusive Normalisierung.
    plus,minus=abs(h+v)**2,abs(h-v)**2
    need(plus+minus>0,'dark')
    return (plus-minus)/(plus+minus)
def steps(h,v):
    return [power(h*cmath.exp(1j*k*pi/2),v) for k in range(4)]
def proof(P):
    count=0
    for j,s in itertools.product(range(72),(-1,1)):
        t=radians(5*j)
        h,v=s*cmath.exp(1j*t),.83
        for mask in range(16):
            # Alle Extremwerte des abgeleiteten normierten Totalfehlers je Schritt.
            e=E_R+STEP+SWEEP+DETECTOR
            obs=[x+(e if mask>>k&1 else -e) for k,x in enumerate(steps(h,v))]
            need(abs(P.wrap(reference(obs,s)-t))<=U_R,'reference envelope')
            count+=1
        # Winkelkonvention der früheren Pilotkanäle unabhängig testen.
        need(abs(P.wrap(reference(steps(h,v),s)-P.angle(P.sample(t,s),s)))<2e-8,'sign')
    for bad in [steps(1,0),steps(0,1),[1,-1,-1,1],[0,0,0],[float('nan')]*4]:
        try:reference(bad,1)
        except ValueError:pass
        else:raise ArithmeticError('bad vector accepted')
    # Verdeckte Konjugation von Regelung und Pilot. Der externe Schritt bleibt positiv.
    t=pi/2
    p=P.sample(-t)
    fake=P.Pilot(p.da,tuple(reversed(p.lr)))
    need(abs(P.angle(fake,1)-t)<1e-9,'conjugate')
    ext=reference(steps(cmath.exp(-1j*t),1),1)
    need(abs(abs(P.wrap(ext-t))-pi)<1e-12,'blind challenge')
    need(abs(reference(steps(cmath.exp(-1j*t),1)[::-1],1)-t)>1,'order')
    reversed_steps=[power(cmath.exp(-1j*(t+k*pi/2)),1) for k in range(4)]
    need(abs(P.wrap(reference(reversed_steps,1)-t))<1e-12,'shared sign ambiguity')
    return count
def worst(t,v):
    need(v>=0 and t>0,'scope')
    return EDGE+COMPARE+CHANGE+SWITCH+2*U_P+U_R+v*t
def coverage(P):
    settings={(P.PROFILE[j],1) for j in range(len(P.PROFILE))}
    settings.update((P.PROFILE[j],-1) for j in P.MIX)
    need(len(P.PROFILE)==15 and len(settings)==11,'settings')
    need(settings=={(i,v) for i in (0,45,90,135,180) for v in (-1,1)}|{(270,1)},'phase profile')
    spectral=len(settings)*2*3*129
    spatial=len(settings)*2*(9+2)
    checks=GROUPS-spectral-spatial
    need((spectral,spatial,checks)==(8514,242,460),'calibration allocation')
    print('Q02 | %d Kombinationen | %d spektral + %d raeumlich + %d Blind-/Nullgruppen = %d'%(len(settings),spectral,spatial,checks,GROUPS))
def budget(P,plan):
    need(abs(P.TIME-.0506)<1e-14 and P.BLOCKS==1500 and P.MEASUREMENTS==6,'timing')
    limit=plan['precision_scenario']['residual_scalar_phase_mrad']*.001
    x=worst(P.TIME,V)
    reserve=limit-x
    need(0<reserve<.00124 and worst(P.TIME,.1)>limit,'phase')
    print('Q02 | %.6f mrad, davon Drift %.6f mrad'%(1000*P.worst(P.SPEED),1000*P.SPEED*P.TIME))
    print('Annahmen Pilot %d x %d je Quadratur | extern %d x 4 x %d'%(PILOTS,N,GROUPS,NREF))
    print('Pilot eps %.10f | Winkel %.9f mrad zweimal | extern eps %.10f | Winkel %.9f mrad'%(E_P,1000*U_P,E_R,1000*U_R))
    print('100 Mikrorad bei 810 nm = %.6f pm optischer Weg'%(810e3*STEP/(2*pi)))
    print('Rand %.3f | Vergleich %.3f | Aenderung %.3f | Schaltung %.3f | Drift %.3f mrad'%tuple(1000*a for a in (EDGE,COMPARE,CHANGE,SWITCH,P.TIME*V)))
    print('Summe ohne Modenwechsel %.9f mrad | Reserve %.9f mrad | mit 1 mrad %.9f mrad'%(1e3*x,1e3*reserve,1e3*x+1))
    print('Driftgrenze bei 1 mrad Modenwechsel %.9f rad/s | ohne %.9f rad/s'%((reserve-.001)/P.TIME+V,reserve/P.TIME+V))
    print('Bei 0.1 rad/s und 1 mrad Modenwechsel | Signalfenster maximal %.6f ms'%(2000*((reserve-.001+P.TIME*V)/.1-.0056)))
    # Keine Phasensteuerung auf Einwegmessungen. Das Kontingent enthält nur offene Einstellungen.
    joint=plan['joint_test']
    mean=plan['planning_only']['mean_eligible_per_second']*.09
    fail=0.
    for m,k,l in zip('OHV',(153,123,123),joint['l'],strict=True):
        lam=k*mean
        n=joint['n']*l
        need(lam>n,'capacity')
        fail+=8*exp(-lam+n+n*log(lam/n))
    nwin=(8*P.BLOCKS+8*153)*P.MEASUREMENTS
    need(nwin+GROUPS<PILOTS,'pilot cap')
    print('Pilotplanung | offene Fenster maximal %d + %d Vergleichsablesungen | Unterbelegung 24 Zellen < %.3g'%(nwin,GROUPS,math.nextafter(fail,math.inf)*1.001))
    print('Unsichtbarer Puls bei 90 ms | Scheitel 10 mrad | maximale Steigung %.7f rad/s | Endwerte 0'%(pi*.010/.090))
def spectrum(S):
    s=S.Spectrum()
    cal=2*sin(U_R)+ERROR
    target=sin(.003)
    print('Q03 3 nm | tau=0.05 ps, beta=0.005 ps² | genaue Modellabweichung %.9f | Grenzwert %.9f'%(abs(1-s.transfer(.05,.005)),target))
    print('Punkte F | Aussenmasse | M | Sehne | Interpolation | E_max | Ziel')
    for F,k in [(1.,32),(1.5,64),(1.5,128)]:
        r,m,c,i,e=S.finite_check(s,.05,.005,F,k,cal=cal,weight_error=WEIGHT)
        need((e<target)==(k==128),'resolution')
        print('%d %.1f | %.10f | %.10f | %.10f | %.10f | %.10f | %s'%(k+1,F,r,m,c,i,e,'ja' if e<target else 'offen'))
    # Vorzeichen-/Achsenverwechslung, unsichtbar auf den externen Kardinalpunkten.
    a=.01
    need(all(abs(sin(2*k*pi/2))<1e-12 for k in range(4)) and a*sin(2*pi/4)>.005,'between')
    print('Verzerrung phi + 0.010 sin(2 phi) | vier Kardinalpunkte identisch, bei 45 Grad 10 mrad Fehler')
    print('PASS | Nur mathematisches Szenario. Physischer Nachweis ausstehend.')
def run(repo=None):
    for n,(prefix,h) in REFS.items():
        need(hashlib.sha256((Q/n).read_bytes()).hexdigest()==h,n)
        if repo:need((repo/prefix/n).read_bytes()==(Q/n).read_bytes(),'repo '+n)
    sys.path.insert(0,str(Q))
    import phase as P
    import spektral as S
    plan=json.loads((Q/'Pruefplan.json').read_bytes())
    need(plan['hardware']=='NOT_RUN' and plan['joint_test']['eligible']==2808000,'plan')
    need('0.951769' in (Q/'Zeuge.txt').read_text(encoding='utf-8'),'target')
    print('X6-QGC-04 | Referenz | DESIGN_ONLY | Hardware NOT_RUN | NOT_READY | P3 HOLD')
    print('Q02 Jones %d | Vier-Schritt-Ecken %d | 5 ungueltige Eingaben gestoppt'%(P.algebra(),proof(P)))
    print('Umkehr der internen Phasenrichtung | eigenstaendig 0 mrad | extern pi | gemeinsame Umkehr unsichtbar')
    coverage(P)
    budget(P,plan)
    spectrum(S)
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--repo',type=Path)
    run(a.parse_args().repo)

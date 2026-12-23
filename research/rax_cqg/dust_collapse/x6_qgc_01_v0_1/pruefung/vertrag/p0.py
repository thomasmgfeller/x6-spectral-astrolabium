"""Independent amplitude compiler and toy click model, no instrument control."""
from math import pi,sqrt,isclose
from cmath import exp
from fractions import Fraction
from pathlib import Path
import json,sys,hashlib
ROOT=Path(__file__).resolve().parent

def optical(a,b,t):
    if not abs(abs(a)**2+abs(b)**2-1)<1.e-12:raise ValueError('Norm')
    x=b*exp(1j*t)
    return [abs((a+x)/sqrt(2))**2,abs((a-x)/sqrt(2))**2]

def clicks(prob,eta,dark):
    # exactly one incident photon per eligible trial, exclusive signal click
    # independent noise bits in the two output windows
    if any(not 0<=x<=1 for x in (*prob,*eta,*dark)) or abs(sum(prob)-1)>1.e-12:
        raise ValueError('Probability')
    a,b=[p*q for p,q in zip(prob,eta)]
    if a+b>1+1.e-12:raise ValueError('Probability')
    z=max(0.,1-a-b);x,y=dark
    return [z*(1-x)*(1-y), (a+z*x)*(1-y), (b+z*y)*(1-x), a*y+b*x+z*x*y]

def config():
    return {'id':'X6-QGC-MTP-P0.audit1','evidence':'analytic_reference',
      'source':'reconstruction from five rounded target pairs, not unique',
      'basis':['path0','path1'],'input':['1/sqrt(2)','1/sqrt(2)'],
      'negative_control':'I/2','analyzer':'H diag(1, exp(i*phi))',
      'observable':'Z with 0 = +1','calibration':None,'hardware':'NOT_READY',
      'trial_set':[{'id':f'P0-{k+1:02}','phi_pi':str(Fraction(k,4)),
        'p0_ideal':p,'p1_ideal':1-p,'p0_mixed':.5} for k,p in
          enumerate([1.,(2+sqrt(2))/4,.5,(2-sqrt(2))/4,0.])]}
def test():
    c=config()
    ref=json.loads((ROOT.parent/'optik/Optik.json').read_text())
    def real(a):
        x,y=map(Fraction,a)
        return float(x)+float(y)*sqrt(2)
    plus=1/sqrt(2)
    for ix,entry in enumerate(c['trial_set']):
        p,q=optical(plus,plus,float(Fraction(entry['phi_pi']))*pi)
        assert abs(entry['p0_ideal']-p)+abs(entry['p1_ideal']-q)<1e-14
        assert abs(real(ref['phase_tests'][ix]['plus_p0'])-p)<1e-14
    for k in range(-180,181):
        t=k*pi/83;p,q=optical(plus,plus,t)
        assert max(abs(p+q-1),abs(p-optical(plus,plus,t+2*pi)[0]),
                   abs(p-optical(plus,plus,-t)[0]),abs(q-optical(plus,plus,t+pi)[0]))<4e-15
        for f in (0,.1,.5,.77,1):
            for theta in (0,-pi/2,pi/3):
                a=sqrt(f);b=sqrt(1-f)*exp(1j*theta)
                u,v=optical(a,b,t)
                assert abs(u-.5-(a*b*exp(1j*t)).real)<2.e-15
                for eta,dark in [((1,1),(0,0)),((.2,.7),(.01,.03)),((0,0),(0,0))]:
                    y=clicks((u,v),eta,dark)
                    assert abs(sum(y)-1)<2e-14 and min(y)>=0
        assert abs(sum(optical(a,b,t)[0] for a,b in [(1,0),(0,1)])-1)<2e-15
    z=clicks((.5,.5),(.2,.8),(0,0))
    assert abs(z[1]/(z[1]+z[2])-.2)<1.e-15 and z[0]==.5
    print('PASS P0 | 5 Referenzen, 361 Phasen, 15 reine Präparationen, je 3 synthetische Klickmodelle.')
    print('Gegenprobe | p0=0.5, eta=(0.2,0.8) ergibt 0.2 unter den Einzelklicks.')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne -O starten')
    if '--json' in sys.argv:print(json.dumps(config(),indent=2))
    else:
        assert json.loads((ROOT/'P0.json').read_text())==config()
        test()

"""X6-QGC-03. Reines Szenario für die spektrale Restphase hinter FC_A+."""
import cmath
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
QUELLEN = ROOT / 'quellen'
P = json.loads((QUELLEN / 'original/design_inputs.json').read_bytes())
C = 299.792458      # µm/ps
TWOPI = 2*math.pi
K = 4*math.log(2)
EPS = math.sin(.003)
LAMBDA = P['lambda_d_um']
S0 = P['bandpass_fwhm_nm']

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def ng(lam, coeff):
    # Ableitung der im Projektszenario verwendeten beiden Dispersionskurven.
    a,b,c,d,e = coeff
    z = lam*lam
    n = math.sqrt(a+b/(z-c)+d/(z-e))
    return n + z/n*(b/(z-c)**2+d/(z-e)**2)

DG = (ng(LAMBDA,(4.59423,.06206,.04763,110.80672,86.12171))
      -ng(LAMBDA,(3.45018,.04341,.04597,16.98825,39.43799)))

def sinc2(x):
    return 1. if x == 0 else (math.sin(math.pi*x)/(math.pi*x))**2

class Spectrum:
    """Gaussverteilung der Summen- und Differenzfrequenz, gewichtet mit sinc²."""
    def __init__(self, width=S0, offset=0., g=P['pump_group_excess_scenario'], n=384, bound=9.):
        self.P=C*.001*P['pump_fwhm_nm']/P['lambda_p_um']**2
        self.W=C*.001*width/LAMBDA**2
        self.D=-C*.001*offset/LAMBDA**2               # Versatz des B-Filters in THz
        self.a=P['crystal_length_um']*g/C
        self.b=P['crystal_length_um']*DG/C
        W,D,a,b=self.W,self.D,self.a,self.b
        U=1/(2*K*(1/self.P**2+.5/W**2))
        V=W**2/(4*K)
        u0=K*U*D/W**2
        v0=-D/2
        self.raw=(U,V,u0,v0)
        # w=a*u+b*v und f=u/2+v. Exakte Bedingung f|w vor der sinc²-Gewichtung.
        muw=a*u0+b*v0
        muf=u0/2+v0
        varw=a*a*U+b*b*V
        cov=a*U/2+b*V
        self.var=U*V*(a-b/2)**2/varw
        A=math.sqrt(varw)
        step=2*bound/n
        # Positive Mittelpunktsumme auf der standardisierten w-Achse.
        weights=[]
        centers=[]
        for j in range(n):
            t=(j+.5)*step-bound
            weights.append(math.exp(-.5*t*t)*sinc2(muw+A*t))
            centers.append(muf+cov/A*t)
        s=math.fsum(weights)
        self.nodes=tuple((x,w/s) for x,w in zip(centers,weights))
        self.mean=math.fsum(x*w for x,w in self.nodes)
        self.second=self.var+math.fsum(x*x*w for x,w in self.nodes)
        # Aktive spektrale Masse beider Filter. Gemeinsame Spitzenwerte fallen im Verhältnis weg.
        shift=.5*(u0*u0/U+v0*v0/V)-K*(D/W)**2
        self.flux=math.exp(shift)*math.sqrt(2*math.pi*U*V)*step*s

    def transfer(self,tau=0.,beta=0.):
        # Zeit in ps, Gruppenlaufzeitdispersion in ps². x ist Frequenz in THz.
        p=TWOPI*tau
        q=TWOPI**2*beta
        var=self.var
        z=1-1j*q*var
        return sum(w*cmath.exp(1j*x*(p+.5*q*x) - .5*var*(p+q*x)**2/z)
                   for x,w in self.nodes) / cmath.sqrt(z)

    def envelope(self,tau=0.,beta=0.):
        return abs(TWOPI*tau*self.mean)+.5*TWOPI**2*self.second*(tau*tau+abs(beta))

    def threshold(self,quadratic=False,visibility=False):
        def excess(v):
            c=self.transfer(0.,v) if quadratic else self.transfer(v,0.)
            return .99-abs(c) if visibility else abs(1-c)-EPS
        lo,hi=0.,.001
        while excess(hi)<0:
            hi*=2
            check(hi<=16,'threshold')
        for unused in range(40):
            mid=(lo+hi)/2
            if excess(mid)<0:lo=mid
            else: hi=mid
        return hi

    def weights(self,F,k):
        # Exakte Integrale linearer Hutfunktionen unter jeder bedingten Normaldichte.
        sd=math.sqrt(self.var)
        def piece(x,w):
            t=(x-w)/sd
            return .5*math.erf(t/math.sqrt(2)),math.exp(-t*t/2)/math.sqrt(2*math.pi)
        h=2*F/k
        out=[0.]*(k+1)
        for mu,p in self.nodes:
            left,dleft=piece(-F,mu)
            for j in range(k):
                x=-F+j*h
                right,dright=piece(x+h,mu)
                mass=right-left
                slope=((mu-x)*mass+sd*(dleft-dright))/h
                out[j]+=p*(mass-slope)
                out[j+1]+=p*slope
                left,dleft=right,dright
        tail=math.fsum(.5*p*(math.erfc((F-mu)/(sd*math.sqrt(2)))+
                                    math.erfc((F+mu)/(sd*math.sqrt(2)))) for mu,p in self.nodes)
        check(abs(sum(out)+tail-1)<2e-13 and min(out)>=0,'weights')
        return out,tail

def grid(s,tau,beta,n=320):
    # Unabhängige 2D-Mittelpunktsumme in u und v. Kein bedingtes Frequenzmodell.
    # Eingrenzung auf ±5 FWHM je Koordinate mit dem jeweiligen Eingangsparameter.
    du,dv=10*s.P/n,10*s.W/n
    us=[du*(j+.5-n/2) for j in range(n)]
    vs=[dv*(j+.5-n/2) for j in range(n)]
    power=[]
    vector=[]
    for u in us:
        y=complex()
        z=0.
        for v in vs:
            A=u/2+v
            B=u/2-v
            X=math.pi*(s.a*u+s.b*v)
            I=math.exp(-K*((u/s.P)**2+(A/s.W)**2+((B-s.D)/s.W)**2))
            I*= (math.sin(X)/X)**2 if X else 1.
            z+=I
            y+=I*cmath.exp(2j*math.pi*A*(tau+math.pi*A*beta))
        vector.append(y)
        power.append(z)
    return sum(vector)/sum(power),sum(power)*du*dv

def finite_check(s,tau,beta,F,k,cal=.0002,weight_error=.00005):
    # Beispiel eines spektralen Zertifikats. Keine Behauptung, dass seine
    # Eingangsschranken experimentell eingehalten würden.
    h=2*F/k
    P=TWOPI*tau
    Q=TWOPI**2*beta
    K2=math.hypot(Q,(abs(P)+abs(Q)*F)**2)
    a,rho=s.weights(F,k)
    modes=[cmath.exp(1j*(P*f+.5*Q*f*f)) for f in (-F+j*h for j in range(k+1))]
    chord=abs(sum(w*(m-1) for w,m in zip(a,modes)))
    interpolation=K2*h*h/8
    # Für reelle Hardware würden K2, rho, cal und weight_error vorab
    # unabhängige obere Schranken erfordern. Die Szenariowerte sind ideal.
    simple=chord+interpolation+2*rho
    check(abs(1-s.transfer(tau,beta))<=simple+1e-12,'interpolation bound')
    return rho,K2,chord,interpolation,simple+cal+2*weight_error

def proof():
    import runpy
    old=QUELLEN/'spektrum.py'
    check(hashlib.sha256(old.read_bytes()).hexdigest() ==
          '1fd2d47fff78b5622ce6cd8e35f008d9cc730052098b313d58e865e606dfa57f','Quelle 1')
    check(hashlib.sha256((QUELLEN/'original/design_inputs.json').read_bytes()).hexdigest() ==
          '2f4a42b850cf74887d11ec7226f7afd3eb3c974b3d2b22fcc9c0a9fbd7314928','Quelle 2')
    check(P['origin']=='DESIGN_SCENARIOS_ONLY' and P['hardware_gates']['spectral_phase']=='NOT_MEASURED','status')
    # Die Referenz wird nur für den Nulltest ohne quadratische Phase geladen.
    legacy=runpy.run_path(str(old),run_name='legacy_linear')
    errs=[]
    for g in (0,.1,.2):
        spec=Spectrum(g=g)
        for t in [0,.05,.25,.5,1,2]:
            errs.append(abs(spec.transfer(t)-legacy['gamma'](t,g,2048)))
    check(max(errs)<2e-10,'linear')
    print('Vergleich mit früherem linearen Modell | %d Punkte | max < 2e-10'%len(errs))
    baseline=Spectrum()
    # Filtervergleich über beide Achsen und beide Verzerrungsarten.
    tests=[(3,0,0,0),(3,0,.09,.008),(3,0,0,1/math.pi),(3,1,.05,.005),
           (1,0,.2,.01),(.5,0,0,.02)]
    for n in [160,320]:
        errs=[]
        for w,shift,t,b in tests:
            spec=Spectrum(w,shift)
            z,y=grid(spec,t,b,n)
            errs.extend((abs(z-spec.transfer(t,b)),abs(y/spec.flux-1)))
        check(max(errs)<1e-10,('2D',n,max(errs)))
        print('2D-Gitter %d × %d | %d Szenarien | max(abs(ΔΓ), relativer Massenfehler) < 1e-10'%(n,n,len(tests)))
    for n in [48,96,192,384]:
        coarse=Spectrum(n=n)
        resp=coarse.transfer(0,1/math.pi)
        print('Konditionierung n=%3d | Γ(0,1/π) = %.10f %+.10fi'%(n,resp.real,resp.imag))
    for w in [3,2,1,.5]:
        a=Spectrum(w,n=192,bound=9.)
        b=Spectrum(w,n=384,bound=10.)
        for x in [False,True]:
            for y in [False,True]:
                check(abs(a.threshold(x,y)-b.threshold(x,y))<1e-9,'threshold convergence')
    print('16 Schwellen | (192, ±9σ) gegen (384, ±10σ) | Änderung < 1e-9 in ps bzw. ps²')
    for k in [8,16,32,64]:
        old=finite_check(Spectrum(n=384),.05,.005,1,k)
        new=finite_check(Spectrum(n=768,bound=10.),.05,.005,1,k)
        check(max(abs(x-y) for x,y in zip(old,new))<1e-10,'hat weights')
    print('Vier Prüfraster | n=384 und 768 | Aussenmassen und obere Sehnengrenzen | Änderung < 1e-10')
    for shift in [-1,0,1]:
        s=Spectrum(offset=shift)
        for t in [-.25,-.05,0,.05,.25]:
            for b in [-.1,-.005,0,.005,.1]:
                z=s.transfer(t,b)
                check(abs(z)<=1+1e-11 and abs(z-1)<=s.envelope(t,b)+1e-11,'bound')
                check(abs(z.conjugate()-s.transfer(-t,-b))<1e-11,'conjugate')
    print('75 Tests für Betrag, gemeinsame Schranke und Phasenumkehr bestanden.')
    for f in [-1,0,1]:
        check(abs(cmath.exp(2j*math.pi*f*f)-1)<1e-12,'phase wrap')
    check(abs(cmath.exp(2j*math.pi*(1/math.sqrt(2))**2)+1)<1e-12,'counterexample')
    check(abs(baseline.transfer(.09,0)-1)<EPS and abs(baseline.transfer(0,.008)-1)<EPS
          and abs(baseline.transfer(.09,.008)-1)>EPS,'joint')
    check(abs(baseline.transfer(0,.01))>.9999 and cmath.phase(baseline.transfer(0,.01))>.003,'contrast')
    check(finite_check(baseline,.05,.005,1,16)[-1]>EPS and
          finite_check(baseline,.05,.005,1,32)[-1]<EPS,'spectral test')

def main():
    ref=Spectrum()
    print('X6-QGC-03 | Frequenzabhängige Restphase | DESIGN_ONLY | Hardware NOT_RUN')
    print('P %.8f THz | W %.8f THz | Δng %.8f | g %.2f'%(ref.P,ref.W,DG,P['pump_group_excess_scenario']))
    print('E = |1−Γ| | Beispielgrenze sin(0,003) = %.10f | Zeiten ps, Dispersion ps²'%EPS)
    print('Beide Filter [nm] | relative spektrale Paarmasse | E[f²] THz² | τ bei E | β bei E | τ bei V=0.99 | β bei V=0.99')
    for width in [3,2,1,.5]:
        s=Spectrum(width)
        print('%3.1f  %.8f  %.9f  %.8f  %.8f  %.8f  %.8f'%(width,s.flux/ref.flux,s.second,s.threshold(),s.threshold(True),s.threshold(False,True),s.threshold(True,True)))
    print('Hinreichend im symmetrischen 3-nm-Modell | τ²+|β| ≤ %.9f ps² (abgerundet)'%(math.floor(1e9*EPS/ref.envelope(0,1))*1e-9))
    print('τ | β | Re Γ | Im Γ | |Γ| | arg Γ [mrad] | max Δp [Prozentpunkte] | E-Schranke')
    for t,b in [(.05,.005),(.08,.005),(.09,0),(0,.008),(.09,.008),(.25,0),(0,.01),(0,.1),(0,1/math.pi)]:
        z=ref.transfer(t,b)
        print('%.3f  %.8f  %.8f  %+.8f  %.8f  %+.5f  %.6f  %.8f'%
              (t,b,z.real,z.imag if abs(z.imag)>1e-14 else 0.,abs(z),
               1000*cmath.phase(z) if abs(z.imag)>1e-14 else 0.,50*abs(1-z),ref.envelope(t,b)))
    print('Nur Filter B verschoben [nm] | Paarmasse relativ | E[f] THz | E[f²] THz² | τ bei E | arg Γ(0.05,0) [mrad]')
    for shift in [0,.1,1,-1]:
        s=Spectrum(offset=shift)
        a=1000*cmath.phase(s.transfer(.05))
        print('%+.1f  %.8f  %+.8f  %.9f  %.8f  %+.6f'%(shift,s.flux/ref.flux,s.mean,s.second,s.threshold(),a if abs(a)>1e-12 else 0.))
    print('Synthetische Spektralprobe | τ=0.05, β=0.005 | ±1 THz | Kalibrierung 0.0002, Gewichtsfehler ℓ1 0.00005')
    print('Punkte | Aussenmasse | Krümmung [THz⁻²] | geschätzte Sehne im Band | Interpolationsbudget | obere E-Schranke')
    for k in [8,16,32,64]:
        print('%2d  %.10f  %.8f  %.9f  %.9f  %.9f'%((k+1,)+finite_check(ref,.05,.005,1,k)))
    print('Gegenbeispiel β=1/π ps² | −1, 0, +1 THz alle phasengleich | ±1/√2 THz gegenphasig')
    proof()

if __name__=='__main__':
    main()

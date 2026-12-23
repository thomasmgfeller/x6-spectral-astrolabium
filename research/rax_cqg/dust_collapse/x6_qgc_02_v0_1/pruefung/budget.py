"""X6-QGC-02. Optical design sensitivities. Millimetres except where named."""
from math import *
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json
R=Path(__file__).resolve().parent
def load(s):return json.loads((R/s).read_text())
def mod(n):
    spec=spec_from_file_location(n,R/'original'/(n+'.py'))
    m=module_from_spec(spec);spec.loader.exec_module(m)
    return m
p=load('original/original/design_inputs.json')
lab=load('original/BOM_und_RFQ_Daten.json')
spec=mod('spektrum')
plan=mod('planung')
def check(b,msg):
    if not b:raise ValueError(msg)
def near(x,y,t=1e-10):check(abs(x-y)<t,(x,y))
def gauss():
    ids={x['id']:x for x in lab['bom']}
    check('8 mm' in ids['COUP-A+']['requirement'] and ids['COUP-A+']['status']=='HOLD','f')
    lam=p['lambda_d_um']/1000
    f=8.;rf=p['fiber_mfd_um']/2000
    z=pi*rf**2/lam
    Z=f*f/z
    def lens(q):return 1/(1/q-1/f)
    def out(L,i,o):
        return lens(lens(i+1j*z)+L)+o
    def eta(q):
        return 4*z*q.imag/abs(q+1j*z)**2
    def delta(L):
        b=L/2-f
        return 2*b*z*z/(f*f+sqrt(f**4-4*b*b*z*z))
    def beam(q):return sqrt(-lam/(pi*(1/q).imag))
    print('GAUSSIAN SCENARIO | circular single mode, two thin lenses and air only')
    print('zf_mm %.8f Z_mm %.4f (w0_mm %.7f)'%(z,Z,beam(1j*Z)))
    for L in [572.5,580.,610.,617.5]:
        d=delta(L)
        eff=eta(out(L,f,f))
        near(eff,1/(1+((L-2*f)/(2*Z))**2))
        near(out(L,f+d,f+d),1j*z)
        print('L %.1f | f/f coupling %.7f | equal offset um %.7f | eta matched %.7f'%(L,eff,1000*d,eta(out(L,f+d,f+d))))
    dist=delta(613.75)
    for L in [610.,617.5]:
        print('L %.1f | shared compromise %.7f um | eta %.8f'%(L,dist*1000,eta(out(L,f+dist,f+dist))))
    w=beam(lens(f+1j*z)+192.5)
    print('mask | nominal paraxial radius at 192.5 mm %.6f mm'%w)
    for dx in [0.,.10,.25,.50]:
        print('mask offset %.2f mm | larger tail %.9g'%(dx,.5*erfc(sqrt(2)*(2.-dx)/w)))
    w=beam(lens(f+1j*z)+617.5)
    print('maximum downstream radius %.7f mm | 3w aperture 2/3 beams %.6f / %.6f mm'%(w,4+6*w,8+6*w))
    print('99 percent field overlap, independently matched phasefront | envelope translation %.5f um | tilt %.6f mrad'%(w*sqrt(-2*log(.99))*1000,lam*sqrt(-2*log(.99))/(pi*w)*1000))
    print('99 percent field overlap, parallel displaced full modes %.5f um'%(beam(1j*Z)*sqrt(-2*log(.99))*1000))
    print('isolated lateral fibre mismatch 95 percent power %.6f um'%(rf*sqrt(-log(.95))*1000))
    # Equality of the centre frequencies is insufficient for broadband coherence.
    for delay in (0.,.25,1.):
        print('differential delay ps %.2f | spectral gamma %.7f'%(delay,spec.gamma(delay)))
def four(s0,s1,b0,b1):
    check(all(0<=x<=1 for x in (s0,s1,b0,b1)) and s0+s1<=1+1e-14,'probabilities')
    t=1-s0-s1
    out=(t*(1-b0)*(1-b1),(s0+t*b0)*(1-b1),(s1+t*b1)*(1-b0),s0*b1+s1*b0+t*b0*b1)
    near(sum(out),1)
    return out
def forecast():
    old=load('original/original/design_result.json')['coincidence_budget']['matched']['true_pairs_per_s_lower_scenario']
    partner=p['per_channel_singles_per_s_scenario'][3]
    q=old/2/partner
    b=-expm1(-p['per_channel_singles_per_s_scenario'][0]*p['full_window_ps']*1e-12)
    print('SENSITIVITY ONLY | q=%.8f, b=%.10f | no measured rates'%(q,b))
    N=round(100*.09*partner)
    check(N==90000,'scenario')
    for T in [1.,.5,.2,.1,.05,.02]:
        # Combined throughput and contrast are separate free design coordinates.
        V=.95
        a=four(q*T*(1+V)/2,q*T*(1-V)/2,b,b)
        rev=four(q*T*(1-V)/2,q*T*(1+V)/2,b,b)
        near((a[1]-a[2]-rev[1]+rev[2])/2,(1-b)*q*T*V)
        k,h=[round(N*x) for x in a[1:3]]
        lo,hi=plan.witness((k,h,N),(h,k,N))
        print('T %.2f | dB %.4f | signal pairs/s %.4f | ideal expected bright/dim %.3f %.3f | N %d | illustrative W %.8f | interval %.8f %.8f'%(T,-10*log10(T),old*T/2,N*a[1],N*a[2],N,(k-h)/N,lo,hi))
    # An independently supplied example of per-part loss ceilings. No actual part has been qualified.
    print('group throughput dB budget to retain T>=.20: %.5f'%(-10*log10(.20)))
    for r in [1,.5,.2]:
        for db in [0.,.05,.1]:
            # r = transmitted fraction after fibre-polarisation selection; seven waveplates
            u=r*.98*10**(-7*db/10)
            print('r %.1f plate dB %.2f + illustrative tap 2%% | all other factors needed >= %.7f'%(r,db,.2/u))
    for i in [0,1,2]:
        for j in [0,.2,1]:
            for k in [0,.5,1]:
                a=four(i/4,(2-i)/4,j,k)
                near(a[1]+a[3],i/4+(1-i/4)*j)
                near(a[2]+a[3],(2-i)/4+(1-(2-i)/4)*k)
if __name__=='__main__':
    gauss();forecast()

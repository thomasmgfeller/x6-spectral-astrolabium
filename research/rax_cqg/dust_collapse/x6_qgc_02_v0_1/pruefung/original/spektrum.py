"""Single-arm walk-off in the matched, centred v0.2 design scenario only."""
from pathlib import Path
import math, json, sys, importlib.util
from functools import lru_cache
root=Path(__file__).resolve().parent
p=json.loads((root/'original/design_inputs.json').read_text())
c=299.792458
def ng(x,coeff):
    a,b,d,e,f=coeff
    y=x*x
    n=math.sqrt(a+b/(y-d)+e/(y-f))
    return n+y/n*(b/(y-d)**2+e/(y-f)**2)
l=p['lambda_d_um']
dg=ng(l,(4.59423,.06206,.04763,110.80672,86.12171))-ng(l,(3.45018,.04341,.04597,16.98825,39.43799))
P=c*p['pump_fwhm_nm']/1000/p['lambda_p_um']**2
W=c*p['bandpass_fwhm_nm']/1000/l**2
u2=1/(8*math.log(2)*(P**-2+.5*W**-2))
v2=W**2/(16*math.log(2))
def integral(t,g,n):
    a=p['crystal_length_um']/c*g
    b=p['crystal_length_um']/c*dg
    def term(k):
        s=k/n
        return (2+2*(k%2))*(1-abs(s))*math.exp(-2*math.pi**2*(u2*(t/2+a*s)**2+v2*(t+b*s)**2))
    return math.fsum(term(k) for k in range(-n+1,n))/(3*n)
@lru_cache(None)
def normal(g,n):return integral(0,g,n)
def gamma(t,g=.1,n=1024):return integral(t,g,n)/normal(g,n)
def crossing(level,g,n):
    lo,hi=0.,5.
    if not gamma(lo,g,n)>level>gamma(hi,g,n):raise ValueError('interval')
    for _ in range(45):
        mid=(lo+hi)/2
        if gamma(mid,g,n)>level:lo=mid
        else:hi=mid
    return hi
def report():
    print('DESIGN_SCENARIOS_ONLY | X6-QGC-01 | added signal-arm delay, matched spectra')
    print('pump_THz=%.8f filter_THz=%.8f dg=%.8f'%(P,W,dg))
    print('g | gamma | delay_ps | vacuum_group_OPD_um')
    bound=0.
    for g in [0,.1,.2]:
        for level in [.99,.95,.90]:
            t=crossing(level,g,1024)
            bound=max(bound,abs(t-crossing(level,g,512)))
            if abs(gamma(-t,g)-level)>1e-10:raise ValueError('symmetry')
            print('%.2f | %.2f | %.7f | %.5f'%(g,level,t,c*t))
    print('max mesh change ps %.2e'%bound)
    if bound>2.e-8:raise ValueError('mesh')
    for t in [0,.25,1.,2.]:print('t_ps=%.2f | gamma=%.8f'%(t,gamma(t)))
    print('Gaussian RMS OPD (nm), 1 percent visibility penalty %.5f'%(l*1000/(2*math.pi)*math.sqrt(-2*math.log(.99))))
    print('Static OPD (nm), at most one percentage point in p0 %.5f'%(l*1000/math.pi*math.asin(.01)))
def compare():
    import numpy,scipy
    spec=importlib.util.spec_from_file_location('model',root/'original/model.py')
    orig=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(orig)
    print('NumPy',numpy.__version__,'SciPy',scipy.__version__)
    print('grid | g | t_ps | gamma_reference | gamma_2d_real | abs_diff')
    for size in [1201,1601]:
        err=[]
        for g in [.0,.1,.2]:
            for t in [0,.25,1.,2.,crossing(.95,g,1024)]:
                z=orig.spectral(p,delay_ps=t,common_delay_ps=t/2,group_excess=g,grid=size)
                val=gamma(t,g)
                err.append(abs(complex(z['gamma_re'],z['gamma_im'])-val))
                print('%d | %.1f | %.7f | %.10f | %.10f | %.2e'%(size,g,t,val,z['gamma_re'],err[-1]))
        if max(err)>1.e-8:raise ArithmeticError(max(err))
        print('PASS | maximum absolute error %.2e'%max(err))
if __name__=='__main__':
    if '--original' in sys.argv:compare()
    else:report()

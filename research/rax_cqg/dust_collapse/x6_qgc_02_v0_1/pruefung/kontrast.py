"""Paired sign test for TWO signed checks. Power by finite sums, synthetic only."""
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from budget import four,p,load,near,check
from math import comb,fsum
def binom(n,u):
    if u==0: return [1.]+[0.]*n
    if u==1: return [0.]*n+[1.]
    k=int((n+1)*u)
    weights=[0.]*(n+1);weights[k]=1.
    for j in range(k,0,-1):weights[j-1]=weights[j]*j/(n-j+1)*(1-u)/u
    for j in range(k,n):weights[j+1]=weights[j]*(n-j)/(j+1)*u/(1-u)
    return [x/fsum_ for fsum_ in [fsum(weights)] for x in weights]
def threshold(m):
    # One-sided P<=.002 exactly. Unattainable means m+1.
    n=0
    for h in range(m,-1,-1):
        n+=comb(m,h)
        if 500*n>2**m:return h+1
    raise ArithmeticError()
def pblock(n,g,r):
    # Difference of the two oriented signal counts with mirror-symmetric distributions.
    if g+r==0:return 0.,1.
    K=binom(2*n,g+r)
    pos=[];tie=[]
    for k,t in enumerate(K):
        if not t:continue
        terms=binom(k,g/(g+r))
        pos.append(t*fsum(terms[k//2+1:]))
        if k%2==0:tie.append(t*terms[k//2])
    return fsum(pos),fsum(tie)
def power(m,h,t):
    if t>=1:return 0.
    non=binom(m,1-t)
    return fsum(w*fsum(binom(k,min(h/(1-t),1.))[threshold(k):]) for k,w in enumerate(non))
def poisson(mean,g,r):
    # Two settings with independent Poisson partners. No minimum count selection.
    if not g+r:return 0.,1.
    mu=2*mean*(g+r)
    check(mu<129 and (math.e*mu/129)**129<1e-70,'Poisson tail')
    pm=math.exp(-mu)
    pos=[];tie=[]
    for k in range(129):
        b=binom(k,g/(g+r))
        pos.append(pm*fsum(b[k//2+1:]))
        if k%2==0:tie.append(pm*b[k//2])
        pm*=mu/(k+1)
    return fsum(pos),fsum(tie)
def scenario(T,V=.95,n=900,model=pblock):
    q=load('original/original/design_result.json')['coincidence_budget']['matched']['true_pairs_per_s_lower_scenario']/2/10000
    b=-math.expm1(-p['per_channel_singles_per_s_scenario'][0]*p['full_window_ps']*1e-12)
    _,u,v,_=four(q*T*(1+V)/2,q*T*(1-V)/2,b,b)
    win,tie=model(n,u,v)
    return win,tie,power(100,win,tie)
def main():
    for n in [1,2,5,10]:
        for g,r in [(0,0),(.1,.2),(.7,.1),(.5,.5),(.01,.01)]:
            z={0:1.}
            for _ in range(2*n):
                z={j:g*z.get(j-1,0)+r*z.get(j+1,0)+(1-g-r)*z.get(j,0) for j in range(min(z)-1,max(z)+2)}
            w,t=pblock(n,g,r)
            near(z[0],t);near(w,fsum(v for k,v in z.items() if k>0))
    for u in [1e-6,.001,.005]:
        w,t=poisson(900,u,0.)
        near(w,1-math.exp(-1800*u));near(1-t,w)
        w,t=poisson(450,u,u)
        near(2*w+t,1)
    for n in range(101):
        h=threshold(n)
        check(500*sum(comb(n,j) for j in range(h,n+1))<=2**n,'size')
        check(500*sum(comb(n,j) for j in range(h-1,n+1))>2**n,'minimality')
    print('PASS 20 direct difference tests and 101 exact thresholds. 100 untied pairs require',threshold(100),'wins.')
    print('Design | fixed 900 B- each block, 100 randomised pairs. No measurement.')
    print('T | win | tie | power for ONE signed test | lower bound BOTH')
    for T in (0,.01,.02,.03,.05,.1,.2,.5,1.):
        w,t,r=scenario(T)
        print('%.2f | %.7f | %.7f | %.7f | %.7f'%(T,w,t,r,max(0,2*r-1)))
    print('Design | Poisson mean 900 eligible B- per 90 ms, all windows. No measurement.')
    for T in (0,.01,.02,.03,.05,.1,.2,.5,1.):
        w,t,r=scenario(T,model=poisson)
        print('%.2f | %.7f | %.7f | %.7f | %.7f'%(T,w,t,r,max(0,2*r-1)))
    for T in (0,.01,.05,.2,1):
        check(scenario(T,0.,model=poisson)[2]<=.0020000000001,'null poisson')
        check(scenario(T,0.)[2]<=.0020000000001,'null')
if __name__=='__main__':main()

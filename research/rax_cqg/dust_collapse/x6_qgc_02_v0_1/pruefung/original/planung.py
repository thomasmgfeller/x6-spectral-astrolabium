"""Conservative intervals under fixed-n independent, identical herald trials in each setting."""
from pathlib import Path
import math,json
from fractions import Fraction
root=Path(__file__).resolve().parent
def interval(k,n,alpha=.01,m=12):
    if type(k)!=int or type(n)!=int or not (0<=k<=n and n>0 and 0<alpha<1 and m>0):
        raise ValueError('counts')
    x=k/n
    z=math.log(2*m/alpha)/n
    def div(p):
        return (x*math.log(x/p) if k else 0)+((1-x)*math.log((1-x)/(1-p)) if k<n else 0)
    def bound(lower):
        inside=x
        outside=0. if lower else 1.
        for _ in range(58):
            mid=(inside+outside)/2
            if mid in (inside,outside):break
            if div(mid)>z:outside=mid
            else:inside=mid
        return max(0.,outside-1.e-14) if lower else min(1.,outside+1.e-14)
    return (bound(True) if k else 0.,bound(False) if k<n else 1.)
def score(only0,only1,n):
    if only0+only1>n:raise ValueError('total')
    l0,h0=interval(only0,n)
    l1,h1=interval(only1,n)
    return l0-h1,h0-l1
def witness(first,second):
    a,b=score(*first)
    c,d=score(*second)
    return (a-d)*.5,(b-c)*.5
def test():
    for n in (1,8,20,40):
        table=[interval(k,n) for k in range(n+1)]
        for p in range(101):
            missed=sum(math.comb(n,k)*p**k*(100-p)**(n-k) for k,(lo,hi) in enumerate(table) if not lo<=p/100<=hi)
            if Fraction(missed,100**n)>Fraction(1,1200):raise ArithmeticError('coverage')
    if abs(interval(0,10000)[1]-(1-(.01/24)**.0001))>1e-12:raise ArithmeticError('zero')
    for mask in [(0,0,0),(-1,2,10),(8,4,10)]:
        try:score(*mask)
        except ValueError:pass
        else:raise ArithmeticError('invalid')
    print('PASS | 404 individual coverage checks using exact binomial weights. No observed data.')
    p=json.loads((root/'original/design_inputs.json').read_text())
    orig=json.loads((root/'original/design_result.json').read_text())
    rate=orig['coincidence_budget']['matched']['true_pairs_per_s_lower_scenario']
    B=p['per_channel_singles_per_s_scenario'][3]
    print('Legacy conditional scenario | %.6f pair/s | %.6f per B- if one half and no extra loss, B-=%d/s'%(rate,rate/2/B,B))
    print('Synthetic KL 99 percent family | 12 marginals for 3 contrast intervals')
    print('N per setting | bright | dark | W | lower | upper')
    for n in [10000,100000,1000000]:
        for bright,dark in [(60,0),(30,0),(12,1),(30,30),(0,0)]:
            x=bright*n//10000
            y=dark*n//10000
            l,u=witness((x,y,n),(y,x,n))
            est=(x-y)/n
            if not l<=est<=u:raise ArithmeticError('estimate')
            print('%7d | %4d | %4d | %.5f | %.7f | %.7f'%(n,x,y,est,l,u))
if __name__=='__main__':test()

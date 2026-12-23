"""X6-QGC-03. Independent four-cell check using Decimal, no external code or data."""
from decimal import Decimal as D, getcontext, ROUND_CEILING
from itertools import product

getcontext().prec = 70
N = 27000
BET = D('.4')
TILT = D('.7')
PENALTY = D('0.000006')
Q = D('121.11982504336015') / 20000
H0,H1 = D('-.00002').exp(),D('-.00004').exp()
TARGET = D(500).ln()
MAX_MISS = D('.05')
M = 4  # four settings per sign per mask


def check(p):
    if not p:
        raise ArithmeticError('cross-check failed')


def cells(zero,one):
    # Inclusion-exclusion with the two probabilities of no click.
    no0 = H0*(1-zero)
    no1 = H1*(1-one)
    both_silent = H0*H1*(1-zero-one)
    p = (both_silent,no1-both_silent,no0-both_silent,1-no0-no1+both_silent)
    check(all(0<x<1 for x in p) and abs(sum(p)-1)<D('1e-65'))
    return p


def build():
    for mask,sign in product('OHV',[1,-1]):
        times = 5 if mask=='O' else 4
        # Unnormalised ideal signal masses per prepared input, before Q and T.
        # For H,V the unblocked half survives entirely, the other at .01.
        # Each surviving component has independent flip probability .03.
        a,b = {'O':(D('.025'),D('.975')),
               'H':(D('.48515'),D('.01985')),
               'V':(D('.01985'),D('.48515'))}[mask]
        if sign<0:
            a,b = b,a
        p0,p1 = cells(0,0),cells(Q*a,Q*b/2)
        k = D('1.5') if mask=='O' else D(0)
        d = D(sign if mask=='H' else -sign)
        # Score derived on each of the four click patterns (00,10,01,11).
        scores = [(u-v)*d-(u+v)*k for u,v in ((0,0),(1,0),(0,1),(1,1))]
        factors = [1+BET*y/times for y in scores]
        check(min(factors)>0)
        logs = [x.ln() for x in factors]
        tilt = [x**(-TILT) for x in factors]
        yield times,p0,p1,scores,logs,tilt


DATA = list(build())


def dot(x,y):
    return sum(i*j for i,j in zip(x,y,strict=True))


def tilted(T):
    # Log of E(E^(-t)) for a single base replicate (8 x (5+4+4)).
    return 8*BET*TILT*PENALTY + M*sum(l*(dot(p,t)*(1-T)+dot(q,t)*T).ln()
            for l,p,q,_,_,t in DATA)


def mean(T):
    score = -PENALTY
    elog = synthetic = -8*BET*PENALTY
    for l,p,q,u,logs,_ in DATA:
        law = [x*(1-T)+y*T for x,y in zip(p,q,strict=True)]
        counts = [round(x*l*N) for x in law[1:]]
        counts.insert(0,l*N-sum(counts))
        score += dot(law,u)/2
        elog += M*l*dot(law,logs)
        synthetic += M*dot(counts,logs)/N
    return score, N*elog, N*synthetic


def bracket(target):
    low,high = D(0),D(1)
    def above(x):
        return tilted(x)<=target
    check(above(high) and not above(low))
    for _ in range(150):
        half = (low+high)/2
        if above(half):
            high = half
        else:
            low = half
    check(above(high) and not above(low) and high-low<D('1e-44'))
    return (low+high)/2


def report():
    print('X6-QGC-03 | Dezimalprobe | Modellrechnung | Hardware NOT_RUN')
    s,e,z = mean(D('.2'))
    print('W x 1e6, mittleres log E, gerundeter Kontrollfall log E')
    print(f'{s*10**6:.12f} {e:.12f} {z:.12f}')
    m = tilted(D('.2'))
    required = TILT*TARGET - MAX_MISS.ln()
    n = int((-required/m).to_integral_value(rounding=ROUND_CEILING))
    def failure_upper(k):
        return (TILT*TARGET+k*m).exp()
    check(failure_upper(n-1)>MAX_MISS>=failure_upper(n))
    print(f'log M je Replikat {m:.15f}')
    print(f'n_min {n} | n {N} | B- {8*13*N} | Sekunden bei 10000/s {8*13*N/10000:.1f}')
    for j in [n-1,n,N]:
        print(f'n {j} | obere Schranke {failure_upper(j):.14f}')
    check(f'{s*10**6:.5f}'=='249.72882' and f'{z:.6f}'=='15.154812')
    check(f'{failure_upper(N):.8f}'=='0.04327852')
    # All laws affine in T. The tilted log moment is concave with negative slope at 0.
    slope = M*sum(l*(dot(q,t)/dot(p,t)-1) for l,p,q,_,_,t in DATA)
    check(slope<0)
    print(f'Anfangssteigung log M {slope:.15f}')
    s0,e0,_ = mean(D(0))
    s1,e1,_ = mean(D(1))
    roots = (-s0/(s1-s0),-e0/(e1-e0),bracket(0),(TARGET-e0)/(e1-e0),bracket(-required/N))
    print('T0 bei unverändertem Plan und T1/T0=0.5')
    for name,x in zip(('W=0','Mittel log E=0','log M=0','Mittel log E=log 500',
                       'obere Schranke=0.05'),roots,strict=True):
        check(0<x<1)
        print(f'{name} | {x:.15f}')


if __name__=='__main__':
    report()

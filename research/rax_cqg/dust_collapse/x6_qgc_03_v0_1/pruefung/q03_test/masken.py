"""X6-QGC-03. Nur Entwurf. Keine Mess- oder Zufallsdaten, keine Geräte."""
from pathlib import Path
from math import comb, exp, expm1, fsum, e
from itertools import product
from fractions import Fraction
from functools import lru_cache
import hashlib, json, sys

PAIRS, EXTENDED, MEAN, DEN, BAD = 100, 200, 900, 500, 2
Q = 121.11982504336015/2/10000
B = (-expm1(-2e-5), -expm1(-4e-5))
def check(ok, reason):
    if not ok:
        raise ValueError(reason)

def close(a,b):
    check(abs(a-b)<2e-12, (a,b))

def four(s0,s1,b=B):
    """Ein Signal höchstens, unabhängige Hintergrundklicks. Doppel bleiben sichtbar."""
    x,y=b
    check(all(0<=v<=1 for v in (s0,s1,x,y)) and s0+s1<=1,'probabilities')
    u=1-s0-s1
    f=(u*(1-x)*(1-y), (s0+u*x)*(1-y), (s1+u*y)*(1-x), s0*y+s1*x+u*x*y)
    close(fsum(f),1.)
    close(f[1]+f[3],x+s0*(1-x))
    close(f[2]+f[3],y+s1*(1-y))
    return f

def split(h,v,T,ratio=.5,rho=.01,err=.03,b=B):
    """h,v sind die offenen Intensitätsanteile 0/1 vor endlicher Sperrdämpfung."""
    check((h,v) in ((0,0),(1,0),(0,1),(1,1)),'mask')
    check(all(0<=x<=1 for x in (T,T*ratio,rho,err)),'transmission')
    h,v=h+(1-h)*rho,v+(1-v)*rho
    a,d=h*(1-err)+v*err,v*(1-err)+h*err
    return four(Q*T*a/2,Q*T*ratio*d/2,b)

def marg(counts,j):
    return counts[1+j]+counts[3]

@lru_cache(None)
def tail(n,w):
    if w<=0:return Fraction(1)
    return Fraction(sum(comb(n,k) for k in range(w,n+1)),1<<n)

@lru_cache(None)
def critical(n):
    # 1/DEN pro einseitigem Porttest. n+1 bedeutet unerreichbar.
    num=0
    for h in range(n,-1,-1):
        num+=comb(n,h)
        if num*DEN>1<<n:
            return h+1
    raise ArithmeticError()

def decision(rows,bad=BAD,pairs=PAIRS):
    """Tabellen je Paar geordnet H,V. Randomisierung extern belegen."""
    check(pairs in (PAIRS,EXTENDED) and len(rows)==pairs and type(bad) is int and 0<=bad<=pairs,'size')
    check(all(len(pair)==2 and all(len(x)==4 and all(type(y) is int and y>=0
              for y in x) for x in pair) for pair in rows),'counts')
    scores=[]
    for j in (0,1):
        diffs=[(1-2*j)*(marg(h,j)-marg(v,j)) for h,v in rows]
        w=sum(x>0 for x in diffs)
        n=sum(x!=0 for x in diffs)
        scores.append((w,n,tail(n,w-bad)))
    total=[tuple(sum(pair[k][i] for pair in rows) for i in range(4)) for k in (0,1)]
    check(all(sum(x)>0 for x in total),'no eligible B- in an arm')
    return total,scores,max(y[2] for y in scores)<=Fraction(1,DEN)

def pois(mu):
    check(0<=mu<=8 and (e*mu/96)**96<1e-58,'Poisson tail')
    v=[exp(-mu)]
    for k in range(1,96):
        v.append(v[-1]*mu/k)
    return v

def signs(a,b):
    # Je Port zwei unabhängige Fenster. Beide Verteilungsschwänze zusammen < 2e-58.
    x,y=pois(a),pois(b)
    win=fsum(t*fsum(y[:j]) for j,t in enumerate(x))
    tie=fsum(r*s for r,s in zip(x,y))
    return win,tie

def bin(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k)

def power(a,b,bad,pairs):
    # Endliche Summen. Kein Unabhängigkeitsansatz zwischen den zwei Ports.
    win,tie=signs(a,b)
    if tie>=1:return 0.
    p=min(1.,win/(1-tie))
    return min(1.,fsum(bin(pairs,n,1-tie)*fsum(bin(n,k,p)
                    for k in range(critical(n)+bad,n+1)) for n in range(pairs+1)))

def planning(T,bad=BAD,pairs=PAIRS,**kw):
    h,v=[split(*arm,T,**kw) for arm in [(1,0),(0,1)]]
    res=[]
    for j in (0,1):
        high,low=(h,v) if j==0 else (v,h)
        res.append(power(MEAN*marg(high,j),MEAN*marg(low,j),bad,pairs))
    return (*res,max(0.,fsum(res)-1.))

def checks():
    for n in range(EXTENDED+1):
        k=critical(n)
        check(tail(n,k)<=Fraction(1,DEN)<tail(n,k-1),'threshold')
        for w in range(n+1):
            # Maximal ein Vorzeichen ersetzt. Iteration liefert die c-Paar-Grenze.
            for dm,dw in [(0,-1),(0,1),(1,0),(1,1),(-1,0),(-1,-1)]:
                if 0<=w+dw<=n+dm<=EXTENDED:
                    check(tail(n+dm,w+dw)<=tail(n,w-1),'tamper bound')
    for ph,pv,qh,qv in product(range(5),repeat=4):
        if ph<=pv and qh<=qv:
            check((ph-qv)+(qh-pv)<=0,'monotone')
    zero=(0.,0.)
    for h,v in product(range(2),repeat=2):
        f=split(h,v,1.,ratio=1.,rho=0.,err=0.,b=zero)
        close(marg(f,0)/Q,h/2);close(marg(f,1)/Q,v/2)
    for mu in (0,.018,.6,6):
        w,t=signs(mu,mu)
        close(2*w+t,1)
        close(signs(mu,0)[0],-expm1(-mu))
    for T in (0,.02,.2,1):
        for kw in [dict(rho=1.),dict(err=.5)]:
            check(max(planning(T,bad=0,**kw))<=1/DEN+1e-12,'null size')
    # Ungeteilter Strahl im X-Analysator. Beide Ausgänge folgen demselben Skalar.
    # Der Kontrast nur0 minus nur1 kann sich dennoch deutlich verschieben.
    def single(a):
        return four(.5*Q*a,.25*Q*a)
    for a,c in product([0,.01,.2,.5,1.],repeat=2):
        h,v=single(a),single(c)
        d=[marg(h,j)-marg(v,j) for j in (0,1)]
        check(d[0]*d[1]>=0,'scalar null')
    h,v=single(1),single(0)
    check(h[1]-h[2]-v[1]+v[2]>.001,'single-score failure')
    # Ein Maskensatz mit Polarisationsfilter kann beide Wege vortäuschen.
    for h,v in product((0,1),repeat=2):
        target=split(h,v,1.,ratio=1.,rho=0.,err=0.,b=zero)
        fake=four(Q*h/2,Q*v/2,zero)
        for x,y in zip(target,fake):close(x,y)
    h,v=(50,2,0,1),(49,0,2,1)
    rows=[(h,v)]*100
    check(decision(rows)[2] and sum(decision(rows)[0][0])==5300,'both directions')
    check(not decision([(h,h)]*100)[2],'ties')
    check(not decision([(v,h)]*100)[2],'reversed ports')
    check(not decision([(h,(50,0,0,0))]*100)[2],'same direction')
    check(decision([(h,v)]*67+[(v,h)]*33)[2],'robust boundary')
    check(not decision([(h,v)]*66+[(v,h)]*34)[2],'robust minus one')
    for bad in (rows[:-1],[(h,(-1,2,2,2))]*100,[(h,(0,0,0,0))]*100):
        try:decision(bad)
        except ValueError:continue
        raise ArithmeticError('invalid data')

def source(root):
    paths={'Pruefplan.json':'f33fa74e6e719d547b8b7dcde9e03a0c7ef338e18b32bd6a7885df6af6bd3d64',
           'original/original/design_result.json':'45fdf259ddd540f98899ff8fb799d06ca38c854e95812996c5fde15e0532e611',
           'original/original/design_inputs.json':'2f4a42b850cf74887d11ec7226f7afd3eb3c974b3d2b22fcc9c0a9fbd7314928'}
    for name,digest in paths.items():
        check(hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name)
    d,i,p=[json.loads((root/name).read_bytes()) for name in paths]
    check(d['mask_test']['H_only'][2]==[.5,0] and d['mask_test']['V_only'][2]==[0,.5],'X90')
    old=i['coincidence_budget']['matched']['true_pairs_per_s_lower_scenario']
    close(Q,old/2/p['per_channel_singles_per_s_scenario'][3])
    close(B[0],-expm1(-p['full_window_ps']*1e-12*p['per_channel_singles_per_s_scenario'][0]))

if __name__=='__main__':
    check(len(sys.argv) in (1,2),'CLI')
    if len(sys.argv)==2:source(Path(sys.argv[1]))
    checks()
    print('X6-QGC-03 | X90 | RECHENSTUDIE | Hardware NOT_RUN | NOT_READY | P3 HOLD')
    print('100 or 200 H/V pairs | 90 ms per window | 18 or 36 s signal | mean 900 eligible B- per window')
    print('q %.9f | b0 %.9g b1 %.9g | T1/T0 0.5 | leakage 0.01 | port flips 0.03'%(Q,*B))
    print('one-sided alpha=0.002, BOTH tests required | non-ties, wins needed c=0 and c=2')
    for n in (0,8,9,10,20,40,60,80,100,150,200):
        print('%3d  %3d  %3d'%(n,critical(n),critical(n)+BAD))
    for pairs in (PAIRS,EXTENDED):
        print('pairs=%d'%pairs)
        print('T0 | power0 c=2 | power1 c=2 | lower joint c=2 | lower joint c=0 | robust floor c=2')
        for T in (0.,.05,.1,.15,.2,.25,.3,.4,.5,1.):
            print('%.2f | %.8f | %.8f | %.8f | %.8f | %.8f'%(T,*planning(T,pairs=pairs),
                  planning(T,bad=0,pairs=pairs)[-1],planning(T,bad=2*BAD,pairs=pairs)[-1]))
    print('T0=0.2 | expected counts per 90000 B- | empty only0 only1 double')
    for label,h,v in (('both',1,1),('H_only',1,0),('V_only',0,1),('closed',0,0)):
        f=split(h,v,.2)
        print(label+' | '+' '.join('%.5f'%(MEAN*PAIRS*x) for x in f))
    print('PASS | 201 exact tail thresholds, one-pair changes, monotonicity, optical and count regressions.')
    print('A scalar attenuator may move a single score. A polarisation-selective mask can fake the switch.')

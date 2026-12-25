# SPDX-License-Identifier: Apache-2.0
"""Verify seals and all rounded predictions with rational enclosures."""
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit("Ohne -O starten")
root = Path(__file__).resolve().parent
raw = lambda key: (root/key).read_bytes()
names = ['Plan.md','reference.py','predict.py','inputs.json','forecast.json','seed.txt']
fingerprint = ''.join(sha256(raw(s)).hexdigest()+'  '+s+'\n' for s in names)
assert fingerprint.encode() == raw('Prognosesiegel.txt')
assert len(bytes.fromhex(raw('seed.txt').decode())) == 32
exe = [sys.executable,'-IBS']
for stage,file in [('early','inputs.json'),('late','targets.json')]:
    assert check_output(exe+['reference.py',stage,'seed.txt'],cwd=root) == raw(file)
assert check_output(exe+['predict.py'],cwd=root,input=raw('inputs.json')) == raw('forecast.json')
print('SHA-256, Eingaben, Prognosen und Ziele bytegenau bestätigt')
R = 10**9
A = 10**12
S = 10**32


def sq(x):
    n = isqrt((x*S*S)//1)
    a,b = Q(n,S),Q(n+1,S)
    assert 0 <= a and a*a <= x < b*b
    return a,b


def cube(x):
    a,b = 0,11*S
    m = (x*S**3)//1
    while b-a > 1:
        c = (a+b)//2
        if c**3<=m:
            a = c
        else:
            b = c
    l,h = Q(a,S),Q(b,S)
    assert 0 <= l and l**3<=x<h**3
    return l,h


def fits(ticks,scale,l,h):
    assert Q(2*ticks-1,2*scale)<l<=h<Q(2*ticks+1,2*scale)


def certify(y,m,p,a=None):
    lo,hi = y
    assert 0<lo<=hi and 0<=m[0]<=m[1]
    r,q = cube(lo**2)[0],cube(hi**2)[1]
    fits(p,R,r,q)
    if a is not None:
        fits(a,A,m[0]/q**2,m[1]/r**2)
    return r,q


def orbit(t,m,p,a=None):
    # R^(3/2) = sqrt(1000) - sqrt(9*t*t*m/2)
    low,high = sq(Q(1000))
    left,right = sq(Q(9,2)*t*t*m)
    r,q = certify((low-right,high-left),(m,m),p,a)
    assert r>2*m


early = json.loads(raw('inputs.json'))
late = json.loads(raw('targets.json'))
pred = json.loads(raw('forecast.json'))
assert len(early)==len(late)==25 and len(pred)==75
assert [i[0] for i in early]==[f'S{j:02d}' for j in range(1,26)]
assert sorted((v-150_000_000_000)//68_750_000_000 for _,v,*_ in late if v)==list(range(24))
assert sum(v==0 for _,v,*_ in late)==1
errors = {}
print('ID tau | Wegfehler (%) G P D Y | Beschleunigungsfehler (%) G P D Y')
for j,((key,x,y,z),(label,v,*targets)) in enumerate(zip(early,late,strict=True)):
    assert key==label and len(targets)==6 and x==10*R
    for k,ticks in enumerate((x,y,z)):
        orbit(Q(k,8),Q(v,A),ticks)
    for i,t in enumerate((1,4,8)):
        p,a = targets[2*i:2*i+2]
        orbit(t,Q(v,A),p,a)
        name,u,g,ga,b,ba,d,da,w,wa = pred[3*j+i]
        assert name==label and u==t
        k = 8*t
        assert g==x + k//2*(z-x) and ga==0
        assert b==(k-1)*(k-2)*x//2-k*(k-2)*y+k*(k-1)*z//2
        assert ba==64*(2*y-z-x)*1000
        md = Q(ba,A)*Q(y,R)**2
        orbit(t,md,d,da)
        l,h = sq(Q(x,R)**3)
        a0,a1 = sq(Q(z,R)**3)
        slope = max(0,l-a1),h-a0
        my = tuple(Q(32,9)*e*e for e in slope)
        yt = ((1-4*t)*h+4*t*a0,(1-4*t)*l+4*t*a1)
        certify(yt,my,w,wa)
        if not v:
            assert x==p==g==b==d==w and a==ga==ba==da==wa==0
            print(key,t,'Vakuum exakt')
            continue
        assert x>p>0 and a>0
        e = [Q(abs(L-p),x-p) for L in (g,b,d,w)]
        e += [Q(abs(L-a),a) for L in (ga,ba,da,wa)]
        errors[key,t]=e
        print(key,t,*[f'{float(100*u):.9f}' for u in e])
assert len(errors)==72
limit = Q(1,1000)
for t in (1,4,8):
    group=[x for (k,j),x in errors.items() if t==j]
    print('tau',t,'Maxima in %',*[f'{float(max(col)*100):.9f}' for col in zip(*group)])
    print('tau',t,'Anzahlen > 0.1 %',*[sum(x>limit for x in col) for col in zip(*group)])
    print('tau',t,'beide Kriterien erfüllt',*[sum(max(row[m],row[m+4])<=limit for row in group) for m in range(4)])
for i,method in enumerate('GPDY'):
    ok=sum(all(max(errors[key,t][i],errors[key,t][4+i])<=limit for t in (1,4,8))
           for key,v,*_ in late if v)
    print(method,'Fallzahl alle drei Termine und beide Kriterien',ok,'von 24')
hits=[sum(row[1]>limit for (_,tau),row in errors.items() if tau==t) for t in (1,8)]
print('Vermutung P-Weg',hits[0]==0 and hits[1]>0)
print('PASS N18 | 25 Fälle, 75 Prognosesätze, 225 Referenzanzeigen, 600 Prognoseanzeigen | klassische Kontrolle, P3 HOLD')

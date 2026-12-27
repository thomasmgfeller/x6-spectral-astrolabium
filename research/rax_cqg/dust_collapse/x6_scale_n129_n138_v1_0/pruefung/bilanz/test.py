# SPDX-License-Identifier: Apache-2.0
"""N134–137. Explorative Kopplung auf 32 Schnitten und strukturelle Tests."""
from fractions import Fraction as F
from itertools import product

def conv(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def kernels(d):
    d=d+d[-2::-1]
    b=[]
    for j in range(7):
        b.append((128*int(j==0)-sum(d[k]*b[j-k] for k in range(1,j+1)))/F(d[0]))
    c=[v/128 for v in conv(d,b)]
    c[0]-=1
    assert not any(c[:7]) and all(c[7:])
    h=[v/128 for v in conv(d,c)]
    assert c[7] and h[7] and not any(h[:7])
    # Zero-forcing law, ideal commands. Matrix columns from unit histories.
    def advance(state):
        v=list(state[:8])
        for u in state[14:]:
            v.append((128*u-sum(d[i]*v[-i] for i in range(1,9)))/F(d[0]))
        cmd=sum(d[i]*v[-i] for i in range(1,9))/F(128)
        w=(128*cmd-sum(d[i]*state[14-i] for i in range(1,9)))/F(d[0])
        return state[1:14]+[w]+state[15:]+[cmd]
    cols=[[int(i==j) for i in range(20)] for j in range(20)]
    for power in range(1,21):
        cols=[advance(col) for col in cols]
        assert any(any(col) for col in cols)==(power<20)
    return b,c,h

def link(T,bits):
    # Two fully clocked streams. Unit per occupied bit = 2^-20 E0.
    r=bits-2
    assert 2**(r-1)<2*(2**(bits-4))+1<=2**r
    sent=2*r*T
    arrived=2*r*max(0,T-3)
    flight=2*r*min(T,3)
    assert arrived+flight==sent
    return sent,arrived,flight

def run(K,a,bits,T=32):
    b,c,h=K
    z=[F(0)]*2
    line=[[F(1),0,0],[0,0,0]]
    tank=[F(0)]*2
    errors=[]
    history=[]
    work=F(0)
    events=[[],[]]
    def term(v):
        return sum(v[k]*errors[j-k] for k in range(7,min(j+1,len(v))))
    def ledger():
        network=sum(v*v for v in z+line[0]+line[1])/F(2)
        assert network+sum(tank)+2*work==F(1,2)
        assert min(tank)>=0
    for j in range(T):
        w=a*(b[j] if j<7 else 0)+term(c)
        u=a*(c[j] if j<15 else 0)+term(h)
        errors.append(round(w*2**bits)*F(1,2**bits)-w if bits else F(0))
        # At j the transmitted measurement is x[j] = w[j-4].
        if j>=4 and abs(history[j-4])>F(1,16):
            return j,'range'
        history.append(w)
        incoming=[l.pop(0) for l in line]
        for i,r in enumerate(incoming):
            line[1-i].append((3*r-4*z[i])/5)
            z[i]=(3*z[i]+4*r)/5
            if u:
                tank[i]+=F(8,25)*z[i]**2
                z[i]*=F(3,5)
        ledger()
        if abs(u)>1 or min(tank)<u*u:
            return j,'force' if abs(u)>1 else 'tank'
        tank=[v-u*u for v in tank]
        work+=u*u
        ledger()
        for k,n in enumerate((256,128)):
            # Marks per arm from spent pair energy (same absolute commands).
            prev=sum(events[k])
            events[k].append(int(n*work)-prev)
            assert 0<=work-F(sum(events[k]),n)<F(1,n)
    if a==F(1,16384) and c[7]**2>1:
        print('total_pair_work_floor_1e12',bits,int(2*work*10**12))
    return T,tuple(2*sum(l) for l in events)

for T in range(33):
    for bits in (20,24,28,32):
        link(T,bits)
print('link 20 bits, T=32, sent/arrived/flight',*link(32,20))
for label,row in zip('+-',[[-73240,-154481,80682,-8261,310600],[219720,-136431,82980,-14105,318216]]):
    K=kernels(row)
    for a in (F(1,1024),F(1,4096),F(1,16384),F(0)):
        checks=[run(K,a,n) for n in (0,20,24,28,32)]
        print(label,a,*checks)
        if label=='+' and a==F(1,16384): assert checks[1:]==[(9,'tank'),(32,(98,48)),(32,(6,2)),(32,(6,2))]
        if not a: assert checks==[(32,(0,0))]*5
        if label=='+' and a==F(1,16384):assert checks[0]==(32,(6,2))
# Shift with a one-bit incoming sample and explicit outgoing record.
for length in range(1,10):
    imgs=set()
    for x in product((0,1),repeat=length):
        for incoming in (0,1):
            y=(incoming,)+x[:-1]
            imgs.add((y,x[-1]))
            assert y[1:]+(x[-1],)==x
    assert len(imgs)==2**(length+1)
print('PASS N134–137 | separate signalling budget | physical closure NOT_RUN')

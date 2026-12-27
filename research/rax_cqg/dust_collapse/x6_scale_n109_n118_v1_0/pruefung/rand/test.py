# SPDX-License-Identifier: Apache-2.0
"""N109–111. All held times, two indistinguishability tests and device ledger."""
from fractions import Fraction as Q
from itertools import product

assert __debug__
z = Q(1062,137)
k = z/4096
C,S = Q(3,5),Q(4,5)

def graph(end):
    past,t = {},{}
    def add(v,time,*parents):
        past[v] = set(parents).union(*(past[p] for p in parents))
        t[v] = Q(time)
        assert all(t[i]<t[v] for i in past[v])
    chain = []
    for v,time in zip(['L0','L1','L2','L3','F'],[Q(-5,4),0,1,2,3]):
        add(v,time,*chain)
        chain = [v]
    for a in 'UV':
        for n in range(1,5):
            add(a+str(n),3+n,a+str(n-1) if n>1 else 'F')
    for n in range(end+1):
        for a,b in ['AB','BA']:
            parents = [a+str(n-1)] if n else ['U4','V4']
            if n>=3:
                parents.append(b+str(n-3))
            add(a+str(n),7+Q(n+1,16),*parents)
    return past,t

def solve(end,mode):
    # mode = slope at B3 times input sign
    past,t = graph(end)
    weights,loads,external = {},dict.fromkeys(t,Q(0)),{}
    for j in t:
        terms = {}
        for i in past[j]:
            m = sum(i in past[v] for v in past[j])
            if m<4:
                terms[i] = (1,-9,16,-8)[m]*(t[j]-t[i])
        D = sum((t[j]-t[i])*v for i,v in terms.items())
        contact = mode*S*C**3 if j=='B3' else Q(0)
        w = Q(1,8) if j.startswith('L') else k*(Q(137,2)+D)-contact/2048
        weights[j] = w
        assert 0<w<1
        external[j] = (19+z*D)/2-2048*(w-Q(1,8))-contact
        assert j.startswith('L') or not external[j]
        for i,v in terms.items():
            loads[i] -= w*v/k
            loads[j] += w*v/k
    assert sum(loads.values())==loads['F']==0
    assert sum(x for j,x in loads.items() if j[0] in 'LFUV')==Q(704157,512)
    return weights,loads,external

w,L,E = solve(14,0)
assert len(L)==43 and L['A14']==Q(293403,1024)
assert all(L['A'+str(j)]==L['B'+str(j)] for j in range(15))
alt = {m:solve(14,m) for m in [-1,1]}
print('site   w/k   hold/(zk)   delta_hold/z(mode=+1)   weight_hold')
for j in L:
    print(j,w[j]/k,L[j],(alt[1][1][j]-L[j])*k,E[j])
for m,(W,H,_) in alt.items():
    dw = -m*Q(27,320000)
    assert {i:W[i]-w[i] for i in w if w[i]!=W[i]}=={'B3':dw}
    assert {i:(H[i]-L[i])*k for i in L if H[i]!=L[i]}=={
        i:dw*c/16 for i,c in zip(['A0','B0','B1','B2','B3'],[-3,-48,18,-1,34])}
print('A0 switch 0/1, bit +1 | gap and half-gap (hold/z)',3*Q(27,320000)/16,3*Q(27,320000)/32)
last = []
for n in range(14,20):
    W,H,_ = solve(n,0)
    assert all(w[i]==W[i] for i in w)
    assert all(H[i]==L[i] for i in L if i[0] not in 'AB' or int(i[1:])<=10)
    last.append(H['A14'])
assert last[-2:]==[0,0]
print('A14 hold/(zk) for horizons 14..19',*last)
print('A14 minimax radius (hold/(zk))',(max(last)-min(last))/2)

# N111: test all 8 incoming and all 8 outgoing leads.
def norm(v):
    return sum(x*x for x in v)

def rot(v,m):
    q,p=v
    for _ in range(m%4):
        q,p=p,-q
    return q,p

def energy(bit,h,cs):
    blank = (Q(0),Q(0))
    flight = {(0,0,0):(Q(bit),Q(0)),(0,1,0):(Q(0),Q(1))}
    for j,a in product(range(3),[0,1]):
        flight[j,a,1] = blank
    # Values stored at arrival. Outer starting variables follow by inverse rotations.
    outer_in = [rot(v,-h*(1+2*b)) for (_,_,b),v in flight.items()]
    assert len(outer_in)==8 and sum(map(norm,outer_in))==2
    for j in range(15):
        for a in (0,1):
            u,v = (flight.pop((j,a,b)) for b in (0,1))
            c,s = cs if (j,a)==(3,1) else (C,S)
            x = tuple(c*i-s*l for i,l in zip(u,v))
            y = tuple(s*i+c*l for i,l in zip(u,v))
            assert norm(x)+norm(y)==norm(u)+norm(v)
            if (j,a)==(3,1):
                assert x[1]*y[0]-x[0]*y[1]==bit*S*C**3
            flight[j+1,a,0]=rot(x,h)
            flight[j+3,1-a,1]=rot(y,3*h)
        assert len(flight)==8 and sum(map(norm,flight.values()))==2
    assert all(j>=15 for j,_,_ in flight)
    return tuple(sum(norm(v) for (_,_,b),v in flight.items() if b==r) for r in (0,1))

points = [(C,S),(1,0),(0,1),(-1,0),(0,-1)]
for bit,h,cs in product([-1,1],[1,3],points):
    out = energy(bit,h,cs)
    assert sum(out)==2
    if (bit,h,cs)==(1,1,(C,S)):
        print('Unmodified exit, bit=+1 h=1, local and crossing',*out)
assert (max(last)-min(last))/2==Q(737953,4096)
assert (alt[1][1]['A0']-L['A0'])*k/2==Q(81,10240000)
assert sum(bool(x) for x in L.values())==28
print('PASS N109-111 | 43 sites, 28 nonzero time loads | 2 prefix tests | 300 device cuts | physical supports open')

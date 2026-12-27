# SPDX-License-Identifier: Apache-2.0
"""N109–110. Direct action evaluations, without a force stencil."""
from fractions import Fraction as Q

assert __debug__
z = Q(1062,137)
k = z/4096
h = Q(1,64)
stem = ['L0','L1','L2','L3']


def graph(end):
    t = dict(zip(stem+['F'], map(Q, [Q(-5,4),0,1,2,3])))
    edges = set(zip(stem,stem[1:]+['F']))
    for arm in 'UV':
        for i in range(1,5):
            j = arm+str(i)
            t[j] = Q(3+i)
            edges.add((arm+str(i-1) if i>1 else 'F', j))
    for side, other in [('A','B'),('B','A')]:
        for i in range(end+1):
            j = side+str(i)
            t[j] = 7 + Q(i+1,16)
            for source in ([side+str(i-1)] if i else ['U4','V4']):
                edges.add((source,j))
            if i>=3:
                edges.add((other+str(i-3),j))
    for v in t:
        edges |= {(i,j) for i in t if (i,v) in edges for j in t if (v,j) in edges}
    assert all(t[i]<t[j] for i,j in edges)
    cols = {v:{} for v in t}
    for i,j in edges:
        m = sum((i,v) in edges and (v,j) in edges for v in t)
        if m<4:
            cols[j][i] = (1,-9,16,-8)[m]
    return t,cols


def check(end, bit, include_stem=False):
    t,cols = graph(end)
    # Frozen first variation of the B3 contact (r=+1), independent of angle.
    c = bit*Q(108,625)
    js = [j for j in t if include_stem or j not in stem]

    def action(j, T, w):
        d = sum(b*(T[j]-T[i])**2 for i,b in cols[j].items())
        return 1024*(w-Q(1,8))**2 - w*(19+z*d)/2 + (w*c if j=='B3' else 0)

    w = {}
    for j in js:
        w[j] = Q(1,8)
        if j not in stem:
            slope = (action(j,t,h)-action(j,t,-h))/(2*h)
            w[j] = -slope/2048
            assert action(j,t,w[j]+h)==action(j,t,w[j]-h)
        assert 0<w[j]<1

    def total(T):
        return sum(action(j,T,w[j]) for j in js)

    def at(i,eps):
        return total({**t, i:t[i]+eps})

    R = {i:(at(i,h)-at(i,-h))/(2*h*z*k) for i in t}
    assert sum(R.values())==R['F']==0
    assert sum(R[i] for i in R if i[0] not in 'AB') == Q(-704157,512)
    if not bit:
        assert all(R['A'+str(i)]==R['B'+str(i)] for i in range(end+1))
    return R


base = check(14,0)
whole = check(14,0,True)
print('R/k | from F | with fixed stem')
for v in base:
    if v not in stem:
        assert base[v]==whole[v]
    print(v, base[v], whole[v])
assert len(base)==43 and sum(map(bool,base.values()))==28
assert base['A0']==Q(1543057,4096) and base['A14']==-Q(293403,1024)
values={}
for n in range(3,20):
    r=base if n==14 else check(n,0)
    if n>=14:
        values[n]=-r['A14']
    print(n,'A0',r['A0'],'A14',r.get('A14','-'))
mid = Q(737953,4096)
assert values[16]==2*mid and values[18]==0
assert max(abs(v-mid) for v in values.values())==mid
print('A14 hold/(zk), centre and radius',mid)
for s in [-1,1]:
    altered = check(14,s)
    diff = {v:(altered[v]-base[v])*k for v in base if altered[v]!=base[v]}
    print('contact',s,*(f'{v}:{d}' for v,d in diff.items()))
    assert diff['A0']==-s*Q(81,5120000) and len(diff)==5
print('PASS direct action | both stem conventions | open horizon | contact')

# N112. Quartic reduced action of the separate uniform arm.
eps=Q(1,256)


def negative_reduced(idx,y):
    def t(i):
        return i + eps*(i==5) + y*(i==idx)
    c = [1,-9,16,-8]
    return sum((Q(137,2)+sum(c[a-1]*(t(j)-t(j-a))**2
                 for a in range(1,5)))**2/4 for j in range(1,14))


def force(i):
    def sample(n):
        return negative_reduced(i,n*eps)
    return (sample(-2)-8*sample(-1)+8*sample(1)-sample(2))/(12*eps)


forces = [force(i) for i in range(1,10)]
assert sum(forces)==0
assert forces == [Q(v) for v in (
    '5311/4096 -3039/1024 211983/32768 -312303/16384 239012937/8388608 '
    '-319870465/16777216 108670127/16777216 -193033/65536 342047/262144').split()]
print('PASS N112 nonlinear loads', *forces)

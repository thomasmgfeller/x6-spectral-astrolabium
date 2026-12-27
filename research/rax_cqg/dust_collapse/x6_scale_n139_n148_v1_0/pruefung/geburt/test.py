# SPDX-License-Identifier: Apache-2.0
"""N144–148, exact finite examples. Input and conventions in Herleitung.md."""
from fractions import Fraction as Q

assert __debug__
z = Q(1062,137)
T = [Q(-5,4),0,1,2,3] + list(range(4,11))*2
A = [set(range(i)) for i in range(5)]
for base in (5,12):
    A.extend(set(range(5)) | set(range(base,i)) for i in range(base,base+7))
swap = [*range(5),*range(12,19),*range(5,12)]
def past(i,j):
    return set(range(5+i)) | set(range(12,12+j))
def mapped(a):
    return {swap[i] for i in a}
assert all(mapped(a)==A[swap[j]] for j,a in enumerate(A))
assert mapped(past(7,0))==past(0,7)!=past(7,0)

def evaluate(pair):
    order = A + [past(i,j) for i,j in pair]
    t = T + [11]*len(pair)
    R = [Q(0)]*len(t)
    action = 0
    for j,a in enumerate(order):
        assert all(order[i] < a and t[i]<t[j] for i in a)
        links = a.difference(*(order[i] for i in a))
        if j>=19:
            assert len(links)==2
        c = {}
        for i in a:
            m = sum(i in order[h] for h in a)
            c[i] = (1,-9,16,-8)[m] if m<4 else 0
        D = sum(v*(t[j]-t[i])**2 for i,v in c.items())
        w = Q(1,8) if j<4 else z*(Q(137,2)+D)/4096
        assert 0<w<1
        if 5<=j<19: assert w==Q(52569,561152)
        if j>=4:
            assert 2048*(w-Q(1,8))==(19+z*D)/2
        if j>=19:
            assert D==-42
        for i,v in c.items():
            f = w*v*(t[j]-t[i])
            R[i]+=f
            R[j]-=f
        action += 1024*(w-Q(1,8))**2 - w*(19+z*D)/2
    assert sum(R)==0 and all(R[j]==0 for j in (4,5,12))
    maxima = set(range(len(t))).difference(*order)
    return action, R, len(maxima)

base = evaluate(())[0]
out = []
for pair in (((7,5),(5,7)), ((6,6),(6,6))):
    assert all(mapped(past(i,j))==past(*pair[1-k]) for k,(i,j) in enumerate(pair))
    out.append(evaluate(pair))
    print('N144/146',pair,'deltaS',out[-1][0]-base,'maxima',out[-1][2])
assert out[0][0]==out[1][0] and out[0][1]!=out[1][1]
assert out[0][0]-base==Q(4128152287,153755648)
assert [v[2] for v in out]==[2,4]

# N137 source only. Solve the truncated positive-sector recurrence.
d = [-73240,-154481,80682,-8261,310600,-8261,80682,-154481,-73240]
w, paid = [], []
for j in range(32):
    s = sum(d[k]*w[j-k] for k in range(1,min(8,j)+1))
    w.append((Q(128,16384)*(j==0)-s)/d[0] if j<7 else Q(0))
    u = s/Q(128) if j>=7 else Q(0)
    paid.append(u*u)
assert sum(v>0 for v in paid)==8
assert int(2*sum(paid)*10**12)==28634156260

# Split each threshold packet into a retained share and a delayed return.
def count(unit, share):
    q = Q(1,unit)
    line, rest, bound, m = [Q(0)]*3, Q(0), Q(0), 0
    for j,x in enumerate(paid):
        rest += x + line.pop(0)
        n = rest//q
        charge = n*q
        m += n
        rest -= charge
        bound += (1-share)*charge
        line.append(share*charge)
        assert 0<=rest<q
        assert bound+rest+sum(line)==sum(paid[:j+1])
        assert m*(1-share)*q<=sum(paid[:j+1])
    assert not any(line)
    return 2*m

for share in (Q(0),Q(1,2)):
    counts = [count(unit,share) for unit in (256,128)]
    print('N145/147','return',share,'marks',*counts)
    assert counts==([12,4] if share else [6,2])

# Unit coordinate cell, centred conformal interval, external controls only.
for sign in (-1,0,1):
    def scale(t):
        return 1+sign*(t-Q(1,2))
    for k in range(33):
        a=scale(Q(k,32))
        density=1/a**4
        assert a>0 and density*a**4==1
    assert (scale(0)+scale(1))/2==1
    ratio=(scale(1)/scale(0))**3
    assert ratio==Q(27)**sign
    print('N148','slope',sign,'volume ratio',ratio)
print('PASS N144–148 | conditional examples only | physical growth NOT_RUN')

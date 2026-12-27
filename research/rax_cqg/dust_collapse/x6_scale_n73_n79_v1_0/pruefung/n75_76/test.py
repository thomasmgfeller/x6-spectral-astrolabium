# SPDX-License-Identifier: Apache-2.0
"""Count intervals from transitive predecessor sets. Exact arithmetic."""
from fractions import Fraction as F

def trial(k, m, depth=9):
    h = F(k+8,8)
    z = F(531, (k+1)*(8*(3+h)**2-109) - 19*k)
    W = (531-19*z)/4096
    times, past, weights, reactions = [], [], [], []
    def append(t, parent=None):
        t = F(t)
        old = set() if parent is None else past[parent] | {parent}
        c = {i: (1,-9,16,-8)[n] for i in old
             if (n:=sum(i in past[j] for j in old)) < 4}
        d = sum(b*(t-times[i])**2 for i,b in c.items())
        w = F(1,8) if len(times)<4 else (531+z*d)/4096
        assert 0 < w < 1
        weights.append(w)
        r = 0
        for i,b in c.items():
            p = w*b*(t-times[i])
            reactions[i] += p
            r -= p
        reactions.append(r)
        times.append(t)
        past.append(old)
        return len(times)-1
    last = None
    for t in (-h,0,1,2,3):
        last = append(t,last)
    assert reactions[4] == k*W == (k+1)*weights[4]
    tips = [last]*m
    for j in range(depth):
        for i in range(m):
            tips[i] = append(4+j,tips[i])
            assert weights[-1]==W
    assert reactions[4]==(k-m)*W
    assert not any(reactions[5:-4*m])
    assert reactions[-4*m:]==[b*W for b in (32,-16,2,1) for _ in range(m)]
    assert sum(reactions)==0 and sum(reactions[:4])==-(19*m+k-m)*W
    # The tips are an antichain; the m strands cover the order with the trunk.
    assert all(i not in past[j] for i in tips for j in tips)
    return z,W,reactions[4]

for k in range(1,33):
    z,W,r=trial(k,k)
    assert r==0 and 0<z<F(531,19)
    assert trial(k,k+1)[2]==-W
    if k>1:
        assert trial(k,k-1)[2]==W
    if k in (1,2,3,8,32):
        print(k,z,W)
assert trial(2,2)[:2]==(F(1062,137),F(52569,561152))
print('PASS N75/N76 | 32 widths | 63 adjacent counts | 9 layers')

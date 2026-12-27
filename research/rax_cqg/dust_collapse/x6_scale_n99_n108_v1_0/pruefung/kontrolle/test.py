# SPDX-License-Identifier: Apache-2.0
"""Quartic polarization without building the reaction or differentiating weights."""
from fractions import Fraction as Q

# quarter time units. U*16 = 1096 + D(4t). 8*4*256 clears energy denominators.
def energy(move):
    def col(chain):
        return (1096+sum(c*(chain[-1]-chain[-2-i])**2
                         for i,c in enumerate([1,-9,16,-8])))**2
    root=[-5,0,4,8,12+4*move.get(0,0)]
    total=col(root)
    for side in (-1,1):
        t=root[:]
        for i in range(1,10):
            t.append(12+4*(i+move.get(side*i,0)))
            total+=col(t[-5:])
    return total

def curvature(*idx):
    def p(t):
        return energy(dict.fromkeys(idx,t))
    return Q(16*(p(1)+p(-1))-p(2)-p(-2)-30*p(0),12*4*256)

def mixed(i,j):
    return (curvature(i,j)-curvature(i)-curvature(j))/2

h = [curvature(1)]+[mixed(1,i) for i in range(2,6)]
root=curvature(0)
assert [mixed(0,i) for i in range(1,5)]==h[1:]
assert not mixed(-1,1) and not mixed(0,5)
print('H00',root,'arm',*h)
# Reflection parity. Antisymmetric mode has F=0, symmetric uses both equal arms.
def band(i,j):
    return h[abs(i-j)] if abs(i-j)<5 else 0
size=33
for parity in ['even','odd']:
    m=[[2*band(i,j) for j in range(size)] for i in range(size)]
    m[0][0]=root
    if parity=='odd':
        m=[r[1:] for r in m[1:]]
    # integer fraction-free elimination. Leading determinants, counted by arm length.
    b=[[int(v) for v in r] for r in m]
    assert m==b
    prev=1
    changes=[]
    for i in range(len(b)):
        piv=b[i][i]
        assert piv
        if piv*prev<0:
            changes.append(i+int(parity=='odd'))
        for j in range(i+1,len(b)):
            for k in range(i+1,len(b)):
                b[j][k],rem=divmod(piv*b[j][k]-b[i][k]*b[j][i],prev)
                assert rem==0
        prev=piv
    print(parity,'determinant sign changes:',*changes)
    assert changes==([22] if parity=='even' else [23])
print('PASS N101 parity | n=1..32')

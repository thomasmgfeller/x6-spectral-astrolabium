# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F

H, d = F(19,3528), F(144,35)
# Three columns before child release. Multiplicity absorbed in coefficients.
arms = [[(-18,56),(32,48),(-16,32),(64,56),(-32,48)],
        [(32,56),(-16,48),(-32,56)],[(-16,56)]]
def load(r,s):
    total = 0
    for k,x in enumerate([64+d,64+d*(1+r),64+d*(1+r+s)]):
        v = [64+d,64+d*(1+r)][:k]
        links = arms[k]+[([5,-45,80][k],64)]+list(zip([1,-9],v[::-1]))
        w = (531+H*sum(c*(x-t)**2 for c,t in links))/4096
        if k == 1:
            assert 490 < w*4096 < 493 if r==0 else True
        total -= w*sum(c*(x-t) for c,t in arms[k])
    return total

# Numerator, increasing powers (r,s)
terms = {(0,0):35400450439,(1,0):249990051*32,(0,1):293506131*16,
         (2,0):-960507*256,(1,1):1401858*256,(0,2):709992*256,
         (3,0):-3078*1280,(2,1):101574*1280,(1,2):510948*256,(0,3):24624*1792}
b = {k:F(v,537824000) for k,v in terms.items()}
for r in range(4):
    for s in range(4):
        assert load(r,s)==sum(c*r**i*s**j for (i,j),c in b.items())
# Second weight polynomial at 0,1,2 certifies the upper bound on r
def second(r):
    return 531+H*sum(c*(64+d*(1+r)-t)**2 for c,t in arms[1]+[(-45,64),(1,64+d)])
u,v,w = map(second,range(3))
q = (w-2*v+u)/2
l = v-u-q
assert q<0 and l<0 and second(8)<0 and 8*8*q+8*l+u==second(8)
assert b[0,0]>F(6582,100) and b[0,1]>F(873,100)
assert b[1,0]+8*b[2,0]+64*b[3,0]>10
assert all(b[k]>0 for k in b if k not in [(2,0),(3,0)])
M2 = F(531,57)/H*F(19*354,4096)**2
assert load(F(1,10),F(1,10))**2<M2<F(683,10)**2
assert F(6582,100)+F(873,100)*F(57,200)>F(683,10)
print('P coefficients',sorted(b.items()))
print('4096 w2', q,l,u, 'at r=8',second(8))
print('Pmax squared',M2)
for r,s in [(F(1,10),F(1,10)),(F(1,4),F(1,4)),(1,1)]:
    print(r,s,'P',load(r,s))
print('PASS N63 | cubic identity | strict separation for r+s >= 57/200')

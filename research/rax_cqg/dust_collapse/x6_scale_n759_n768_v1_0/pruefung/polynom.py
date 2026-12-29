# SPDX-License-Identifier: Apache-2.0
"""Independent exact check via coefficients of the reduced action at centre values."""
from fractions import Fraction as F
from itertools import permutations, combinations
from pathlib import Path
import json

def check():
    r,q,v,l=map(F,['1.8','1.7','1.13025358156932349256429537023698','1.65467793842674027029298210556638'])
    tau=(r-9*q+32*l-16*v)/8
    # M(x,y) as polynomial, x and y displace two opposite r coordinates.
    # S constant + (-1024/L^2) M^2. Recover mixed coefficient by exact
    # tensor interpolation for degree <=4, independent of analytic differentiation.
    def mass(x,y,t):
        return F(137,2)+(t-r-x)**2+(t-r-y)**2+2*(-9*(t-q)**2+32*(t-l)**2-16*(t-v)**2)
    def mixed(free):
        w={-2:1,-1:-8,1:8,2:-1}
        return -sum(a*b*mass(i,j,tau+(F(i+j,16) if free else 0))**2
                    for i,a in w.items() for j,b in w.items())/(144*4)
    fixed,free=mixed(False),mixed(True)
    assert fixed==-2*(tau-r)**2<0<free==fixed+mass(0,0,tau)/16
    # Independent determinant sets from unordered block subsets, without N616 simulation.
    layers={str(k):{'+':set(),'-':set()} for k in range(10)}
    pairs_by_k={k:{'+':set(),'-':set()} for k in layers}
    def det(m):
        a,b,c,d,e,f,g,h,i=m
        return abs(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))
    for label,words in [('+',['012','120','201']),('-',['021','102','210'])]:
        for blocks in permutations(words):
            full={0,4,8}
            extra=set()
            for word in blocks:
                pairs=[3*i+int(j) for i,j in enumerate(word)]
                for size in range(4):
                    for sub in combinations(pairs,size):
                        prefix=extra.union(sub)
                        m=[(i in full)+(i in prefix) for i in range(9)]
                        layers[str(len(prefix))][label].add(det(m))
                        rank=3 if det(m) else 1 if m==[1]*9 else 2
                        if rank==2:
                            assert any(m[a]*m[b]!=m[3*(a//3)+b%3]*m[3*(b//3)+a%3] for a,b in combinations(range(9),2))
                        pairs_by_k[str(len(prefix))][label].add((rank,det(m)))
                extra.update(pairs)
    assert [k for k,a in layers.items() if a['+'].isdisjoint(a['-'])]==list('23457')
    assert layers['6']=={'+':{0,9},'-':{0}}
    assert [k for k,a in pairs_by_k.items() if a['+'].isdisjoint(a['-'])]==list('234567')
    data=dict(fixed=str(fixed),free=str(free),determinants=layers,rank_det=pairs_by_k)
    Path('polynom.json').write_text(json.dumps(data,default=sorted,indent=2)+'\n','utf8')

if __name__=='__main__':
    check()

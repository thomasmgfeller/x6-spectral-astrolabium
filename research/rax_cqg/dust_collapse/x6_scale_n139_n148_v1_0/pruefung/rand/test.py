# SPDX-License-Identifier: Apache-2.0
"""N146. Direct interval counts and first derivatives on both extended orders."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product

c = Counter()
for a,b,d in product(range(3),repeat=3):
    h = [1,-2,1]
    c[5+a+d,5+b+2-d] += h[a]*h[b]*h[d]
left,right = +c,-c
assert left and right and not (left & right)
for t in (left,right):
    assert sum(t.values())==18
    assert all(t[j,i]==n for (i,j),n in t.items())
    assert max(i for i,j in t)==9
    for i in range(5,10):
        print(*[t[i,j] for j in range(5,10)])
    print("largest equal-past class",max(t.values()))
assert max(left.values())!=max(right.values())

z=Q(1062,137)
def evaluate(L,pairs):
    times=[Q(-5,4),0,1,2,3]+list(range(4,4+L))*2
    cut=len(times)
    pred=[list(range(i)) for i in range(5)]
    for arm in (5,5+L):
        pred.extend([[arm+k-1] if k else [4] for k in range(L)])
    for i,j in pairs:
        pred.append([4+i,4+L+j])
        times.append(4+L)
    prec=[]
    for ps in pred:
        prec.append(set(ps).union(*(prec[k] for k in ps)))
    n=len(times)
    future=[{j for j in range(n) if i in prec[j]} for i in range(n)]
    if pairs:
        assert (L==7 or all(future[:cut])) and not any(future[cut:])
        assert max(Counter(map(frozenset,prec[cut:])).values())==max(Counter(pairs).values())
    S=0
    forces=[Q(0)]*n
    ws=[]
    cross=[]
    for v in range(n):
        lags={i:times[v]-times[i] for i in prec[v]}
        coef={i:(1,-9,16,-8,0)[min(4,len(future[i]&prec[v]))] for i in lags}
        D=sum(coef[i]*x*x for i,x in lags.items())
        if v>=cut:
            i,j=pairs[v-cut]
            assert D==-34-2*(2*L+2-i-j)
        b=(19+z*D)/2
        w=Q(1,8)+(b/2048 if v>=4 else 0)
        assert 0<w<1
        ws.append(w)
        S+=1024*(w-Q(1,8))**2-w*b
        for i,x in lags.items():
            forces[i]+=w*z*coef[i]*x
            forces[v]-=w*z*coef[i]*x
        if v>=cut:
            assert forces[v]==2*w*z
            # Sum mixed time derivatives from both old tips at fixed weights.
            cross.append((w,z*w*(coef.get(4+L,0)+coef.get(4+2*L,0))))
    assert sum(forces)==0 and all(forces[i]==0 for i in [4,5,5+L])
    return S,ws[:cut],forces[:cut],sorted(zip(ws[cut:],forces[cut:])),cross

for L,X,Y in [(7,[(7,5),(5,7)],[(6,6)]*2),(9,list(left.elements()),list(right.elements()))]:
    a=evaluate(L,X)
    b=evaluate(L,Y)
    assert a[0:2]==b[0:2] and a[3]==b[3]
    diff=sum(i!=j for i,j in zip(a[2],b[2]))
    assert bool(diff)==(L==7)
    if L==9:
        W=z*Q(45,2)/4096  # D = -46
        signature=[sum(val for w,val in model[4] if w==W)/(z*W) for model in (a,b)]
        assert signature==[2,0]
        print('mixed response at parent sum 14, normalized',*signature)
    print('L',L,'deltaS',a[0]-evaluate(L,[])[0],'different old loads',diff)
print('PASS N146 | prescribed times, repeated pasts allowed')

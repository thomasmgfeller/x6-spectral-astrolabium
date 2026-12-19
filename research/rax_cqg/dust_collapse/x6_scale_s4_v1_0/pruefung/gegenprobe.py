# SPDX-License-Identifier: Apache-2.0
"""Ungekürzte S1-Wirkung als Polynom. Kontrolle der Ableitungen, auch der Impulse."""
from fractions import Fraction as Q
from kontrollweg import wirkung, ableiten, direkt
from versuch import pair, WIDTH, differences, rule, roles
E=Q(1,10**11)
K=2**22
def polynomial(n,u,c0,d,z,flat,strength,result):
    f,M,free,obs,B=result
    assert len(free)==len(set(free))
    w=u[n:]; t=u[:n];tau=[t[j] for j in (15,17,20,22)]
    if flat: m=1-(1-z)*E/2;delta=x=Q(0)
    else: m=1-E/2;delta=E*z*strength;x=E*z*d/K
    t[17]-=x/2;t[20]+=x/2
    p=[Q(0),-K*x/2,K*x/2,Q(0)]
    c=c0|{(17,18):m-delta/2,(20,18):m+delta/2}
    state=t+w+p
    a,g,H,L=ableiten(wirkung(n,c,tau,2049,K),state)
    direkt(n,state,tau,2049,K,c,a,g)
    assert g[2*n:]==[0]*4
    T=n-1
    indices=[*range(3,8),*range(11,T)]+[n+i for i in (4,5,6,11,12,13,14,16,18,19,21,*range(23,T))]
    if flat:indices.remove(20)
    assert len(indices)==len(f)==len(M)
    assert all(type(x) in (int,Q) for x in f+obs+[x for a in M+B for x in a])
    for k in [None,*free]:
        v=g if k is None else H[k]
        assert [v[i] for i in (0,1,2,8,9,10,T,n+8,n+9,n+10,n+T)]==(
            obs if k is None else [a[free.index(k)] for a in B])
        ref=f if k is None else [a[free.index(k)] for a in M]
        for i,b in zip(indices,ref,strict=True):
            if i==17:assert v[17]+v[20]==b
            elif i==20:assert v[20]-v[17]==delta*b
            else: assert v[i]==(b if i<n else -b/2)
        if not delta: assert v[17]==v[20]
    if not flat and strength==1 and abs(z)==1:
        base=c0|{(17,18):Q(1)}
        rel=set(c)
        assert rule(rel,(0,1,2),(3,7),t)==roles(rel,(0,1,2),(3,7))[2]|{(17 if z>0 else 20,18):-E}
        pp=dict(zip((15,17,20,22),p))
        F,J=differences(t,w,c,2049,pp,None)
        for h in [0,WIDTH]:
            assert differences(t,w,base,2049,pp,h)==(F,J)
            assert pair(t,w,h)[0]==E*w[18]*max((t[18]-t[i])**2 for i in (17,20))/2

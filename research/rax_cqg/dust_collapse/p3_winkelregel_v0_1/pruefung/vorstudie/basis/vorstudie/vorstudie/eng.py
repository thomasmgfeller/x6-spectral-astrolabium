# SPDX-License-Identifier: Apache-2.0
"""Einschliessung der kubischen Feldgleichung durch einheitlich strikte Vorzeichen."""
import kontinuum as c
s=c.schritt
def isolate(coeff,lo,hi):
    unit=s.SCALE
    def sign(i):
        # Exakte Auswertung der Randwerte des Koeffizientenquaders
        # am Gitterpunkt i/unit. Gemeinsamer positiver Nenner unit**4.
        a=b=0
        for j,v in enumerate(coeff):
            z=i**j*unit**(3-j)
            a+=min(v.a*z,v.b*z)
            b+=max(v.a*z,v.b*z)
        return (a>0)-(b<0)
    L,R=lo*unit,hi*unit
    left=sign(L)
    assert left and sign(R)==-left
    a,b=L,R
    while a+1<b:
        m=(a+b)//2
        if sign(m)==left:a=m
        else:b=m
    u,v=a,R
    while u+1<v:
        m=(u+v)//2
        if sign(m)==-left:v=m
        else:u=m
    # Nebenkontrolle mit gerundeter Horner-Auswertung der Vorstudie.
    a-=10**26;v+=10**26
    assert L<a<v<R
    x,y=[s.value(coeff,s.Box.grid(j,j)) for j in (a,v)]
    assert x.a>0>y.b or y.a>0>x.b
    return s.Box.grid(a,v)
step=c.clone(c.a.step,local=c.clone(c.a.local,next_cell=c.clone(s.next_cell,isolate=isolate)))

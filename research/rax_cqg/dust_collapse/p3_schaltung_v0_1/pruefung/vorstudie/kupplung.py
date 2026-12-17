# SPDX-License-Identifier: Apache-2.0
"""Zusätzliche ideale Mechanik allein auf der lokalen Bank."""
from intervall import B,ONE,ZERO,num
from speicher import energy,sq,close,total,maximum,minimum
def einzeln(p):
    x,y=p['u10'],p['u*']
    assert x.b<0<y.a and (x+y).b<0
    w=dict(p);w.update({'u10':ZERO,'u*':x+y})
    return w,-x*y
def paarweise(p,q2):
    # Negative mit positiven Rotoren koppeln. Der erste Stillstand löst die Kupplung.
    # Strenge Vorzeichen aus Intervallen. Rest am Schluss separat abschätzen.
    p=dict(p);anfang=energy(p)+q2/2
    steps=0
    for sector in 'ut':
        names=sorted(k for k in p if k[0]==sector)
        close(total(p[k]for k in names),ZERO)
        for _ in range(len(names)-1):
            pos=next((k for k in names if p[k].a>0),None)
            neg=next((k for k in names if p[k].b<0),None)
            if pos is None or neg is None:break
            x,y=p[neg],p[pos]
            # s=min(-x,y). Die Summe ist konstant, der kleinere Betrag wird null.
            old=q2
            s=minimum(-x,y)
            q2+=2*s*(y-x-s)
            p[neg]=minimum(ZERO,x+y);p[pos]=maximum(ZERO,x+y)
            close(old+sq(x)+sq(y),q2+sq(p[neg])+sq(p[pos]))
            assert q2.a>=old.a
            steps+=1
        assert max(p[k].norm()for k in names)<10**(72-24)
    close(anfang,q2/2+energy(p))
    assert steps<=18 and energy(p).b<10**(72-45)
    return steps,q2

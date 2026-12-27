# SPDX-License-Identifier: Apache-2.0
"""N161, N164. Ein normiertes Zusatzmodell. Keine Identifikation von Uhr und Laufzeit."""
from fractions import Fraction as Q
from itertools import product
if not __debug__:
    raise SystemExit("Ohne -O starten.")
z = Q(1062,137)
K = 1+z*z/512
q = Q(1,256)
def b(g):
    return z*z*g/4096

def weight(g,x):
    return z*(g-8*x)/8192

def raw(g,h,x):
    w = weight(g,x)
    return 16-1024*w*w + K*(x-b(h)/K)**2/2

def test(g,h,u,p,c,s,slots):
    assert c*c+s*s==1
    B = b(g)-b(h)
    x = u-B
    # Gleiche Störung u,p relativ zur Ruhelage des jeweiligen Aufbaus.
    start = raw(g,h,x)+p*p/2
    assert start>0 and 0<u*u+p*p<=Q(1,64)
    tank = 2*q
    packets = []
    for k in range(12):
        assert raw(g,h,x)-raw(g,h,-B)==(x+B)**2/2
        u,p = c*u+s*p,-s*u+c*p
        x = u-B
        assert abs(x)<Q(1,4) and 0<weight(g,x)<1
        if k<slots:
            assert tank>=q
            tank-=q
            packets.append(p)
            p=Q(0)
        out=sum(v*v/2 for v in packets)
        assert start+2*q == raw(g,h,x)+p*p/2+out+tank+q*len(packets)
    return u*u+p*p, packets, tank

n=0
for g in (37,41,45,49,53):
    for x in (Q(-1,4),Q(1,4)):
        assert 0<weight(g,x)<1 and 0<2*z*weight(g,x)<1
    for h in (g,45):
        assert abs(b(g)-b(h))+Q(1,8)<Q(1,4)
        assert K/4+b(h)<Q(6,5)
        for u,p in product([Q(k,64) for k in range(-8,9)],repeat=2):
            r2=u*u+p*p
            if not 0<r2<=Q(1,64):
                continue
            for c,s in [(Q(0),Q(1)),(Q(3,5),Q(4,5))]:
                for slots in range(3):
                    end,outs,tank = test(g,h,u,p,c,s,slots)
                    expected = r2 if not slots else (c*u+s*p)**2*c**(2*(slots-1))
                    assert end==expected and tank==(2-slots)*q
                    if slots==2 and c==0:
                        assert outs == [-u,-p]
                    n+=1
print('N161 K',K,'| maximale Ruhelagenverschiebung bei h=45',b(53)-b(45))
print('N164',n,'Pfade zu 12 Takten | Kassenrestfehler 0 | 0,1,2 Kontakte')
print('N164 maximale Restenergieanteile | Viertelperiode 1 1 0 | cos=3/5 1 1 9/25')
print('PASS Teilmodell | autonome Schaltung und Modellkopplung NOT_RUN')

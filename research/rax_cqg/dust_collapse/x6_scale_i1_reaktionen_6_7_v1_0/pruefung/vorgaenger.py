# SPDX-License-Identifier: Apache-2.0
"""I1.16 · Anforderung bei 7, aus seinem strikten Vorbereich. Keine Endspalten."""
from fractions import Fraction as Q
from math import isqrt

S=2**21
E=Q(1,10**11)
W7=Q(786361718748578919257229775609,2*10**32)
P=frozenset((0,1,2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,22))
C7={6:-8,11:16,12:-9,13:-9,14:1,15:-8,16:16,17:16,18:1-E,19:1,20:16,22:Q(-81,8)}
REIN={2:{0:-9,1:1},3:{0:16,1:-9,2:1},15:{0:16,1:-9,2:1}}
RAUS={2:{3:1,4:-9,5:-9,6:-9,11:-8,15:1,16:-9,18:16,19:16},
      3:{4:1,5:1,6:1,11:16,13:-8},15:{16:1-E,18:-9,19:-9}}
F21={2:-8,15:16,16:-9,17:-9,19:1,20:-9,22:1+Q(19969,256)}
FK={3:-8,4:1,5:1,6:1,15:-8,16:16,17:16,19:-9,20:16,21:1,22:-9}
def wurzel(t,row,s):
    A=sum(row.values())
    B=sum(v*t[i] for i,v in row.items())
    C=19+sum(v*t[i]**2 for i,v in row.items())
    D=B**2-A*C
    if not A>0 or not D>0:raise ValueError('Unzulässige Zeitwurzel')
    k=10**90
    return (B+s*Q(isqrt(D*k*k//1),k))/A

def anforderung(t,w,s,j2,W):
    if t.keys()!=P or w.keys()!=P or s not in (-1,1):
        raise ValueError('Es sind genau die 18 Vorgänger und der Zweig erforderlich.')
    if not all(type(x) in (Q,int) for x in [*t.values(),*w.values(),j2,W]):
        raise ValueError('Nur Brüche und ganze Zahlen.')
    b={2:-j2,3:W-2048-S*(t[3]-Q(19,6)),15:Q()}
    for i in b:
        b[i]+=sum(c*w[j]*(t[j]-t[i]) for j,c in RAUS[i].items())
        b[i]-=w[i]*sum(c*(t[i]-t[k]) for k,c in REIN[i].items())
    v=wurzel(t,F21,s)
    u=wurzel({**t,21:v},FK,1)
    if not (v>t[15] and u>v and u>t[3]):raise ValueError('Zeitordnung')
    rho=(v-t[15])/(v-t[2])
    sigma=(u-t[15])/(u-t[3])
    t7=t[15]+(b[15]+2*rho*b[2]-sigma*b[3])/(8*W7)
    A7=W7*sum(z*(t7-t[i]) for i,z in C7.items())+S*(t7-7)
    return t7,A7,b,rho,sigma

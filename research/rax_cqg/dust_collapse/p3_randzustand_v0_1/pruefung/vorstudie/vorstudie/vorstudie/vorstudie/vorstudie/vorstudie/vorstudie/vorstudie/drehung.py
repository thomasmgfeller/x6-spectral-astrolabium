# SPDX-License-Identifier: Apache-2.0
"""Unabhängiger numerischer Verlauf in der lokalen mechanischen Zeit.
Die Entscheidung über Kapazität und Zyklenzahl bleibt der Intervallrechnung vorbehalten.
"""
import sys
from pathlib import Path
from math import fsum,asin,atan2,cos,sin,hypot,sqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eingang import *
def real(x):return sum(x)/(2*B)
def norm(v):return fsum(t*t for t in v.values())/2
def addat(v,j,s):return {k:v.get(k,0)+j.get(k,0)*s for k in set(v)|set(j)}
def arc(a,q,w):
    # Positiver Ast, erstes Erreichen der geforderten Winkeländerung.
    duration=(asin((a+w)/hypot(a,q))-atan2(a,q))/w
    assert 0<duration<=1/sqrt(2)
    for i in range(9):
        d=w*duration*i/8
        x=(a*(cos(d)-1)+q*sin(d))/w
        hub=q*cos(d)-a*sin(d)
        assert hub>sqrt(2) and -1e-10<=x<=1+1e-10
        yield x,hub
    assert abs(x-1)<1e-10
def single(p,q,heat,j,C,r):
    e=norm(p)
    def test(amount):
        assert abs(amount-64)<1e-10
    h=sqrt(2*C)
    for x,b in arc(0,q,h):test(e+C*x*x+b*b/2+heat)
    q=b
    w=sqrt(2*norm(j));a=fsum(p.get(k,0)*v for k,v in j.items())/w
    for x,b in arc(a,q,w):test(norm(addat(p,j,x))+C+b*b/2+heat)
    p=addat(p,j,x);e=norm(p);q=b
    w=sqrt(2*(1-r)*C)
    for x,b in arc(-w,q,w):
        test(e+C*(1-x)**2+b*b/2+heat+r*C*x*(2-x))
    return p,b,heat+r*C
def main():
    data=load(ROOT/'daten/Raster.json')
    n=0
    for tag,mode,h,R in cases():
        ref=data[tag][mode]
        paths={r:{'':({},sqrt(128.),0.)}for r in [0.,1/16]}
        for k in KEYS:
            row,_=R[k]
            # Direkte Gegenkontrolle mit den Einzelwegen und Kraftkomponenten.
            j={'t'+a:real(v) for a,v in row['F'].items()}
            label=str(7+len(k))
            j.update({'u'+row['parent']:real(row['U']),'u'+label:real(row['V']),'t'+label:real(row['T'])})
            j['t*']=float(Q(L[k[-1]]))
            j['u*']=-real(row['U'])-real(row['V'])
            C=h.mid()/B*fsum(real(x)**2 for x in row['s'].values())
            assert abs(C-real(ref[k]['C']))<1e-13
            for r,path in paths.items():
                p,q,d=single(*path[k[:-1]],j,C,r)
                path[k]=(p,q,d)
                assert abs(norm(p)-real(ref[k]['E']))<1e-10
                n+=1
    # Grenzfälle, die nur bei Berücksichtigung der Ladung korrekt behandelt werden.
    state=initial(2)
    j={'t0':ONE,'t*':-ONE}
    assert gate(state,j,ONE/4)[0] is state
    state=initial(3)
    after,z=gate(state,j,ONE)
    assert z['ok'] and read(z['abstand']).zero()
    assert gate(after,mul(j,-1),ONE+ONE/4)[0] is after
    assert n==4368
    print('PASS 4368 mechanische Kontakte, je 3 Phasen × 9 Zeitpunkte, Fehler < 1e-10, drei Grenztests')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    main()

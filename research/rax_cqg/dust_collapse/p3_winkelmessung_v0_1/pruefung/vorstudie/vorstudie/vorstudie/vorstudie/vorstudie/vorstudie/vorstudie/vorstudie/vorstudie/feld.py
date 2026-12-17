# SPDX-License-Identifier: Apache-2.0
"""Schrittweise Fortschreibung auf dem Träger mit Vorbereitung bis einschliesslich Ereignis 7."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kausal import *
from schritt import *
EPS=Q('1e-6')
G=Q(1,2**38)
def getB(v):return Box.grid(*v)
def prepare(n,W):
    # Nur diese Aufbereitung und der stationäre Gegenversuch öffnen die Altdateien.
    sys.path.insert(0,str(V))
    from kopplung import Joint,RAD
    t=Joint(f'V{n}-',W)
    f=json.loads((V/'daten'/f'V{n}-_{W}.json').read_bytes())
    x=list(map(Q,f['versuche']['ohne_Leser']['x']))
    k,m,a,b,c=t.q.p;h=k*m
    N,H,E,Z=graph0(n)
    known=past(E,7)
    assert known==set(range(8))|set(range(11,21))|{22}
    assert (7,8)in H and (8,9)in H and (9,10)in H
    assert RAD==Q('1e-48') and t.q.e==Q('1e-62')
    times={i:bound(x[i],RAD) for i in known}
    par=[bound(v,t.q.e)for v in (k,h,h*a,h*b)]
    S=bound(x[n+7],RAD)
    from modell import S as S0
    assert S0==x[n+7]
    for i in (8,9,10):
        for j in past(E,i)-{i}:
            d=sum((j,s)in E and(s,i)in E for s in N)
            assert (1,-9,16,-8,0)[min(4,d)]==next((cc for a,b,cc in t.q.q.r if a==j and b==i),0)
    return times,par,S
def advance(n,times,par,S,mass,drives):
    # Nur das jeweilige Ideal wird zum nächsten Schritt weitergegeben.
    N,_,E,_=graph0(n)
    times=times.copy();k,H,Ha,Hb=par
    u=Ha/H;record={}
    for i,drive in zip([8,9,10],drives,strict=True):
        cone=past(E,i)-{i}
        assert set(times)==cone
        pre=[(times[a],sum((a,b)in E for b in cone),a==i-1)for a in sorted(cone)]
        (t,w,u),cert=next_cell(times[i-1],u,pre,k,H,S,G*mass,Hb if i==10 else Box(0),drive)
        times[i]=t
        record[i]=cert
    return record

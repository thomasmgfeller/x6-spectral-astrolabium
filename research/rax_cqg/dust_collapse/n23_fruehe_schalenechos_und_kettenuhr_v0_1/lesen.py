"""Retardierter Leser. Als Modellannahmen sind nur Homogenität und die vorab angegebenen Parameterbereiche kodiert."""
from fractions import Fraction as F
from functools import lru_cache
from arithmetik import root,STAR,bounds,pack

TIMES=(F(0),F(1,2),F(1))

@lru_cache(maxsize=150000)
def budget(k,s,e):
    # Integral von s bis e, stabil auch bei k=0.
    lo,hi=root(1-k*s,3)
    low,high=root(1-k*e,3)
    numerator=3*(e-s)
    return numerator/(hi*hi+hi*high+high*high),numerator/(lo*lo+lo*low+low*low)

def duration(k,s,length):
    a,b=root(1-k*s,3)
    assert a>k*length/3
    # Dauer für eine zurückgelegte komovierende Strecke length.
    def value(x): return length*(x*x-k*length*x/3+(k*length)**2/27)
    return value(a),value(b)

def records(packet):
    station=packet['Station']
    target=packet['Oberflaeche']
    if station==target:return None
    selected={}
    seen=set()
    for shot in packet['Posteingang']:
        s=F(shot['Sendung'])
        if F(shot['Eingang'])>=STAR[0] or shot['Absender']!=station or shot['Empfangsort']!=station:
            continue
        if shot['Reflektor']!=target or s not in TIMES or shot['Pulskennung']!=shot['Antwortkennung']:
            continue
        if s in selected or shot['Pulskennung'] in seen:return None
        seen.add(shot['Pulskennung'])
        rate=packet['Takte_je_Einheit']
        l,h=shot['Taktbereich']
        if rate<=0 or l>h:return None
        lo,hi=F(l-2,rate),F(h+1,rate)
        if not (s<lo<=hi<=F(shot['Eingang'])):return None
        selected[s]=(lo,hi)
    return selected if set(selected)==set(TIMES) else None

def predict(packet):
    early=records(packet)
    if early is None:return {'Status':'FRUEHE_DATEN_FEHLEN'}
    cells=[(F(0),F(1,5),0)]
    dmin,dmax=F(1,16),F(3,8)
    earliest=latest=rlo=rhi=None
    count=0
    krange=[]
    while cells:
        a,b,depth=cells.pop()
        # Bei festen T>=0 wächst das konforme Wegbudget monoton mit k und Empfangszeit.
        low=max(dmin,*(budget(a,s,l)[0] for s,(l,h) in early.items()))
        high=min(dmax,*(budget(b,s,h)[1] for s,(l,h) in early.items()))
        if low>high:continue
        if depth<10:
            mid=(a+b)/2
            cells.extend([(a,mid,depth+1),(mid,b,depth+1)])
            continue
        dl=duration(b,STAR[1],low)[0]
        dh=duration(a,STAR[0],high)[1]
        rl=10*root(1-b*STAR[1],3)[0]**2
        rh=10*root(1-a*STAR[0],3)[1]**2
        earliest=dl if earliest is None else min(earliest,dl)
        latest=dh if latest is None else max(latest,dh)
        rlo=rl if rlo is None else min(rlo,rl)
        rhi=rh if rhi is None else max(rhi,rh)
        count+=1
        krange.append((a,b))
    if not count:return {'Status':'MODELL_UNVERTRAEGLICH'}
    return {'Status':'VORHERSAGE','Laufzeit':bounds(earliest,latest),'Arealradius':bounds(rlo,rhi),
            'k_Huelle':pack((min(x for x,y in krange),max(y for x,y in krange))),'akzeptierte_Zellen':count}

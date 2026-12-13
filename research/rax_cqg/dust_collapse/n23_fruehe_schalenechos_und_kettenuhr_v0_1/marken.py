"""Markierte Nullreflexionen und zeitartige Stationslinie in der radialen Kontrollgeometrie."""
from fractions import Fraction as F
from arithmetik import STAR,pack
from referenz import flight,k_bounds,null_leg

def protocol(m,d):
    starts=[(s,s) for s in (F(0),F(1,2),F(1))]+[STAR]
    k=k_bounds(m)
    times=[]
    edges=[]
    for i,s in enumerate(starts):
        r=flight(s,k,d)
        f=null_leg(s[1],k[1],d)[0],null_leg(s[0],k[0],d)[1]
        reflect=(s[0]+f[0],s[1]+f[1])
        receive=(s[0]+r[0],s[1]+r[1])
        assert s[1]<reflect[0]<=reflect[1]<receive[0]
        if times:
            assert F(times[-1]['Empfang'][1])<s[0]
            edges.append([f'R{i-1}',f'S{i}','dieselbe_Stationslinie'])
        edges.extend([[f'S{i}',f'F{i}','radial_null'],[f'F{i}',f'R{i}','radial_null']])
        times.append({'Senden':pack(s),'Reflexion':pack(reflect),'Empfang':pack(receive)})
    return times,edges

def bare_order(masses,offsets):
    records={}
    external=None
    for d in offsets:
        for m in masses:
            times,edges=protocol(m,d)
            if external is not None:assert edges==external
            external=edges
            records[str(m)+'/'+str(d)]=times
    result={}
    for d in offsets:
        light=flight(STAR,k_bounds(masses[0]),d)
        heavy=flight(STAR,k_bounds(masses[-1]),d)
        assert light[0]>heavy[1]
        result[str(d)]=str((light[0]-heavy[1])/(light[0]+heavy[1]))
    return {'Ereignisfolge':external,'Zeiten_nur_zur_Kontrolle':records,
            'Echo_Minimax_unten_ohne_Laufzeitmeldung_bei_gleichem_D':result}

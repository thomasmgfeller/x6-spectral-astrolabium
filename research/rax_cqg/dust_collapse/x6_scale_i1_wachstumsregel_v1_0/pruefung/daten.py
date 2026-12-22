# SPDX-License-Identifier: Apache-2.0
"""Bereitet die Felder in den Koordinaten des Modells vor."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from polynom import *
from ordnung import GRENZEN
def zahl(x):
    x=Q(x)
    if x.denominator==1:return str(x.numerator)
    j=x*10**60
    if j.denominator!=1:return str(x)
    return ('-' if x<0 else '')+str(abs(j.numerator)//10**60)+'.'+str(abs(j.numerator)%10**60).zfill(60).rstrip('0')
def tabelle(p,b,free,origin):
    n=len(b)//2
    zeilen={}
    for i,j in enumerate(free):
        key=('X' if j in (8,9,10) else 't' if j<n else 'w')+str(j%n)
        a={k:Q(v,R)for k,v in p[i].items()}
        assert set(origin[i])<= {(),(-1,)}
        a[0]=a.get(0,Q())+b[j]+origin[i].get((),0)
        a[1]=a.get(1,Q())+origin[i].get((-1,),0)
        zeilen[key]=[[*potenz(k),zahl(v)]for k,v in sorted(a.items())if v]
    return zeilen
def gesamt(typ,s):
    T,r,q,H,b,free,E,t,w,origin,status=baue(typ,s)
    p=Operator(T).loese(4)
    return tabelle(p,b,free,origin)
def zeige(typ,s,zeilen):
    l,h=GRENZEN[typ]
    return dict(modus=typ,s=s,l=zahl(l),h=zahl(h),x=zeilen['w16'],y=zeilen['w19'])
def schreibe(dic):
    show=[zeige(*k,z) for k,z in dic.items()]
    alle=[dict(modus=m,s=s,felder=z)for (m,s),z in dic.items()]
    for name,data in [('Anzeige',show),('Felder',alle)]:
        (ROOT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n')
    for (typ,s),z in dic.items():
        print(typ,s,'4=5',z['w4']==z['w5'],'23=24',s==-1 or z['w23']==z['w24'],'t4=6',z['t4']==z['t6'])
        for k in ('w16','w19'):assert not any('/' in i[-1] for i in z[k])
if __name__=='__main__':
    schreibe({(typ,s):gesamt(typ,s)for typ in 'LBU' for s in [-1,1]})

# SPDX-License-Identifier: Apache-2.0
"""Getrennter Leser. Ein oder zwei Ereignisintervalle als JSON-Liste auf stdin."""
from fractions import Fraction as Q
import sys,json
N=10**8
def check(ok,why):
    if not ok:raise ValueError(why)
def read(row,i):
    check(type(row)==dict and set(row)=={'Lauf','Start','Ende','Weg','Paar','Feld','Impuls','Phase'},'Datenfelder')
    check(all(type(row[x])==str and row[x] for x in ('Start','Ende','Lauf')) and row['Start']!=row['Ende'],'Kennung')
    check(row['Weg']==['8-9','9-10'][i] and row['Paar']==[[16,17],[11,20]][i],'Weg oder Paar')
    t,w,y=(row[k] for k in ('Feld','Impuls','Phase'))
    check(all(type(z)==int and z>1 for z in (t,w)), 'Feld oder Impuls nicht aufgelöst')
    if y is None:return None
    check(type(y)==int and y>1,'Phase nicht aufgelöst')
    return Q((t-1)*(w-1),N*(y+1)),Q((t+1)*(w+1),N*(y-1))
def fit(early):
    # Nur Daten bis zum Abschluss 9.
    return read(early,0)
def compare(first,early,late):
    check(first==fit(early),'Eichwert verändert')
    check(early['Lauf']==late['Lauf']and early['Ende']==late['Start'] and early['Start']!=late['Ende'],'Unvereinbare Folge')
    last=read(late,1)
    if first is None or last is None:return 'Ablesung fehlt',last
    if last[0]>first[1] or first[0]>last[1]:return 'Gang unvereinbar',last
    return 'Gang vereinbar',last
def out(x):
    if x is None:return None
    return [str(z) for z in x]
def process(rows):
    check(type(rows)==list and len(rows)in (1,2),'Eine oder zwei Ablesungen erwartet')
    a=fit(rows[0])
    response={'Eichintervall':out(a),'Status':'Ablesung fehlt' if a is None else 'Kontrolle ausstehend'}
    if len(rows)==2:
        result,b=compare(a,*rows)
        response.update(Status=result,Kontrollintervall=out(b))
    return response
if __name__=='__main__':
    try:print(json.dumps(process(json.load(sys.stdin)),ensure_ascii=False))
    except ValueError as e:sys.exit('Ungültig oder unzureichend · '+str(e))

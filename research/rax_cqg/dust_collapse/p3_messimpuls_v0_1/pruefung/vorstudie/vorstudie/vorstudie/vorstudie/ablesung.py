# SPDX-License-Identifier: Apache-2.0
"""Strenger Leser für zwei oder drei aufeinanderfolgende Ereignisdatensätze."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import I,B,N,ONE,ZERO,K,eta,beta,free,enc,dt_half,sq
def need(z,msg):
    if not z:raise ValueError(msg)
def tick(z):
    need(type(z)==int and z>1,'Fehlende oder unaufgelöste Anzeige')
    return I((z-1)*(B//N),(z+1)*(B//N))
def watch(o):
    need(isinstance(o,list)and len(o)==7,'Sieben Radzeiger erwartet')
    q=[tick(a)/eta for a in o]
    prior=[z*(ONE+eta)for z in q]
    t=free/q[6]
    for i in (0,2,4):
        a,b,c,d=q[i],prior[i+1],q[i+1],prior[i+2]
        w2=2*((sq(b)-sq(a))-(sq(d)-sq(c)))
        need(w2.a>0,'Krümmung nicht gesichert')
        t+=dt_half(a,b,w2)+dt_half(c,d,w2)
    return t
def check(row,index,prev):
    need(set(row)=={'Ereignis','Reihe','Last','Siegel','Vorher','Feld','Winkel','Tempo','Rad'},'Datenfelder')
    need(row['Ereignis']==index,'Reihenfolge')
    need(type(row['Siegel'])==str and len(row['Siegel'])==64,'Zustandskennung')
    need(len(row['Last'])==index-7 and all(a in '-0+' for a in row['Last']),'Lastpräfix')
    need(len(row['Winkel'])==2,'Zwei relative Winkel erwartet')
    if index==8:
        need(row['Vorher']is None and len(row['Tempo'])==2 and not row['Rad'],'Anfangsbelegung')
    else:
        need(prev['Siegel']==row['Vorher'] and prev['Reihe']==row['Reihe'] and
            prev['Last']==row['Last'][:-1] and not row['Tempo'],'Fremdzustand')
def window(first,left,right,i):
    # Die mechanischen Kanäle sehen keine Feldzeit.
    t0=[];t1=[]
    for k in range(2):
        start=tick(left['Winkel'][k])
        move=(tick(right['Winkel'][k])-start)/K
        v=2*tick(first['Tempo'][k])/beta
        change=2*start if i==10 else ZERO
        need(move.a>0 and (v-change).a>0,'Kein Vorwärtsgang')
        t0.append(move/(v-change))
        t1.append(move/v)
    rad=watch(right['Rad'])
    delta=tick(right['Feld'])-tick(left['Feld'])
    need(delta.a>0,'Keine aufsteigende Zeit')
    times=[*t0,rad]
    rates=[delta/t for t in times]
    low=max(t.a for t in times);high=min(t.b for t in times)
    return dict(Dauer=times,Gang=rates,d=delta,Vertraeglich=low<=high,OhneKorrektur=t1)
def first(rows):
    need(len(rows)==2,'Erst nur 8 und 9')
    a,b=rows
    check(a,8,None);check(b,9,a)
    x=window(a,a,b,9)
    return x
def second(rows,earlier):
    a,b,c=rows
    check(c,10,b)
    y=window(a,b,c,10)
    pred=earlier['Gang'][0]*y['Dauer'][1]
    return dict(ZweitesFenster=y,Prognose=pred,RelativerFehler=pred/y['d']-1)
def trial(rows):
    need(type(rows)==list and len(rows)in (2,3),'Zwei oder drei Ereignisse erwartet')
    x=first(rows[:2])
    out=dict(ErstesFenster=x)
    if len(rows)==3:out.update(second(rows,x))
    return out
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    try:print(json.dumps(enc(trial(json.load(sys.stdin))),indent=2,ensure_ascii=False))
    except (ArithmeticError,TypeError,ValueError,KeyError,AssertionError)as ex:sys.exit('Auswertung abgelehnt · '+str(ex))

# SPDX-License-Identifier: Apache-2.0
"""Die zweite Feldanzeige wird erst nach der Prognose an die Auswertung übergeben."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feder import B,N,I,ONE,ZERO,K,eta,beta,enc,dt_half,sq
from ablesung import tick,need

def active(row):
    # Die sieben Abgriffe messen nur den aktiven Hub.
    need(type(row)==list and len(row)==7,'Sieben Abgriffe erforderlich')
    q=[tick(a)/eta for a in row]
    prior=[z*(ONE+eta)for z in q]
    t=ZERO
    for i in (0,2,4):
        a,b,c,d=q[i],prior[i+1],q[i+1],prior[i+2]
        w2=2*((sq(b)-sq(a))-(sq(d)-sq(c)))
        need(w2.a>0,'Keine gesicherte Krümmung')
        t+=dt_half(a,b,w2)+dt_half(c,d,w2)
    return t
def stage(r,i,prev):
    names={'n','id','vorher','winkel','rad','tempo'}
    if i<10:names.add('feld')
    need(type(r)==dict and set(r)==names and r['n']==i,'Unerwartete Daten oder Reihenfolge')
    need(type(r['id'])==str and len(r['id'])==64,'Kennung')
    need(r['vorher']==(prev['id'] if prev else None),'Fremde Vorgeschichte')
    need(type(r['winkel'])==list and len(r['winkel'])==2,'Zwei Winkel erforderlich')
    if i==8:need(type(r['tempo'])==list and len(r['tempo'])==2 and r['rad']==[],'Start')
    else:need(r['tempo']==[],'Tempo nur an 8')
def window(a,b,s,second):
    times=[]
    for i in range(2):
        left=tick(a['winkel'][i])
        v=2*tick(s['tempo'][i])/beta-(2*left if second else ZERO)
        diff=tick(b['winkel'][i])-left
        need(v.a>0 and diff.a>0,'Stillstand oder Umkehr')
        times.append(diff/(K*v))
    t=active(b['rad'])
    same=times[0].meet(times[1])
    need(same is not None and same.a>t.b,'Widerspruch der Winkel oder unzulässige Dauer')
    return dict(A=times[0],B=times[1],RadAktiv=t)
def first(a,b):
    stage(a,8,None);stage(b,9,a)
    v=window(a,b,a,False)
    d=tick(b['feld'])-tick(a['feld'])
    need(d.a>0,'Keine aufsteigende Zeit')
    return dict(**v,d=d,Gang=d/v['A'],id=b['id'])
def predict(a,b,c,saved):
    stage(c,10,b)
    need(saved['id']==b['id'],'Andere Eichung')
    v=window(b,c,a,True)
    return dict(**v,Prognose=saved['Gang']*v['B'])
def compare_target(b,p,t):
    d=tick(t)-tick(b['feld'])
    need(d.a>0,'Kein positiver Feldabstand')
    return dict(d=d,Fehler=p['Prognose']/d-1)
def run(rows):
    need(type(rows)==list and len(rows)in (2,3,4),'2 bis 4 Datensätze')
    a,b=rows[:2]
    save=first(a,b)
    out=dict(Eichung=save)
    if len(rows)>2:out['Test']=predict(a,b,rows[2],save)
    if len(rows)>3:out['Vergleich']=compare_target(b,out['Test'],rows[3])
    return out
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    try:print(json.dumps(enc(run(json.load(sys.stdin))),indent=2,ensure_ascii=False))
    except (TypeError,KeyError,ArithmeticError,AssertionError,ValueError)as e:sys.exit('Abgelehnt · '+str(e))

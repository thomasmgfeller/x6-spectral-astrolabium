# SPDX-License-Identifier: Apache-2.0
"""Leser der quantisierten Impulse ohne Zugang zu Zielzeit, Kraft oder Federenergie."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kette import f,num,I,B,ONE,ZERO,total,sq
N=10**11
assert f.N==N and f.beta.a==f.beta.b==B//16
EIN=B//N
HALB=3*EIN//2    # halbe Einheit für Rundung, eine für den Leser
FEHL=I(-HALB,HALB)
def need(v,why):
    if not v:raise ValueError(why)
def tick(n):
    need(type(n)is int and n>1,'Signal')
    return I((n-1)*EIN,(n+1)*EIN)
def wheel(taps,eta):
    need(len(taps)==7,'Radzahl')
    q=[tick(i)/eta for i in taps]
    out=ZERO
    for i in (0,2,4):
        a,b,c,d=q[i],q[i+1]*(1+eta),q[i+1],q[i+2]*(1+eta)
        w=2*(sq(b)-sq(a)-sq(d)+sq(c))
        need(w.a>0,'Rad')
        out+=f.dt_half(a,b,w)+f.dt_half(c,d,w)
    return out
def receive(history,new,K,eta):
    idx=len(history)
    fields={'n','id','vorher','tempo','rad','winkel'}
    if idx<2:fields.add('feld')
    need(set(new)==fields and new['n']==idx+8,'Felder')
    need(new['vorher']==(history[-1]['id']if idx else None),'Praefix')
    need(type(new['id'])is str and len(new['id'])==64,'Kennung')
    need(len(new['winkel'])==2 and len(new['tempo'])==(0 if idx else 2),'Winkelzahl')
    for n in new['winkel']+new['tempo']:tick(n)
    if not idx:
        need(new['rad']==[],'Radstart')
        return None
    active=wheel(new['rad'],eta)
    pair=[]
    for b in (0,1):
        before=2*tick(history[0]['tempo'][b])/f.beta-2*total(tick(x['winkel'][b])for x in history[1:])
        jump=tick(new['winkel'][b])-tick(history[-1]['winkel'][b])
        need(jump.a>0 and before.a>0,'Differenz')
        pair.append(jump/(K*before))
    common=pair[0].meet(pair[1])
    need(common is not None and common.a>active.b,'Dauer')
    return dict(A=pair[0],B=pair[1],Rad=active)
def estimate(history,new,K,eta,gang):
    r=receive(history,new,K,eta)
    if len(history)==0:return None
    if len(history)==1:
        need(gang is None,'Neueichung')
        d=tick(new['feld'])-tick(history[0]['feld'])
        need(d.a>0,'Referenz')
        r['Gang']=d/r['A']
    else:
        need(gang is not None and gang.a>0,'Keine Eichung')
        r['Prognose']=gang*r['B']
    return r

def wheel_all(r,eta):
    # Für jeden Rundungswert und jeden Punkt seines Leseintervalls.
    # Der exakte zweite Unterschied ist die bekannte Krümmung.
    # Nur zur Zertifizierung der Ablesung, kein Eingang des Lesers.
    assert len(r['T'])==7
    q=[x/eta for x in r['T']]
    e=(FEHL/eta)*(1+eta)
    err=16*num(128).sqrt()*I(0,e.b)+8*sq(e)
    dt=ZERO;lo=[]
    for j,i in enumerate((0,2,4)):
        a,b,c,d=q[i],q[i+1]*(1+eta),q[i+1],q[i+2]*(1+eta)
        w=r['Frequenz'][j]
        f.meet(w,2*(sq(b)-sq(a)-sq(d)+sq(c)))
        assert min(a.a,b.a,c.a,d.a)>-e.a and max(a.b,b.b,c.b,d.b)<num(128).sqrt().a
        cur=w+I(-err.b,err.b)
        need(cur.a>0,'Rad')
        lo.append(cur.a)
        dt+=f.dt_half(a+e,b+e,cur)+f.dt_half(c+e,d+e,cur)
    return dt,min(lo)
def bound(r,i,K,eta):
    # Hülle aller möglichen Intervalle des Lesers. Differenz zweier
    # Anzeigen und Geschwindigkeit erhalten getrennte Fehlerterme.
    need(min(x.a for x in r['J']+r['T']+r['P'])>HALB,'Signal')
    if not i:return None
    active,lo=wheel_all(r,eta)
    ans=[]
    for o in r['Vorher']:
        speed=o+FEHL*(32+2*(i-1))
        diff=(K*o*r['S'])+2*FEHL
        need(speed.a>0 and diff.a>0,'Differenz')
        dur=diff/(K*speed)
        need(dur.a>active.b,'Dauer')
        ans.append(dur)
    return dict(A=ans[0],B=ans[1],Rad=active,Minimum=I(lo,lo))

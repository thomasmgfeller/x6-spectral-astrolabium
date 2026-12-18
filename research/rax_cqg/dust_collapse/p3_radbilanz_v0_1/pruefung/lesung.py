# SPDX-License-Identifier: Apache-2.0
"""Reine Ablesung. Keine Feldparameter, Dateien oder Vergleichszeiten ab 10."""
from pathlib import Path
import sys, json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intervall import I, B, ONE, ZERO

UNIT=B//10**11
def require(ok, msg):
    if not ok: raise ValueError(msg)

def tick(v):
    require(type(v) is int and v>1,'Signal')
    return I((v-1)*UNIT,(v+1)*UNIT)

def half(a,b,w):
    # Analytische Erweiterung um w=0. Nur zur Diagnose auch negative
    # w einschliessen, die positive Krümmungsprüfung bleibt separat.
    s=a+b
    require(a.a>0 and b.a>0,'Vorwärtszweig')
    r=w/(4*s*s)
    require(r.norm()<B//4,'Reihenbereich')
    t=ONE/39
    for k in range(18,-1,-1):
        t=ONE/(2*k+1)-r*t
    return (t+I(0,(4*ONE/(3*41*4**20)).b))/s

def active(q,eta,C,middle):
    out=ZERO
    for i,w in enumerate([2*C,middle,15*C/8]):
        for j in (2*i,2*i+1):
            out+=half(q[j],(1+eta)*q[j+1],w)
    return out

def wheel(taps,eta):
    require(len(taps)==7 and eta.a>0,'Radzahl')
    q=[tick(n)/eta for n in taps]
    z=[x*x/2 for x in q]
    l=(1+eta)*(1+eta)
    # Alle drei paarweisen Überlappungen des ersten und letzten Hubs.
    # Die sechs Intervalle werden VOR der Vorzeichenprüfung geschnitten.
    bounds=[4*(z[0]-l*z[1]), 4*(z[1]-l*z[2])/3,
            4*(z[0]-l*l*z[2])/(1+3*l),
            64*(l*z[5]-z[4])/45,64*(l*z[6]-z[5])/15,
            64*(l*l*z[6]-z[4])/(45+15*l)]
    C=bounds[0]
    for b in bounds[1:]:
        C=C.meet(b)
        require(C is not None,'Federbilanz')
    middle=4*((1+l)*z[3]-z[2]-l*z[4])
    require(C.b>0 and middle.b>0,'Unvereinbar')
    return C,middle,active(q,eta,C,middle)

def read(history,data,K,eta,rate):
    i=len(history)
    keys={'n','id','vorher','tempo','winkel','rad'}
    if i<2:keys.add('feld')
    require(set(data)==keys and data['n']==8+i,'Felder')
    require(data['vorher']==(history[-1]['id'] if i else None),'Präfix')
    require(type(data['id']) is str and len(data['id'])==64,'Kennung')
    require(len(data['winkel'])==2 and len(data['tempo'])==(0 if i else 2),'Paar')
    for n in data['winkel']+data['tempo']:tick(n)
    if i<2:tick(data['feld'])
    require((rate is None) if i<2 else (rate is not None and rate.a>0),'Gang')
    if not i:
        require(data['rad']==[],'Start')
        return {}
    C,w,T=wheel(data['rad'],eta)
    angles=[]
    for k in (0,1):
        speed=32*tick(history[0]['tempo'][k])-2*sum((tick(x['winkel'][k]) for x in history[1:]),ZERO)
        delta=tick(data['winkel'][k])-tick(history[-1]['winkel'][k])
        require(speed.a>0 and delta.a>0,'Differenz')
        angles.append(delta/(K*speed))
    A,D=angles
    common=A.meet(D)
    require(common is not None and common.a>T.b,'Dauer')
    r=dict(A=A,B=D,C=C,Mitte=w,Aktiv=T,Positiv=(C.a>0 and w.a>0))
    if i==1:
        d=tick(data['feld'])-tick(history[0]['feld'])
        require(d.a>0,'Eichung')
        r['Gang']=d/A
    else:
        r['Schaetzung']=rate*D
    return r

def replay(inputs,n,e):
    history=[];answer=[];g=None
    for x in inputs:
        r=read(history,x,ONE/n,ONE/e,g)
        history.append(x)
        if 'Gang' in r:g=r['Gang']
        if r:answer.append({k:(v.pack(24) if isinstance(v,I) else v) for k,v in r.items()})
    return answer

if __name__=='__main__':
    for line in sys.stdin:
        print(json.dumps(replay(*json.loads(line)),separators=(',',':')),flush=True)

def forecast(tempo,angles):
    """Obere Grenze für den nächsten Stoss, kein späterer Eingang."""
    require(len(tempo)==2 and angles and all(len(t)==2 for t in angles),'Zeiger')
    return [32*tick(tempo[k])-2*sum((tick(x[k]) for x in angles),ZERO)
            -2*tick(angles[-1][k]) for k in (0,1)]

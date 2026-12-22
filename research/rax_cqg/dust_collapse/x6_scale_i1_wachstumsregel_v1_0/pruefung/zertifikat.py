# SPDX-License-Identifier: Apache-2.0
"""Koeffizienten unabhängig von individuellen Präparationswerten. Exakte Restschranken."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from daten import baue, Operator, tabelle, zeige, ROOT, R, Q, grad, lo, hi, zahl, Z
from functools import lru_cache

EX,EY=Q('2.2e-9'),Q('5.3e-11')
def spalte(f):
    return {i+32*j+1024*k:Q(c) for i,j,k,c in f}
def add(f,g,c):
    return {k:f.get(k,0)+c*g.get(k,0) for k in f.keys()|g.keys()}
def norm(f):return sum(map(abs,f.values()))
def formel(f):return {k:v for k,v in f.items() if grad(k)<=1}
def ab(k,x,y):
    # Kofaktor für die inverse Matrix, beide Komponenten in denselben Einheiten.
    return abs(y[k])*EX+abs(x[k])*EY
def engpass(x,y,ex,ey,u,v):
    # Antipoden auf dem Rand des Quadrats der Komponenten u und v. Die dritte ist null.
    def ungerade(f):
        def ok(k):
            i,j,l=k%32,k//32%32,k//1024
            return (1 in (u,v) or not i) and (32 in (u,v) or not j) and (1024 in (u,v) or not l)
        return sum(abs(a)for k,a in f.items() if ok(k) and grad(k)==3)
    dx,dy=ex+ungerade(x),ey+ungerade(y)
    d=abs(x[u]*y[v]-x[v]*y[u])
    return min((d-abs(y[k])*dx-abs(x[k])*dy)/ab(k,x,y) for k in (u,v))

def pruefe(typ,s):
    T,r,q,H,b,free,E,t,w,origin,status=baue(typ,s)
    assert status=='OK' and q<Q('.057')
    n=len(b)//2
    assert n==25+(s+1)//2 and len(free)==2*n-17
    op=Operator(T)
    p=op.loese(4)
    assert all(grad(k)<=4 for v in p for k in v)
    assert all(Q(norm(v),R)<rad for v,rad in zip(p,r,strict=True))
    defekte=op.normen(p)
    e=max(z/rad for z,rad in zip(defekte,r,strict=True))/(1-q)
    fehler={j:e*rad for j,rad in zip(free,r,strict=True)}
    # Polynom in den Modellkoordinaten, danach Vergleich jeder Dezimalstelle.
    z=tabelle(p,b,free,origin)
    fe=fehler[n+16],fehler[n+19]
    x,y=map(spalte,[z['w16'],z['w19']])
    ae=[d+norm(add(v,formel(v),-1))for v,d in zip((x,y),fe)]
    assert ae[0]<Q('1.04e-9') and ae[1]<Q('2.56e-11')
    assert fe[0]<Q('2.1e-23') and fe[1]<Q('4.6e-25')
    assert max(fehler.values())<Q('5.8e-20')
    rest=max(Operator(H).normen(p,False))
    assert rest<Q('7e-21')
    # X_i=w_i t_i. Alle Ungleichungen gelten direkt durch Aufnahme in die I1.5-Box.
    grenzen=[]
    for j in (8,9,10):
        low=lo(w[j],r)
        assert low>Q('6e-5')
        ht=hi(t[j],r)/low
        assert ht<590
        grenzen.append((fehler[j]+ht*fehler[n+j])/low)
    assert max(grenzen)<Q('1e-12')
    assert z['w4']==z['w5'] and z['t4']==z['t5']==z['t6']
    if s==1:assert z['w23']==z['w24'] and z['t23']==z['t24']
    for k in ['t16','t19']:assert set(spalte(z[k]))=={0}
    # Eine oder zwei reelle Nachrichten. Unbekannte Paare bei z=0, u=0 oder v=0.
    da,aw,dw=(engpass(x,y,*fe,u,v)for u,v in ((1,32),(32,1024),(1,1024)))
    assert da>Q('1.40') and aw>Q('1.42') and dw>Q('.028')
    # a=0. Sende nur den linearen x-Anteil. y wird mit dem Quotienten der D-Steigungen rekonstruiert.
    gamma=y[1]/x[1]
    rest1=abs(y[1024]-gamma*x[1024])+sum(abs(c)for k,c in y.items() if grad(k)>1 and (k//32)%32==0)+fe[1]
    assert rest1<Q('4.2e-11') and ae[0]<EX
    # Ohne Nachricht genügt das Paar bei den gegenüberliegenden D-Rändern schon zum Ausschluss.
    assert abs(x[1])-ae[0]>EX and abs(y[1])-ae[1]>EY
    def dec(a):return format(float(a),'.6g')
    print('PASS',typ,n,'Grad 1 x,y',*map(dec,ae),'Grad 4 x,y',*map(dec,fe),
          'H',dec(rest),'Variablen',dec(max(fehler.values())),'Zeiten',dec(max(grenzen)),flush=True)
    print('Untergrenzen der normierten Abweichung D,a / a,W / D,W',*map(dec,(da,aw,dw)),
          'a=0, Ein-Kanal-Fehler y',dec(rest1),flush=True)
    return z
if __name__=='__main__':
    tab=json.loads((ROOT/'Felder.json').read_bytes())
    anzeige=json.loads((ROOT/'Anzeige.json').read_bytes())
    daten=[(m,s,pruefe(m,s))for m in 'LBU' for s in (-1,1)]
    assert [dict(modus=m,s=s,felder=z)for m,s,z in daten]==tab
    assert [zeige(m,s,z)for m,s,z in daten]==anzeige
    for name in ('t16','t19'):
        assert all(z[name]==daten[0][2][name]for m,s,z in daten)
    print('PASS alle 204 Feldpolynome, sechs Familien. Zwei stetige Signale erforderlich. Bei a=0 reicht eines für die gesetzten Toleranzen.')

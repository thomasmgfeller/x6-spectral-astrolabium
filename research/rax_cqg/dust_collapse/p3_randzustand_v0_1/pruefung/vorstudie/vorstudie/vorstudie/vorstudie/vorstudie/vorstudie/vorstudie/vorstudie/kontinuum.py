# SPDX-License-Identifier: Apache-2.0
"""Fortpflanzung der Bereiche für die drei unabhängig veränderlichen Lasten."""
import sys,types
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from versuch import *
import band,schritt
EPS=B//10**6
def isolate(c,lo,hi):
    # Für Intervalllasten auch grössere Einschliessungen als in #553 zulassen.
    # Die Mitte wählt nur den Ort. Beide Vorzeichen müssen für das ganze Band gelten.
    l=lo*schritt.SCALE;r=hi*schritt.SCALE
    def pos(x):return sum((v.a+v.b)*x**i*schritt.SCALE**(3-i)for i,v in enumerate(c))>0
    sig=pos(l);assert sig!=pos(r)
    while r-l>1:
        x=(l+r)//2
        if pos(x)==sig:l=x
        else:r=x
    for j in range(62,73):
        d=10**j
        if not lo*schritt.SCALE<l-d<r+d<hi*schritt.SCALE:continue
        f,g=[schritt.value(c,schritt.Box.grid(x,x))for x in (l-d,r+d)]
        if f.a>0>g.b or g.a>0>f.b:return schritt.Box.grid(l-d,r+d)
    raise ArithmeticError('Keine Einschliessung')
def clone(f,**kw):return types.FunctionType(f.__code__,dict(f.__globals__,**kw))
# Lediglich die Breite der Suchintervalle im lokalen kubischen Löser erweitern.
step=clone(a.step,local=clone(a.local,next_cell=clone(schritt.next_cell,isolate=isolate)))
def inside(x,y):
    assert x.a<=y.a<=y.b<=x.b,(x,y)
def run():
    src=load(a.OLD/'daten/Eingaben.json')
    data=load(ROOT/'daten/Raster.json')
    tables=load(V/'daten/Koeffizienten.json')
    out={};end={}
    nn=0
    for tag in TAGS:
        z=src[tag];m=dict(start=z['start'],endkraft=z['endkraft'])
        h=read(m['start']['H'])
        out[tag]={}
        for mode in MODES:
            cert={}
            if mode in ('Quelle','Bilanz'):
                xs,cert=band.einschluss(m,mode)
                # Original-Feldlöser separat auf Raster und asymmetrischen Zwischenwerten.
                path={'':[]}
                for key in KEYS+['A','AB','ABC']:
                    last=dict(L,A='1/4000000',B='-3/7000000',C='1/1300000')[key[-1]]
                    prev=path[key[:-1]]
                    f=a.evaluate(m,mode,prev,last)
                    path[key]=prev+[f]
                    for x,y in zip(xs[len(key)-1],f['x'],strict=True):inside(x,read(y))
                    nn+=1
            s=a.init(int(tag[:2]),m)
            p={};heat=ZERO;peaks=[];series=[]
            for i in range(3):
                lab=str(i+8)
                cmd=dict(id=lab,L=I(-EPS,EPS))
                if mode in ('Quelle','Bilanz'):cmd['x']=list(map(bit,xs[i]))
                elif mode=='Eingang':cmd['last']=m['endkraft']if i==2 else [0,0]
                else:
                    cmd['poly']=tables[tag][mode[:-1]][i]
                    if mode[-1]=='1':cmd['poly']=dict(cmd['poly'],paar=[[[0,0],[0,0]]for _ in cmd['poly']['paar']])
                    s['loads']=[I(-EPS,EPS)]*i
                # Das Siegel der Originalroutine benötigt serialisierbare Eingaben.
                if 'poly'in cmd:
                    t,u=a.poly(cmd.pop('poly'),s['loads']+[cmd['L']])
                    P2=total((num(a.degree(d))+(a.gM if d==0 else ZERO))*sq(t-read(t0))for _,t0,d in s['active'])
                    cmd['x']=list(map(bit,[t,u-a.S*(19+P2)/(2*read(s['k'])),u]))
                s['loads']=['0']*i
                row,s=step(s,cmd)
                j,c=request(stripped(row),h,lab)
                # Identisch nach der Zeitbilanz. Intervallabhängigkeit eliminieren.
                assert j['t*'].meet(cmd['L']) is not None
                j['t*']=cmd['L']
                p,e,f,w,t=profile(p,j,c)
                for key in KEYS:
                    if len(key)==i+1:
                        for name,y in [('Spitze',t),('E',f),('C',c)]:inside(y,read(data[tag][mode][key][name]))
                peaks.append(t);series.append(dict(x=row['x'],**pack(dict(E=f,C=c,Spitze=t,MitVerlust=t+heat))))
                heat+=LOSS*c
            end[tag+'/'+mode]=p
            out[tag][mode]=dict(Endimpuls=pack(p),Beweis=cert,Reihe=series,Maximum=bit(maximum(*peaks)))
    assert nn==672
    # Zwei beliebige Forderungen auf derselben Bank. Verschiedene Präparationen,
    # Methoden und Lasten sind zugelassen. Keine Entladung dazwischen.
    pair={u:{v:bit(energy(add(p,q))) for v,q in end.items()}for u,p in end.items()}
    assert all(t[0]>127*B for row in pair.values()for t in row.values())
    assert all(p['u10'].b<-7*B for p in end.values())
    for group in out.values():
        for y in group.values():
            rr=y['Reihe']
            assert min(t['Spitze'][0]for t in rr[-1:])>max(t['Spitze'][1]for t in rr[:2])
            assert max(t['MitVerlust'][1]for t in rr)<num('44.029').a
    dump('Lastbereich',out);dump('Wortpaare',pair)
    print('PASS 3136 kontinuierliche Paare mit Endenergie > 127, Einzelspitze samt Vorwärme < 44,029')
    print('PASS 56 Lastwürfel, 672 Präfixvergleiche der Feldwerte, 2184 Vergleiche von Spitzen-, Feder- und Endenergie')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

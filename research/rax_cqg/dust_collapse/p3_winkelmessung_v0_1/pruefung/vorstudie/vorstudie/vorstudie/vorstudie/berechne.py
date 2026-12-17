# SPDX-License-Identifier: Apache-2.0
"""Primärtest mit Intervallgrenzen und ergänzende Kontrollen."""
import sys,itertools,types
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bereich import *
from kupplung import einzeln,paarweise
import schritt as altkern
def dump(name,d):
    data=(json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    f=HERE/'daten'/(name+'.json')
    if '--generate'in sys.argv:f.write_bytes(data)
    else:assert f.read_bytes()==data,name
def clone(f,**kw):return types.FunctionType(f.__code__,dict(f.__globals__,**kw))
def iso(c,l,r):
    # Äussere Suchfenster der alten kubischen Gleichung nur für die Probe erweitern.
    return altkern.isolate(c,-10**24 if l==-5000 else l,10**24 if r==5000 else r)
unabhaengig=clone(a.step,local=clone(a.local,next_cell=clone(altkern.next_cell,isolate=iso)))
def topologie():
    result={}
    for n in [25,26]:
        _,H,E,_=a.graph0(n)
        past=a.past(E,10)
        assert len(past)==22 and not any(i==10 for i,j in E)
        c={p:len([x for x in past if (p,x) in E])for p in past}
        assert {i:x for i,x in c.items()if x<=3}=={7:3,8:2,9:1,10:0}
        left=sorted(set(range(n))-past);options=[]
        for r in range(len(left)+1):
            for j in itertools.combinations(left,r):
                S=set(j)|past
                if any(i not in S for i,k in E if k in S):continue
                options.append(sorted(i for i in S if not any(k in S for t,k in E if t==i)))
        assert len(options)==(4 if n==25 else 6)and options[0]==[10]
        result[n]=options
    dump('Ordnung',result)
def ergaenze(v,post,p,t,u,k,h,mom):
    # Nur Diagnose. Die Zusatzkraft zum Löschen wird nie in die freie Rechnung eingespeist.
    q,_=schritt(t,u,k,h,ziel=-p['u10'],momente=mom)
    delta=-(q['w']*q['P1']+S*(19+q['P2'])/2)
    assert delta.a>0
    neu=-q['b']
    assert (neu-p['u10']+delta).zero()
    r,gewinn=einzeln(post)
    grenze=v['M']/(-v['Zeit']-v['C']/16)
    v.update(Bziel=q['b'],Vziel=neu,Mehrlast=delta,Mehrenergie=delta*(p['u*']-p['u10']+delta),
             Kritisch=grenze,Rueckgabe98=-v['Zeit']-v['M']*100/98-v['C']/16,
             GewinnPaar=gewinn,GegenRest=r['u*'],BankRest=energy(r))
    return r
def bereiche():
    out={};res={};imp={};summe=[]
    for tag,m,v,j,post,p,t,u,k,h,mom,doc in faelle():
        r=ergaenze(v,post,p,t,u,k,h,mom)
        dyn,_,_=folge(p,t,u,k,h,I(0,G.b),EP,mom)
        v.update(muZusatz=dyn['mu'])
        assert v['muZusatz'].b<num('-0.00177').a and v['muZusatz'].a>num('-0.002051').b
        assert v['alt'].b<-7*B and v['gegen'].a>0 and v['mu'].b<0
        assert v['M'].a>0 and v['Zeit'].b<0 and v['Netto'].a>num('0.000054').b
        assert v['Mehrlast'].a>num('0.0019').b and v['Mehrenergie'].a>0
        assert (v['Rueckgabe98'].b<0 if tag.startswith('26')and m!='Eingang' else v['Rueckgabe98'].a>0)
        heat=total(read(y['C'])for y in doc['Reihe'])/16
        peak=maximum(*(read(k['MitVerlust'])for k in doc['Reihe']),energy(p)+v['C']+heat)
        assert peak.b<45*B
        # Auch bei I_u=0,98 erreichen alle Präparationen den neuen Kontakt.
        assert (peak*100/98).b<63*B
        v['Spitze']=peak
        res[tag+'/'+m]=r;imp[tag+'/'+m]=p
        out.setdefault(tag,{})[m]=dict(werte=pack(v),impuls=pack(p),nachher=pack(post))
        summe.append(v)
    assert len(summe)==56
    pairs={x:{y:bit(energy(add(u,w)))for y,w in imp.items()}for x,u in res.items()}
    assert len(pairs)==56 and min(z[0]for r in pairs.values()for z in r.values())>num('68.11').b
    dump('Lastbereiche',out);dump('Paarvergleich',pairs)
    dump('Grenzen',pack({k:span(x[k]for x in summe)for k in summe[0]}))
    print('PASS 56 stetige Lastbereiche, eindeutige freie Lösung, 56 Kraftdiagnosen und 3136 Paargrenzen')
    return out
def innen(b,y):
    assert I(*b).meet(y) is not None,(I(*b),y)
def nachweis():
    assert G.a==a.gM.a and G.b==a.gM.b and bit(S)==bit(a.S)
    for f,n in [('Versuchsvorgabe','Plan'),('Zusatz','Zusatz')]:
        assert sha256((HERE/(n+'.json')).read_bytes()).hexdigest()==(HERE/(f+'.sha256')).read_text().split()[0]
    topologie()
    box=bereiche()
    ras=load(ROOT/'daten/Raster.json');rows={};z=0
    for tag,mode,H,R in cases():
        target=box[tag][mode]
        out=rows.setdefault(tag,{})[mode]={}
        for word in WORDS:
            row,s,stock=R[word];hash0=a.seal([row,s,stock])
            st=initial();peaks=[];heat=ZERO
            for i in range(1,4):
                q=word[:i]
                j,c=request(stripped(R[q][0]),H,str(7+i))
                close(j['t*'],num(L[q[-1]]));j['t*']=num(L[q[-1]])
                st,ev=gate(st,j,c,loss=ONE/16)
                assert ev['ok']
                orig=ras[tag][mode][q]
                close(energy(st['p']),read(orig['E']));close(c,read(orig['C']))
                peaks.append(read(orig['Spitze'])+heat);heat+=c/16
            p=st['p']
            for x,k in p.items():innen(target['impuls'][x],k)
            assert [(x,i)for x,y,i in s['active']]==[('7',3),('8',2),('9',1),('10',0)]
            t=[read(x)for _,x,_ in s['active']]
            k,u=read(s['k']),read(s['u'])
            v,j,post=folge(p,t,u,k,H)
            # Kontrollrechnung mit exakt dem alten Empfänger und isolierter kubischer Wurzel.
            neu,nxt=unabhaengig(s,dict(id='X',L=0,last=[0,0]))
            assert a.seal([row,s,stock])==hash0 and neu['davor']==a.seal(s)
            for x,b in zip([v['t'],v['w']/S-1,v['U']],neu['x'],strict=True):close(x,read(b))
            jj,c=request(stripped(neu),H,'X')
            for key in ['tX','uX']:close(jj.pop(key),ZERO)
            assert set(jj)==set(j)
            for x,y in j.items():close(jj[x],y)
            close(c,v['C'])
            # Exakt T_X=V_X=0 aus den Feldgleichungen. Keine neuen belegten Speicherplätze.
            lossless=initial()
            lossless.update(p=p,b2=2*(64-energy(p)))
            ideal,ok=gate(lossless,j,v['C'])
            after,ev=gate(st,j,v['C'],loss=ONE/16)
            assert ev['ok']and ok['ok']and pack(after['p'])==pack(post)
            close((after['b2']-st['b2'])/2,v['Netto']);close((ideal['b2']-lossless['b2'])/2,-v['W'])
            close(energy(post)+after['b2']/2+after['heat'],num(64))
            w=ergaenze(v,post,p,t,u,k,H,None)
            close(energy(post)-energy(w),v['GewinnPaar'])
            for x,r in post.items():innen(target['nachher'][x],r)
            for x,r in v.items():innen(target['werte'][x],r)
            assert v['mu'].b<0 and v['Netto'].a>0
            steps,q2=paarweise(post,after['b2'])
            close(q2/2+after['heat'],num(64))
            # Bei idealer vollständiger Rückgewinnung bleibt nur die Wärme je Zyklus.
            heat+=v['C']/16;peak=maximum(*peaks,energy(p)+v['C']+st['heat'])
            innen(target['werte']['Spitze'],peak)
            close(heat,after['heat'])
            N=1+(63*B-peak.b)//heat.b
            assert (peak+(N-1)*heat).b<=63*B<(peak+N*heat).a
            out[word]=dict(werte=pack(v),Schaltungen=steps,Waerme=bit(heat),Spitze=bit(peak),Zyklen=N)
            z+=1
    assert z==1512
    dump('Folgeschritte',rows)
    print('PASS 1512 Rekonstruktionen und unabhängige Folgekontakte mit 2 Energieprüfungen, 1512 ideale Schaltproben')
    print('PASS Gesamtvorrat steigt, Materialkanal 10 wird stärker belastet, alte Kopien unverändert')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    nachweis()

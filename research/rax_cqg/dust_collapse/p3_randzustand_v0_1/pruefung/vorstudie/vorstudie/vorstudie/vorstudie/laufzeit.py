# SPDX-License-Identifier: Apache-2.0
"""Einschliessungen der aktiven Laufzeit und der möglichen frei laufenden Zeitgeber."""
from pathlib import Path
import sys, json, hashlib
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import gegen
h=gegen.h
from historie import I,Q,B,ONE,ZERO,read,num,energy,sq,load,add,minimum
V=ROOT/'vorstudie'
plan=load(ROOT/'Plan.json')
assert hashlib.sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Versuchsvorgabe.sha256').read_text().split()[0]
S=10**24
def write(name,obj):
    raw=(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    f=ROOT/'daten'/(name+'.json')
    if '--generate' in sys.argv:f.write_bytes(raw)
    else:assert f.read_bytes()==raw,name
def unpack(z):
    return I(z[0]*(B//S),z[1]*(B//S))
def span(v):
    v=list(v)
    return I(min(y.a for y in v),max(y.b for y in v))
def arc(q,r,w2):
    # q und r > 0. atan(z)/z, z = omega/(q+r).
    u=q+r
    y=w2/sq(u)
    assert q.a>0 and r.a>0 and 0<y.a<=y.b<B//2
    power=ONE
    t=ZERO
    for i in range(40):
        t=t+power*((-1)**i)/(2*i+1)
        power=power*y
    return 2*(t+I(0,(power/81).b))/u
PAIRS=[tuple(map(str,plan['Sensor'][x])) for x in ['8-9','9-10']]
IDS=set(sum(PAIRS,()))
assert len(IDS)==4
def speed(P):
    return [P['t'+i]-P['t'+j]for i,j in PAIRS]
def early():
    src=load(h.a.OLD/'daten/Eingaben.json')
    boxes=load(h.ROOT/'daten/Lastbereich.json')
    results={}
    for tag in h.TAGS:
        m={k:src[tag][k]for k in ('start','endkraft')}
        H=read(m['start']['H'])
        for mode in h.MODES:
            doc=boxes[tag][mode]
            s=h.a.init(int(tag[:2]),m)
            name=tag+'/'+mode
            P={};heat=ZERO
            prev=read(m['start']['zeit']['7'])
            dur=[];dt=[];rat=[];stages=[]
            for ix,row in enumerate(doc['Reihe']):
                lab=str(8+ix)
                if ix==0:
                    assert {i for i,_,d in s['active']if d==3}>=IDS
                L=I(-B//10**6,B//10**6)
                event,s=h.a.step(s,dict(id=lab,L=L,x=row['x']))
                # Liste abgeschlossener Lasten dient bei explizitem x nur der Serialisierung.
                s['loads']=['0']*(ix+1)
                assert event['parent']==str(7+ix)
                j,C=h.request(h.stripped(event),H,lab)
                assert j['t*'].a<=L.a and j['t*'].b>=L.b
                j['t*']=L
                assert h.bit(C)==row['C']
                if ix==0:
                    v=speed(j)
                    assert all(x.a>0 for x in v)
                    for i in IDS:
                        raw=8*h.a.S*(ONE+read(row['x'][1]))*(read(row['x'][0])-read(m['start']['zeit'][i]))
                        assert (raw-j['t'+i]).zero()
                else:assert IDS.isdisjoint(event['F'])
                e=energy(P)
                P=add(P,j)
                f=energy(P)
                assert h.bit(f)==row['E']
                V0=64-heat-e
                V1=V0-C
                V2=64-heat-f-C
                heat+=C/16
                V3=64-heat-f
                assert min(V1.a,V2.a)>B
                q=[(2*z).sqrt()for z in (V0,V1,V2,V3)]
                part=[arc(q[k],q[k+1],a)for k,a in enumerate([2*C,2*energy(j),2*C*15/16])]
                stages.append(part)
                t=read(row['x'][0])
                dt.append(t-prev);prev=t
                dur.append(h.total(part));rat.append(dt[-1]/dur[-1])
            assert h.pack(P)==doc['Endimpuls']
            assert all(h.bit(x)==h.bit(y) for x,y in zip(v,speed(P)))
            d,e,g=dt;a,b,c=dur
            D=(e-d)*(c-a)-(g-d)*(b-a)
            waits={r:[y/num(r)-z for y,z in zip(dt,dur)] for r in plan['Gegenwerte']}
            assert all(w.a>0 for ws in waits.values() for w in ws)
            results[name]=dict(Feld=dt,Kontakt=dur,Faktor=rat,Abschnitte=stages,
               Vorhersage=[dt[i]-rat[0]*dur[i]for i in (1,2)],Grenze=minimum(*rat),
               Determinante=D,Frequenz=v,Wartezeit=waits,Anschluss=dict(P=P['u10'],Q=heat,V=V3))
    assert len(results)==56
    assert max(x["Vorhersage"][0].b for x in results.values())<num("-0.0129").a
    assert max(x["Vorhersage"][1].b for x in results.values())<num("-0.1707").a
    assert min(x["Grenze"].a for x in results.values())>num("2.4598").b
    return results
def encode(x):
    if isinstance(x,I):return x.pack(24)
    if isinstance(x,dict):return {k:encode(v)for k,v in x.items()}
    if isinstance(x,list):return list(map(encode,x))
    return x
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    r=early()
    for k in ('Feld','Kontakt','Faktor','Vorhersage','Frequenz'):
        print(k, [span(v) for v in zip(*(x[k]for x in r.values()))])
    print('Determinante',span(x['Determinante']for x in r.values()))
    print('Minimum über alle Bereiche',minimum(*(x['Grenze']for x in r.values())))
    write('Kontakte',encode(r))

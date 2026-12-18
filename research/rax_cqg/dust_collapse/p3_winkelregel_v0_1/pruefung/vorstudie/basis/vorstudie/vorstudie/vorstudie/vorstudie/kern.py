# SPDX-License-Identifier: Apache-2.0
"""Lokales Fortschreiben der Phasen, des Vorrats und aller Messimpulse."""
from pathlib import Path
import sys,json,hashlib
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'vorstudie')]
import laufzeit as l
h=l.h
from historie import I,Q,B,ONE,ZERO,read,num,energy,sq,load,add,total
plan=load(ROOT/'Plan.json')
assert hashlib.sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Versuchsvorgabe.sha256').read_text().split()[0]
K,beta,eta=[num(plan[k]) for k in ('Kopplung','Geschwindigkeit','Rad')]
pairs=[('t'+str(i),'t'+str(j)) for i,j in plan['Paare']]
N=plan['Schritte']
def atan_inv(x):
    s=ZERO;t=ONE/x
    for k in range(60):
        s+=t/(2*k+1)
        t=-t/(x*x)
    return s+I(0,(t/121).b)
turn=32*atan_inv(5)-8*atan_inv(239)
assert num('6.28318530717958').a<turn.a<=turn.b<num('6.28318530717959').b
free=turn-3
def enc(z,d=24):
    if isinstance(z,I):return z.pack(d)
    if isinstance(z,dict):return {k:enc(a,d) for k,a in z.items()}
    if isinstance(z,(tuple,list)):return [enc(a,d) for a in z]
    return z
def write(name,x):
    file=ROOT/'daten'/(name+'.json')
    data=(json.dumps(enc(x),ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    if '--generate'in sys.argv:file.write_bytes(data)
    else:assert data==file.read_bytes(),name
def hull(v):return l.span(v)
def meet(a,b):
    t=a.meet(b)
    assert t is not None,(a,b)
    return t
def dot(v,j):return total(v.get(i,ZERO)*x for i,x in j.items())
def dif(p):return [p[i]-p[j]for i,j in pairs]
def adjust(p,k,r):
    i,j=pairs[k]
    p[i]-=r;p[j]+=r
def dt_half(x,y,w2):
    # Arctangens der halben Phasendrehung auf einem halben Winkelweg.
    s=x+y;r=w2/(4*sq(s))
    assert r.a>=0 and r.b<B//4
    t=ONE/39
    for j in range(18,-1,-1):t=ONE/(2*j+1)-r*t
    return (t+I(0,(ONE/(41*4**20)).b))/s
def initial():
    return dict(P={},Y=[ZERO,ZERO],C=ZERO,D=ZERO,M=ZERO,W=ZERO,F=ZERO,records=[],S=ZERO)
def arrivals(row,H,n,last):
    # Definition der lokalen Schnittstelle. Keine Zeitangaben in der mechanischen Regel.
    assert row['parent']==str(n-1)
    j,C=h.request(h.stripped(row),H,str(n))
    meet(j['t*'],last);j['t*']=last
    if n==8:assert all(i in j for pair in pairs for i in pair)
    else:assert all(i not in j for pair in pairs for i in pair)
    return j,C
def advance(z,j,C,loaded=True):
    # P ist die Bank ohne Leser, R die tatsächlich belastete Bank.
    n=8+len(z['records'])
    assert 8<=n<=10
    P=z['P'];R=z.get('R',{})
    D=z['D'];M=z['M'];H=z['C'];W=z['W'];Y=z['Y'][:]
    # Mittelpunkte aus den vorgegebenen Energien. E(j) enthält auch die Gegenrotoren.
    post=add(P,j);actual=add(R,j)
    e=energy(P);f=energy(post)
    assert (dot(P,j)-dot(R,j)).zero()
    pre=64-H-e;end=64-H-f-C
    middle=64-H-C-energy(add(P,h.mul(j,ONE/2)))
    V=[pre,pre-C/4,pre-C,middle,end,end+C*45/64,end+C*15/16]
    assert min(x.a for x in V)>num('19.97').b
    w=[2*C,2*energy(j),15*C/8]
    assert min(x.a for x in w)>0
    taps=[];links=[];spares=[];drift=[W];path=[]
    left=None
    def audit(v,e0,motion,heat):
        # Wärme und Energien der Zeiger verschwinden nie aus der Bilanz.
        res=v+e0+motion+heat+D+M-64
        assert res.zero(),res
    for k,u in enumerate(V):
        vm=u+W
        assert vm.a>18*B
        spares.append(vm)
        q=(2*vm).sqrt()
        if k:
            duration=dt_half(left,q,w[(k-1)//2])
            links.append(duration)
        if n>8 and loaded:
            # Impulsabtastung mit Trägheit 2 eta je Zeigerrad.
            after=q/(ONE+eta)
            x=eta*after
            assert (q-after-x).zero() and x.a>0
            loss=q*x/2
            saved=sq(x)/(2*eta)
            assert (sq(q)/2-sq(after)/2-loss-saved).zero()
            W-=loss+saved;D+=loss;M+=saved
            taps.append(x)
            drift.append(W)
        else:after=q
        path.append(W)
        left=after
        vp=u+W
        spares.append(vp)
        meet(vp,sq(after)/2)
        if k<=2:
            base=energy(R);spring=C*k*k/4;heat=H
        elif k==3:
            base=energy(add(R,h.mul(j,ONE/2)));spring=C;heat=H
        else:
            base=energy(actual);spring=C*(6-k)*(6-k)/4;heat=H+(C-spring)/16
        audit(vp,base,spring,heat)
    H+=C/16
    idle=free/left
    step=total(links)+idle
    # Auf der Beladungsrampe 8 wächst die Differenz linear im Antriebswinkel.
    # Der erste Moment von du/q ist 1/(q_start+q_ende) bei P=0.
    if n==8:
        assert not P and not R and not taps
        live=ONE/((2*V[2]).sqrt()+(2*V[4]).sqrt())+links[4]+links[5]+idle
    else:live=step
    before=dif(actual)
    Y=[y+o*live for y,o in zip(Y,before)]
    speeds=[];jumps=[]
    assert all(0<y.a<=y.b<B for y in Y)
    if loaded:
        for k,o in enumerate(before):
            J=K*Y[k]
            shift=J*(o-2*J)
            assert J.a>0 and shift.a>0
            adjust(actual,k,J)
            W+=shift;M+=sq(J)
            drift.append(W);jumps.append(J)
            audit(V[-1]+W,energy(actual),ZERO,H)
        if n==8:
            for k,o in enumerate(dif(actual)):
                x=beta*o/(2*(ONE+beta))
                adjust(actual,k,x)
                speeds.append(x)
                D+=o*x/2;M+=sq(x)/beta
                meet(dif(actual)[k],2*x/beta)
                audit(V[-1]+W,energy(actual),ZERO,H)
    for ch in 'tu':
        assert total(v for i,v in actual.items()if i.startswith(ch)).zero()
    for name in post:
        if name[1:] not in l.IDS or name[0]!='t':assert h.bit(post[name])==h.bit(actual[name])
    assert all(x.a>0 for x in dif(actual))
    assert all(x.norm()<B for x in drift)
    finish=V[-1]+W
    assert finish.a>18*B and (finish+M+D+H+energy(actual)-64).zero()
    stamp=dict(n=n,Y=Y,O=dif(actual),S=step,S0=live,q=(2*finish).sqrt(),V=finish,M=M,D=D,
               C=H,J=jumps,P=speeds,T=taps,W=W,Freilauf=idle,Halbzeiten=links,
               kleinsteReserve=h.minimum(*spares,finish),Aenderung=hull(drift),Radlast=path,Vfrei=V,E=energy(actual))
    st=dict(P=post,R=actual,Y=Y,C=H,M=M,D=D,W=W,F=z['F']+turn,S=z['S']+step,records=z['records']+[stamp])
    assert (st['F']-turn*(n-7)).zero()
    return st
def boxes():
    src=load(h.a.OLD/'daten/Eingaben.json')
    source=load(h.ROOT/'daten/Lastbereich.json')
    for tag in h.TAGS:
        m={k:src[tag][k] for k in ('start','endkraft')}
        H=read(m['start']['H'])
        for mode in h.MODES:
            s=h.a.init(int(tag[:2]),m)
            events=[]
            for i,r in enumerate(source[tag][mode]['Reihe']):
                last=I(-B//10**6,B//10**6)
                row,s=h.a.step(s,dict(id=str(8+i),L=last,x=r['x']))
                s['loads']=['0']*(i+1)
                j,C=arrivals(row,H,i+8,last)
                assert h.bit(C)==r['C']
                events.append((read(row['x'][0]),j,C))
            yield tag+'/'+mode,events

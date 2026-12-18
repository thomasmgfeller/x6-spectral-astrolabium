# SPDX-License-Identifier: Apache-2.0
"""Mechanik aus #559 mit elastischer Restenergie und freiem Nulldurchgang."""
from pathlib import Path
import sys, json, hashlib
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'vorstudie')]
import kern as old
from kern import (I,Q,B,ONE,ZERO,read,num,energy,sq,load,add,total,h,l,K,beta,eta,
                  turn,pairs,N,enc,hull,meet,dot,dif,adjust,dt_half,initial,arrivals,boxes)
plan=load(ROOT/'Plan.json')
assert hashlib.sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Versuchsvorgabe.sha256').read_text().split()[0]
masses={k:num(i) for k,i in plan['Traegheit'].items()}
assert masses['einzeln'].norm()==0 and (masses['gekoppelt']-eta).norm()==0
def store(filename,obj):
    data=(json.dumps(enc(obj),ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    compare(filename,data)
def compare(filename,data):
    p=ROOT/'daten'/filename
    if '--generate' in sys.argv:p.write_bytes(data)
    elif p.read_bytes()!=data:raise AssertionError(filename)
def material():
    return {k:read(d['start']['H']) for k,d in load(h.a.OLD/'daten/Eingaben.json').items()}

def release(C,material_H,inertia):
    """Keine Uhr oder Kennung als Eingang. Relativkoordinate mit maximalem Hub eins."""
    assert C.a>0 and material_H.a>0 and inertia.a>=0
    m=inertia+C/(16*material_H)
    w2=(C/8)/m
    if inertia.norm()==0:w2=meet(w2,2*material_H)
    w=w2.sqrt()
    end=turn/(4*w)
    assert end.a>0 and (-w).b<0
    assert (m*sq(w)/2-C/16).zero()
    return end,w

# Aktive Bewegung und Zeiger aus #559, geändert für den Federabschluss.
def advance(z,j,C,material_H,inertia):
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
    assert min(x.a for x in V)>B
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
        assert vm.a>B
        spares.append(vm)
        q=(2*vm).sqrt()
        if k:
            duration=dt_half(left,q,w[(k-1)//2])
            links.append(duration)
        if n>8:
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
        assert vp.a>B
        spares.append(vp)
        meet(vp,sq(after)/2)
        if k<=2:
            base=energy(R);spring=C*k*k/4;heat=H
        elif k==3:
            base=energy(add(R,h.mul(j,ONE/2)));spring=C;heat=H
        else:
            base=energy(actual);spring=C*(1-num(15)*(k-4)*(8-k)/64);heat=H
        audit(vp,base,spring,heat)
    # Der letzte Teil der Federenergie wird erst beim ersten Nulldurchgang zu Wärme.
    idle,omega=release(C,material_H,inertia)
    ds=idle*left
    assert ds.a>0
    H+=C/16
    audit(V[-1]+W,energy(actual),ZERO,H)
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
    assert finish.a>B and (finish+M+D+H+energy(actual)-64).zero()
    stamp=dict(n=n,Y=Y,O=dif(actual),S=step,S0=live,q=(2*finish).sqrt(),V=finish,M=M,D=D,
               C=H,J=jumps,P=speeds,T=taps,W=W,Nachlauf=idle,Aktiv=total(links),Weg=3+ds,Feder=C,omega=omega,Halbzeiten=links,
               kleinsteReserve=h.minimum(*spares,finish),Aenderung=hull(drift),Radlast=path,Vfrei=V,E=energy(actual))
    st=dict(P=post,R=actual,Y=Y,C=H,M=M,D=D,W=W,F=z['F']+3+ds,S=z['S']+step,records=z['records']+[stamp])
    assert (st['F']-total(r['Weg'] for r in st['records'])).zero()
    return st
def projected(seq):
    """Bereich für beliebige zulässige Nachläufe. Radabgriffe exakt, Winkelarbeit über die Differenzenergie."""
    stages=[];P={};D=ZERO
    for i,(_,j,C) in enumerate(seq):
        if i:assert all(key not in j for pair in pairs for key in pair)
        u=64-D-energy(P)
        v=64-D-C-energy(add(P,h.mul(j,ONE/2)))
        P=add(P,j);w=64-D-energy(P)-C
        stages.append(dict(Vfrei=[u,u-C/4,u-C,v,w,w+C*45/64,w+C*15/16]))
        D+=C/16
    credit=total(sq(o)for o in dif(seq[0][1]))/4
    assert credit.b<num('.00019').a
    # Der ausschliesslich durch Radabgriffe bedingte Offset wird mitgeführt.
    # Ein zusätzlicher positiver Winkelrückfluss wird von späteren Abgriffen
    # mit (1+eta)^-2 gedämpft. Seine Summe ist höchstens credit.
    extra=I(0,credit.b)
    w=ZERO
    out=[]
    for (_,j,C),r in zip(seq[1:],stages[1:],strict=True):
        acc=[];freq=[2*C,2*energy(j),15*C/8]
        for k,v in enumerate(r['Vfrei']):
            before=(2*(v+w+extra)).sqrt()
            if k:acc.append(dt_half(left,before,freq[(k-1)//2]))
            w-=(v+w)*(1-ONE/sq(1+eta))
            assert (v+w).a>19*B
            left=(2*(v+w+extra)).sqrt()
        out.append((total(acc),left))
    return out

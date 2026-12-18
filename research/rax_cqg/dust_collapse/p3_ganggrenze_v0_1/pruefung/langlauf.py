# SPDX-License-Identifier: Apache-2.0
"""Aus #566, bis X48. K=None lässt den Winkelabgriff ab 10 aus."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/"basis"/"vorstudie"/"basis"/"vorstudie"))
import reichweite
from feder import *
def advance(z,j,C,material_H,K,eta):
    inertia=ZERO
    assert (K is None and len(z["records"])>=2 or K is not None and K.a>0) and eta.a>0
    # P ist die Bank ohne Leser, R die tatsächlich belastete Bank.
    n=8+len(z['records'])
    assert 8<=n<=58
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
    if n>10 and K is not None:
        trials=[o-2*K*y for o,y in zip(before,Y,strict=True)]
        if any(x.b<=0 for x in trials):
            # Die Ablesung würde den Vorwärtszweig verlassen. Kein Stoss ausgeführt.
            assert all(x.a>0 for x in before)
            return dict(Sperre=True,Davor=before,Danach=trials,S=step,Y=Y,
                        Reserve=V[-1]+W,Rueckgabe=[K*y*x for y,x in zip(Y,trials,strict=True)])
    speeds=[];jumps=[]
    assert all(0<y.a<=y.b<B for y in Y)
    for k,o in enumerate(before if K is not None else []):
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
    assert all(x.norm()<5*B for x in drift)
    finish=V[-1]+W
    assert finish.a>B and (finish+M+D+H+energy(actual)-64).zero()
    stamp=dict(Frequenz=w,Vorher=before,n=n,Y=Y,O=dif(actual),S=step,S0=live,q=(2*finish).sqrt(),V=finish,M=M,D=D,
               C=H,J=jumps,P=speeds,T=taps,W=W,Nachlauf=idle,Aktiv=total(links),Weg=3+ds,Feder=C,omega=omega,Halbzeiten=links,
               kleinsteReserve=h.minimum(*spares,finish),Aenderung=hull(drift),Radlast=path,Vfrei=V,E=energy(actual))
    st=dict(P=post,R=actual,Y=Y,C=H,M=M,D=D,W=W,F=z['F']+3+ds,S=z['S']+step,records=z['records']+[stamp])
    assert (st['F']-total(r['Weg'] for r in st['records'])).zero()
    return st

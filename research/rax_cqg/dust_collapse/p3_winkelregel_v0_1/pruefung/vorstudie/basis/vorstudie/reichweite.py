# SPDX-License-Identifier: Apache-2.0
"""Freie Kette ohne Rücksetzung nach 10. Schrittfeld nach #555."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fort import *
sys.path[:0]=[str(ROOT),str(V),str(h.ROOT.parent)]
import nachfolger as nf
from feder import ONE,energy,add,dif,eta,dt_half,pairs,total
assert nf.G.a==nf.G.b==h.a.gM.a and nf.S.a==S.a
assert hashlib.sha256((ROOT/'Dauer.json').read_bytes()).hexdigest()==(ROOT/'Dauer.sha256').read_text().split()[0]
# Hüllrechnung über die konstanten Schranken der aktiven Zeit wie in #561.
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
    assert credit.b<num('.0003').a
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

def universal(seq,H):
    times=projected(seq)
    X,Cx=times[-1][0],seq[-1][2]
    Y,C9=times[0][0],seq[1][2]
    ratio=(seq[-1][0]-seq[-2][0])/(seq[1][0]-seq[0][0])
    R=f.release(C9,H,ZERO)[0]
    q=(X+R)/((Y+R)*ratio)
    # Untere Schranke für S_i/(f S9) als gewichtetes Mittel aus
    # der Grundquote und der kleinsten Quote der Zusatzzeiten.
    r=C9/Cx
    assert r.a>B
    lo=r.sqrt()/ratio
    assert lo.a>q.b
    return dict(Fehlergrenze=q-1,Steigung=lo,T9=Y,Tneu=X,C9=C9,Cneu=Cx)
def weiter(p,load,stop=True):
    H=read(p['H']);k=read(p['k'])
    seq=[];rows=[];z=f.initial()
    for n in range(8,11):
        p,_,row,_=cell(p,ZERO,load,False,str(n))
        j,C=f.arrivals(row,H,n,num(load))
        seq.append((read(row['x'][0]),j,C));rows.append(row)
        z=advance(z,j,C,H,ZERO)
    d9=seq[1][0]-seq[0][0];rho=d9/z['records'][1]['S']
    ans=[]
    for i in range(1,9):
        name='X'+str(i)
        recent=sorted(p['active'],key=lambda t:-t[-1])
        assert [d for _,t,d in recent]==[3,2,1,0]
        t=[read(t)for _,t,_ in recent];u=read(p['u'])
        val,_=nf.schritt(t,u,k,H,last=num(load))
        x=[val['t'],val['w']/S-1,val['U']]
        row,p=h.a.step(p,dict(id=name,L=load,x=list(map(h.bit,x))))
        p['loads'][-1]=h.bit(num(load))
        assert read(row['T']).zero()and read(row['V']).zero()
        j,C=h.request(h.stripped(row),H,name)
        f.meet(j['t*'],num(load));j['t*']=num(load)
        j['u'+row['parent']]=f.meet(j['u'+row['parent']],val['mu'])
        C=f.meet(C,val['C'])
        seq.append((x[0],j,C));rows.append(row)
        out=advance(z,j,C,H,ZERO)
        if 'Sperre' in out:
            ans.append(dict(n=name,d=val['d'],C=C,**out))
            break
        z=out
        r=z['records'][-1]
        err=rho*r['S']/val['d']-1
        ans.append(dict(n=name,d=val['d'],S=r['S'],C=C,Reserve=r['kleinsteReserve'],Fehler=err))
        if stop and err.a>B//50:break
    return seq,rows,z['records'],ans

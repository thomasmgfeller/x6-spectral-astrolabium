# SPDX-License-Identifier: Apache-2.0
"""Energiehüllen bei beliebigen nichtnegativen Winkelabgriffen aus #562.
Die Radabgriffe und die Energieobergrenze bleiben explizit im Modell."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from messreihe import *
def hull(seq,d,H,e,late=None):
    P={};heat=ZERO;w=ZERO
    credit=total(sq(o)for o in f.dif(seq[0][1]))/4
    assert credit.b<num('.0003').a
    extra=I(0,credit.b)
    active=[]
    for i,(_,j,C) in enumerate(seq):
        u=64-heat-energy(P)
        v=64-heat-C-energy(f.add(P,h.mul(j,ONE/2)))
        P=f.add(P,j);z=64-heat-C-energy(P)
        heat+=C/16
        if not i:continue
        assert all(a not in j for pair in f.pairs for a in pair)
        taps=[u,u-C/4,u-C,v,z,z+C*45/64,z+C*15/16]
        freq=[2*C,2*energy(j),15*C/8];parts=[]
        ee=late if late is not None and i==len(seq)-1 else e
        eta=ZERO if not ee else ONE/ee
        for k,v in enumerate(taps):
            q=(2*(v+w+extra)).sqrt()
            if k:parts.append(f.dt_half(left,q,freq[(k-1)//2]))
            w-=(v+w)*(1-ONE/sq(1+eta))
            assert (v+w).a>50*B
            left=(2*(v+w+extra)).sqrt()
        active.append(total(parts))
    C9,Cx=seq[1][2],seq[-1][2]
    ratio=d[-1]/d[1]
    R=f.release(C9,H,ZERO)[0]
    q=(active[-1]+R)/(ratio*(active[0]+R))
    growth=(C9/Cx).sqrt()/ratio
    assert (C9-Cx).a>0 and growth.a>q.b
    return dict(FehlerBeiI0=q-1,UntergrenzeAlleI=I(q.a-B,q.a-B),Kredit=credit,Steigung=growth,
                Aktiv9=active[0],AktivX=active[-1],C9=C9,Cx=Cx)
def single(seq,d,H):
    # In jeder Folge ist allein das letzte Fenster geändert. Eichung und
    # sämtliche bis X6 gespeicherten Zustände stammen aus derselben Folge.
    pre=f.initial()
    for _,j,C in seq[:-1]:
        pre=advance(pre,j,C,H,ONE/32,ONE/8192)
    _,j,C=seq[-1]
    end1=advance(pre,j,C,H,ONE/32,ONE/8192)
    end2=advance(pre,j,C,H,ONE/32,ONE/16384)
    assert end1['records'][:-1]==end2['records'][:-1]==pre['records']
    g=safe_old(d,pre['records'])
    out={}
    for end,e in [(end1,8192),(end2,16384)]:
        z=end['records'][-1]
        mread=bound(z,len(seq)-1,ONE/32,ONE/e)
        out[str(e)]=dict(Direkt=g[0]*z['S']/d[-1]-1,Anzeige=g[1]*mread['B']/(d[-1]+2*FEHL)-1,
                         Rad=z['T'],Reserve=z['kleinsteReserve'])
    return out
def run():
    z=cases['Z']
    seq,d,H=runfield(z,Band,7)
    normal=hull(seq,d,H,8192)
    ohne=hull(seq,d,H,0)
    last=hull(seq,d,H,8192,16384)
    causal=single(seq,d,H)
    assert normal['UntergrenzeAlleI'].a>num('.02005').b
    assert last['FehlerBeiI0'].b<B//50
    assert causal['8192']['Anzeige'].a>B//50>causal['16384']['Anzeige'].b
    for n in (8192,16384):
        vals=single(*runfield(z,ZERO,7))
        m.contains(causal[str(n)]['Direkt'],vals[str(n)]['Direkt'])
    results=dict(Z7=normal,Z7ohneRad=ohne,Z7letztesFenster=last,Impulswechsel=causal,
                 Radbeitrag=normal['FehlerBeiI0']-ohne['FehlerBeiI0'])
    print('Z7',100*normal['FehlerBeiI0'], 'ohne Rad',100*ohne['FehlerBeiI0'],'letztes Fenster',100*causal['16384']['Anzeige'])
    seq,d,H=runfield(z,Band,15)
    results['Z15']=hull(seq,d,H,16384)
    print('Z15',100*results['Z15']['FehlerBeiI0'])
    assert results['Z15']['UntergrenzeAlleI'].a>B//50
    data=plan('Uebertragung.json','Uebertragung.sha256')
    times,_=alt.v.early(data['W'])
    for mult in data['m']:
        p=alt.v.state(times,num(112),112*num(mult),num('1/100'))
        seq,d,H=runfield(p,Band,13)
        b=hull(seq,d,H,16384)
        results['X13_'+mult]=b
        print('X13',mult,100*b['FehlerBeiI0'])
        assert b['UntergrenzeAlleI'].a>B//50
    write('Schranken',results)
    print('PASS untere Schranken bei zulässigen Winkelabgriffen, Einzelwechsel und Radkontrolle')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()

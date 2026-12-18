# SPDX-License-Identifier: Apache-2.0
"""Gegenbeispiele zur exakten Gleichheit auf dem bisherigen Lastwürfel."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feder import *
def trial(tag,mode,H,chain):
    def witness(key):
        seq=[]
        for i in (1,2,3):
            ev=chain[key[:i]][0]
            j,C=arrivals(ev,H,i+7,num(h.L[key[i-1]]))
            seq.append((read(ev['x'][0]),j,C))
        f=(seq[2][0]-seq[1][0])/(seq[1][0]-seq[0][0])
        (x,_),(y,_)=projected(seq)
        a,b=seq[1][2],seq[2][2]
        return dict(C9=a,C10=b,f=f,D=y-f*x,T9=x,T10=y),seq
    if mode=='Bilanz':
        def test(first,second,up):
            u=witness(first)[0];v=witness(second)[0]
            dg=u['f']-v['f']
            dc=u['C9']-v['C9'];de=u['C10']-v['C10']
            margin=u['D']-v['D']
            if up:
                assert dc.b<0<de.a and dg.a>0
                margin-=16*dg
            else:assert dc.a>0>de.b and dg.b<0
            assert margin.a>0,(tag,margin)
            return dict(paar=[first,second],links=u,rechts=v,Abstand=margin)
        return dict(fallend=test('0-+','-0-',False),steigend=test('++0','-++',True))
    if mode!='Eingang':return None
    # Äussere Hülle für die Trägheit bei gefordertem Gleichgang.
    lo=num('1.64e-6');hi=num('1.69e-6')
    out={}
    for key in ('00-','00+'):
        w,seq=witness(key)
        a,b,f,d=[w[k]for k in ('C9','C10','f','D')]
        assert a.b<b.a and f.a>B
        def defect(x):return d+release(b,H,x)[0]-f*release(a,H,x)[0]
        assert defect(lo).a>0>defect(hi).b
        left=lo.a;right=hi.b
        for _ in range(42):
            mid=(left+right)//2
            if defect(I(mid,mid)).a>0:left=mid
            else:right=mid
        L=left
        left=lo.a;right=hi.b
        for _ in range(42):
            mid=(left+right)//2
            if defect(I(mid,mid)).b<0:right=mid
            else:left=mid
        U=right
        band=I(L,U)
        assert defect(I(L,L)).a>0>defect(I(U,U)).b
        z=initial()
        for _,j,C in seq:z=advance(z,j,C,H,band)
        _,p,r=z['records']
        assert p['S'].a>0
        out[key]=dict(**w,Band=band,Links=defect(I(L,L)),Rechts=defect(I(U,U)),
            S9=p['S'],S10=r['S'],Aktiv10=r['Aktiv'],Nachlauf10=r['Nachlauf'])
    a,b=out.values()
    assert a['f'].b<b['f'].a
    # Gleicher Anfang und gleiche Trägheit implizieren dasselbe S9.
    # Schnitt ist nur notwendig. Ganzes Band jedes Zeugen auswerten.
    common=meet(a['Band'],b['Band'])
    # Gemeinsame Trägheit algebraisch aus der Differenz der Quadrate ausklammern.
    active=a['Aktiv10']-b['Aktiv10']
    tail=sq(turn)*common*(1/a['C10']-1/b['C10'])/(2*(a['Nachlauf10']+b['Nachlauf10']))
    gap=active+tail
    assert active.a>0>tail.b
    assert gap.a>0,(tag,gap)
    return dict(Lasten=out,gemeinsam=common,Aktiv=active,Nachlauf=tail,Differenz=gap)
def check(data):
    for mode in ('Bilanz','Eingang'):
        row=[v for k,v in data.items()if k.endswith('/'+mode)]
        assert len(row)==8
        if mode=='Bilanz':
            for key in ('fallend','steigend'):
                print(key,hull(x[key]['Abstand']for x in row))
        else:
            print('Eingang',hull(x['Differenz']for x in row))
            for n in ('25','26'):
                print(n,hull(v['gemeinsam']for k,v in data.items()if k.startswith(n)and k.endswith('/Eingang')))
    store('Zeugen.json',data)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    check({t+'/'+m:trial(t,m,H,c) for t,m,H,c in h.cases()if m in ('Bilanz','Eingang')})

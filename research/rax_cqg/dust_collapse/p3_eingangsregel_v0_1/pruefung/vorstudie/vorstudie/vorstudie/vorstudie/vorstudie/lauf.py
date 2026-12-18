# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import seiten
from historie import a,load,V,HERE,ROOT as V554,TAGS,MODES
from zelle import *
from bereich import faelle
from functools import lru_cache
def top(n,E,direkt):
    past=set().union(*(a.past(E,x)for x in direkt))
    assert sorted(x for x in past if all((x,y)not in E for y in past))==list(direkt)
    cnt={x:sum((x,y) in E for y in past)for x in sorted(past)}
    co={x:a.degree(c)for x,c in cnt.items()if c<=3}
    assert [co[x]for x in range(7,11)]==[-8,16,-9,1]
    return co
def start():
    ordnung=load(HERE/'daten/Ordnung.json')
    for tag,m,v,j,post,p,t,u,k,h,mom,doc in faelle():
        n=int(tag[:2]);_,_,E,_=a.graph0(n)
        tz=dict(enumerate(t,7));tz.update(seiten.seiten(tag))
        for el in ordnung[str(n)]:
            co=top(n,E,el)
            cell=Zelle(tz,u,k,h,p,co)
            if mom is not None:
                side=[(v,r) for i,v,r in zip(cell.labels,cell.c,cell.r) if i>10]
                cell.A=cell.A.meet(mom[0]+total(v*r for v,r in side))
                cell.D=cell.D.meet(mom[1]+total(v*sq(r) for v,r in side))
                assert cell.A is not None and cell.D is not None
            yield tag,m,tuple(el),cell,doc
import json,hashlib
from concurrent.futures import ProcessPoolExecutor
def speichere(name,d):
    f=ROOT/'daten'/(name+'.json')
    data=(json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    if '--generate'in sys.argv:f.write_bytes(data)
    else:assert data==f.read_bytes(),name
def packe(d):return {n:x.pack(24)for n,x in d.items()}
def profil(r):return r*r*r*(10+r*(-15+6*r)),64*r*r*r*(1-r)*(1-r)*(1-r)
def kontrolliere(c,y):
    assert y['w'].a>0 and y['w'].b<B and y['abstand'].a>0 and y['d'].b<16*B
    assert all((y['d']+r).b<16*B for r in c.r)
    # Zweite Ableitung in v ist strikt negativ. In U ist sie strikt positiv.
    gv=[S*g*(y['d']+r)for g,r in zip(c.c,c.r)]
    assert (-c.H*c.k+total(sq(g)for g in gv)*(1+ONE/(2*c.H))+sq(total(gv))).b<0
    assert (c.H-2*c.k).a>0
def gruppe(key,el):return key+'/'+'-'.join(map(str,el))
def rechnen(args):
    tag,m,el,c,doc=args
    x0,f,j=c.frei()
    N=gruppe(tag+'/'+m,el)
    valid=f['abstand'].a>0
    if not valid:assert f['abstand'].b<0
    D=total(read(v['C'])for v in doc['Reihe'])/16
    E=energy(c.P);R=64-E-D
    assert R.a>18*B
    f['vor']=c.P['u10'];f['nach']=c.P['u10']+f['mu']
    f['Anteil']=f['mu']/(-f['vor'])
    f['W']=dot(c.P,j)+energy(j)
    f['Netto']=-f['W']-f['C']/16
    f['Reserve']=R-maximum(ZERO,f['W'])-f['C']
    base=dict(zulaessig=valid,schicht=dict(zip(map(str,c.labels),[round(x.mid()/B)for x in c.c])),
              frei=packe(f),Vorrat=R.pack(24))
    if valid:
        kontrolliere(c,f)
        assert f['Reserve'].a>B and f['nach'].b<0 and not f['mu'].zero()
        assert not f['Netto'].zero(),(N,f['Netto'])
    for factor in [1,4]:
        box,lip=c.kontraktion(factor)
        end=c.fest(ONE,ZERO,factor,box,12)
        y=c.bilanz(end,ONE,ZERO,factor,x0)
        y['Anteil']=y['Impuls']/(-f['vor'])
        info=base[str(factor)]=dict(lip=I(lip,lip).pack(24)[1])
        if not valid:
            info['Diagnose']=packe({z:y[z] for z in ['d','v','U','mu','abstand']})
            continue
        kontrolliere(c,y)
        # Durchgehende Intervallkontrolle. Jede Teilstrecke liegt in genau einer Hälfte.
        werte=[]; rueck=[]
        def strecke(l,r,heat,depth=0):
            s0,h0=profil(l);s1,h1=profil(r)
            s=join(s0,s1);h=span([h0,h1])
            x=c.fest(s,h,factor,box,5)
            z=c.bilanz(x,s,h,factor,x0)
            D1=heat+(h0-h1)*z['C']/16 if l.a>=B//2 else heat
            stand=R-z['Last']-s/16-join(heat,D1)
            if stand.a<=B or z['abstand'].a<=0:
                assert depth<10,(N,factor,l,r,stand,z['abstand'])
                mid=(l+r)/2
                b=strecke(l,mid,heat,depth+1)
                return strecke(mid,r,b,depth+1)
            kontrolliere(c,z)
            if r.b<=B//2:rueck.append((h1-h0)*z['C']/16)
            werte.append((stand,z['abstand'],z['w'],z['C']))
            return D1
        heat=ZERO
        for i in range(16):heat=strecke(num(i)/16,num(i+1)/16,heat)
        # Vorzeichen über den gesamten Eingangsbereich, nicht nur am Mittelpunkt.
        y['Federwaerme']=heat;y['Netto']=-y['Last']-ONE/16-heat
        y['Endvorrat']=R+y['Netto']
        assert y['mu'].a>0 and y['Rest'].b<0 and not y['Netto'].zero(),(N,factor,y['Netto'])
        assert y['Feld'].a>0
        assert y['Endvorrat'].a>B
        for key,group in zip(['Vorratband','Abstandband','Gewichtband','Federband'],zip(*werte)):
            y[key]=span(group)
        # Gespiegelter Programmweg im noch offenen Kontakt. Die Dämpfung betrifft
        # wieder die fallende h-Flanke, diesmal die andere Hälfte des Vorlaufs.
        y['Resetverlust']=2*ONE/16+heat+total(rueck)
        assert y['Resetverlust'].a>num('0.125').b
        assert (y['Vorratband']-y['Resetverlust']).a>B
        info.update(Teilintervalle=len(werte),Ende=packe(y))
    return N,base
def run(jobs):
    assert hashlib.sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Versuchsvorgabe.sha256').read_text().split()[0]
    with ProcessPoolExecutor(max_workers=jobs)as pool:
        data=dict(pool.map(rechnen,start(),chunksize=4))
    assert len(data)==280
    speichere('Bereiche',data)
    print('PASS 280 Eingangsbereiche, zwei Wirkungsskalen, gekoppelte Hubzweige, Wärme und Reserve')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run(int(sys.argv[1]))

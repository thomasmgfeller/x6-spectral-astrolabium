"""Exakter kausaler Testkern für zwei Innengeburten mit markiertem Staubträger."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

PARENT=(0,0,1,3,3)
TIP=(3,4)


def bitids(mask,n):
    return [i for i in range(n) if mask>>i&1]


def tiefe(poset):
    def height(i):
        return 1+max((height(j) for j in bitids(poset[i],len(poset))),default=0)
    return tuple(height(i) for i in range(len(poset)))


def schritt(poset,spitze,p):
    """Volle Vergangenheit D eines neuen Ereignisses; reeller Markovkern."""
    n=len(poset)
    for d in range(1<<n):
        members=bitids(d,n)
        if any(poset[i]&~d for i in members):continue
        maxima=d
        for i in members:maxima &= ~poset[i]
        for mark in (False,True):
            forced=(1<<spitze) if mark else 0
            if forced & ~d:continue
            pr=p**((maxima & ~forced).bit_count())*(1-p)**(n-len(members))/2
            yield d,mark,pr


def raw_closure(poset,sources):
    """Von rohen Anknüpfungen mit Graphensuche rückwärts über die alten Kanten."""
    stack=list(sources);erreicht=set()
    while stack:
        i=stack.pop()
        if i not in erreicht:
            erreicht.add(i)
            stack.extend(bitids(poset[i],len(poset)))
    return sum(1<<i for i in erreicht)


def direkt(poset,spitze,p):
    n=len(poset); out=Counter()
    coin={k:[p**m.bit_count()*(1-p)**(k-m.bit_count()) for m in range(1<<k)]
          for k in (n,n+1)}
    for m1,m2 in product((False,True),repeat=2):
        for u,w in enumerate(coin[n]):
            d1=raw_closure(poset,bitids(u,n)+([spitze] if m1 else []))
            mitte=poset+(d1,)
            for v,w2 in enumerate(coin[n+1]):
                d2=raw_closure(mitte,bitids(v,n+1)+([n if m1 else spitze] if m2 else []))
                out[d1,d2,m1,m2]+=w*w2/4
    return out


def folge(poset,spitze,p):
    out=Counter()
    for d1,m1,v in schritt(poset,spitze,p):
        zweite=tuple(schritt(poset+(d1,),len(poset) if m1 else spitze,p))
        assert sum(x[2] for x in zweite)==1
        for d2,m2,w in zweite:out[d1,d2,m1,m2]=v*w
    return out


def bericht(poset,start,d1,d2,k1,k2):
    n=len(poset)
    voll=poset+(d1,d2)
    # Ein gespeicherter Puls kann an beiden Schnitten alte Kanten weiter benutzen.
    signal={start}
    tipp=start
    uhr=list(tiefe(poset))
    for j,(d,mark) in enumerate([(d1,k1),(d2,k2)],n):
        vergangen=bitids(d,j)
        if signal.intersection(vergangen):signal.add(j)
        uhr.append(1+max((uhr[i] for i in vergangen),default=0))
        if mark:
            assert tipp in vergangen
            vorher=[int(i==tipp) for i in range(j)]
            nachher=vorher+[0];nachher[tipp]-=1;nachher[j]+=1
            assert sum(vorher)==sum(nachher)==1 and min(nachher)==0
            tipp=j
    assert tipp==(n+1 if k2 else n if k1 else start)
    assert tuple(uhr)==tiefe(voll)
    assert signal=={start}|{i for i in (n,n+1) if voll[i]>>start&1}
    return uhr,signal,tipp


def umnummerieren(d,perm):
    return sum(1<<perm[i] for i in bitids(d,len(perm)))


def vergleich_archiv(vier,paths):
    import extension as ex
    d,res,w,cat=ex.load_inputs();reps,bycode,_,_=ex.marked_three(d,res,w)
    good={}
    for key,ranks in cat['ranks_pure_free_mixed'].items():
        if ranks[0] or ranks[2]:continue
        edges=[e for i,e in enumerate(ex.SEVEN) if int(key)>>i&1]
        for natural in ex.natural_masks(edges):good[natural]=int(key)
    lookup={r['code']:r['end'] for r in paths}
    check={}
    for d1,_,_ in schritt(PARENT,3,F(1,2)):
        code=1564+sum(1<<(6*i+5) for i in bitids(d1,5))
        e1=lookup.get(code)
        for d2,_,_ in schritt(PARENT+(d1,),3,F(1,2)):
            if (d1,d2) in check:continue
            dag=PARENT+(d1,d2)
            edges=[(i,j) for j,pre in enumerate(dag) for i in bitids(pre,7)]
            natural=sum(1<<i for i,e in enumerate(ex.SEVEN) if e in edges)
            admissible=good.get(natural)
            # Derselbe Viermarken-Träger wie im 928-Spalten-Test.
            for v in range(3,7):
                raw=sum(1<<(6*(i-int(i>v))+j-int(j>v)) for i,j in edges if i!=v and j!=v)
                if raw not in bycode:admissible=None;break
            check[d1,d2]=(e1,admissible)
    return check


def kerntest(vier,paths):
    support=vergleich_archiv(vier,paths)
    out={}
    swap=(0,1,2,4,3,5,6)
    for p in (F(1,3),F(2,3)):
        statistik=Counter();raws={};counts={}
        for tip in TIP:
            direct=direkt(PARENT,tip,p)
            successive=folge(PARENT,tip,p)
            assert sum(direct.values())==1 and direct==successive
            raws[tip]=direct
            marginal=Counter()
            swaps=0
            for (d,e,m,k),pr in direct.items():
                marginal[d,m]+=pr
                clock,pulse,end=bericht(PARENT,tip,d,e,m,k)
                if not (e>>5&1):
                    # Zwei zeitlich vertauschbare Geburtslabels, einschliesslich ihrer Materiemarken.
                    assert direct[(e,d,k,m)]==pr
                    clock2,pulse2,end2=bericht(PARENT,tip,e,d,k,m)
                    tr=lambda i: 11-i if i in (5,6) else i
                    assert end2==tr(end) and pulse2=={tr(i) for i in pulse}
                    assert all(clock[i]==clock2[tr(i)] for i in range(7))
                    swaps+=1
                et,ft=support[d,e]
                for name,ok in [('N14_im_Archiv',et is not None),('N14_A',et==1790),
                                 ('N14_B',et==5374),('beide_Stufen_im_Viermarkentraeger',et is not None and ft is not None),
                                 ('Puls_an_Beiden',{5,6}<=pulse),('Puls_nur_bei_zweiter_Geburt',5 not in pulse and 6 in pulse),
                                 ('Ladung_auf_neuer_Marke',end in (5,6))]:
                    if ok:statistik[name]+=pr/2
            assert marginal=={(d,m):w for d,m,w in schritt(PARENT,tip,p)}
            counts[tip]=(len(direct),swaps)
        for (d,e,m,k),v in raws[3].items():
            assert raws[4][umnummerieren(d,swap),umnummerieren(e,swap),m,k]==v
        # Auch eine beliebige Umbenennung aller alten Marken transportiert den ganzen Kern.
        perm=(2,4,0,1,3,5,6);alt=[0]*5
        for i,d in enumerate(PARENT):alt[perm[i]]=umnummerieren(d,perm)
        for tip in TIP:
            andere=folge(tuple(alt),perm[tip],p)
            assert len(andere)==len(raws[tip])
            for (d,e,m,k),v in raws[tip].items():
                assert andere[umnummerieren(d,perm),umnummerieren(e,perm),m,k]==v
        assert statistik['N14_A']==0 and statistik['N14_B']>0 and statistik['Puls_nur_bei_zweiter_Geburt']>0
        assert 0<statistik['beide_Stufen_im_Viermarkentraeger']<1
        out[str(p)]={**{k:str(v) for k,v in sorted(statistik.items())},'N14_A':'0',
                     'Zustaende_je_Anfangsspitze':dict((str(k),list(v)) for k,v in counts.items())}
    return out

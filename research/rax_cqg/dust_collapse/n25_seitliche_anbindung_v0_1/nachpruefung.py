"""Exact audit of the surviving equations at the enlarged raw-clock radius."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

from quellen.brueche import I
from pruefen import (DOMAIN, LAYER, TAG, ROOT, coefficients, ideals, inputs, mask, members)


def sq(x):
    lo = 0 if x.l <= 0 <= x.h else min(x.l*x.l,x.h*x.h)
    return I(lo,max(x.l*x.l,x.h*x.h))


def sqrt_box(x):
    assert x.l>0
    grid=10**15
    def down(v):
        return F(isqrt((v*grid**2)//1),grid)
    return I(down(x.l),down(x.h)+F(1,grid))


def first_row(k, y):
    K = sum(k.values())
    moment = sum((w*y[i] for i,w in k.items()), I())
    c = 19+sum((w*sq(y[i]) for i,w in k.items()), I())
    return K,moment,c


def direction_test(k,y):
    """Every causally admissible first zero has negative incoming first moment."""
    K,m,c = first_row(k,y)
    if K == 0:
        return m.l>0
    if K>=0:
        return False
    disc=sq(m)-K*c
    if disc.l<=0:
        return False
    smaller = (m+sqrt_box(disc))/K
    return smaller.h<=max(y[i].l for i in k)


def probe_light(graph,state,p,q):
    # The choice of this path was exploratory. Only free clocks are perturbed.
    change={15:-1,16:-1,17:-1,19:1,20:-1,21:1,22:1}
    mids=[(F(lo)+F(hi))/2 for lo,hi in state['rohe_Uhren']]
    k=coefficients(graph,p)
    h=coefficients(graph,q,p)
    def rows(z):
        y=[v + change.get(i,0)*z/1024 for i,v in enumerate(mids)]
        K,m,c=first_row(k,y)
        disc=sq(m)-K*c
        assert K<0 and disc.l>0
        t=(m-sqrt_box(disc))/K
        N=sum(h.values())+1
        assert N
        s=(t+sum((w*y[i] for i,w in h.items()),I()))/N
        gap=min([s.l-t.h]+[t.l-y[i].h for i in p]+[s.l-y[i].h for i in q]+
                [y[j].l-y[i].h for i,j in graph])
        assert gap>0
        D=19+sq(s-t)+sum((w*sq(s-y[i]) for i,w in h.items()),I())
        return t,s,D,gap
    t,s,_,gap=rows(I(0,1))
    left,right=rows(I(0))[2],rows(I(1))[2]
    assert left.l>0 and right.h<0
    return dict(P=sorted(p),Q=sorted(q),U=[],Aenderung_in_Einheiten_1_1024=change,
                Uhr_a=t.data(),Uhr_b=s.data(),Uhrabstand_unten=str(gap),
                D_b_bei_0=left.data(),D_b_bei_1=right.data(),
                Aussage='Zwischenwertsatz fuer D_a=D_b=G_b=0. G_a ist strikt positiv.')


def main():
    data=json.loads((ROOT/'zusatz_1024.json').read_bytes())
    graph,states=inputs()
    pre=[mask(i for i,j in graph if j==k) for k in range(23)]
    filters=[DOMAIN^p for p in ideals(pre)]
    output={}
    for side,block in data['Zweige'].items():
        y=[I(F(lo)-F(1,1024),F(hi)+F(1,1024)) for lo,hi in states[side]['rohe_Uhren']]
        remaining=[]
        ruled_out=[]
        for p,q,link,multiplicity in block['Offene_Klassen']:
            P=set(members(p))
            row=coefficients(graph,P)
            assert link==1 and direction_test(row,y)
            assert P <= set(members(pre[21]))  # No direct input from a line incomparable with 21.
            Usets=[u for u in filters if not (u & (p|TAG)) and
                   all(P<=set(members(pre[j])) for j in members(u)) and
                   LAYER[min(4,(u&q).bit_count())]==link]
            assert len(Usets)==multiplicity
            for u in sorted(Usets):
                h={j:LAYER[min(4,(u&pre[j]).bit_count())] for j in members(u)}
                record=dict(P=sorted(P),Q=list(members(q)),U=list(members(u)),k_aj=h)
                if all(w>=0 for w in h.values()):
                    ruled_out.append(record)
                else:
                    remaining.append(record)
        output[side]=dict(G_a_strikt_positiv=ruled_out,Verbleibend=remaining)
    light=data['Zweige']['light']['Offene_Klassen']
    assert len(light)==1
    p,q,k,_=light[0]
    assert k==1
    output['Zwischenwertzeuge']=probe_light(graph,states['light'],set(members(p)),set(members(q)))
    return output


if __name__=='__main__':
    import argparse
    if not __debug__:
        raise SystemExit('Ohne -O starten')
    parser=argparse.ArgumentParser()
    parser.add_argument('--erzeugen',action='store_true')
    args=parser.parse_args()
    out=(json.dumps(main(),ensure_ascii=False,indent=2)+'\n').encode()
    target=ROOT/'Nachpruefung.json'
    if args.erzeugen:
        target.write_bytes(out)
    elif target.read_bytes()!=out:
        raise SystemExit('Abweichende Nachprüfung')
    print('PASS · Uhrbilanz des Seitenpfads und Zwischenwertzeuge')

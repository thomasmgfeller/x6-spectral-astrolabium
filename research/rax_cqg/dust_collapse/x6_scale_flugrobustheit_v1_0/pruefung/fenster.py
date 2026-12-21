# SPDX-License-Identifier: Apache-2.0
"""Exakte Freigabefenster, Ränge und Defekte der unveränderten Modelle."""
from fractions import Fraction as F
from itertools import product
from math import sqrt
from bilanz import einheit, eingeschraenkt
from flug import g
from mechanik import Jet,tj
import anflug

def grenzen(c,neu):
    # z=cu-1/8+eps. Eintritt und Austritt jeweils bei voller Freigabe.
    if neu:
        return max(c/2-F(11,16),-F(5,64),F(17,32)-F(11,16)*c),min(c/4-F(9,64),F(5,32)-c/16)
    return max(c/2-F(9,16),-F(1,16),F(5,8)-F(11,16)*c),min(c/4-F(3,16),F(1,8)-c/16)

def pruefe(c,eps,neu):
    z=lambda u:c*u-F(1,8)+eps
    if neu:
        links,vor,nach,start,ende=F(-13,16),F(-17,64),F(-13,64),F(1,32),F(13,32)
    else:
        links,vor,nach,start,ende=F(-11,16),F(-5,16),F(-3,16),F(0),F(1,2)
    abstand=(z(F(-1,2))-links,vor-z(F(-1,4)),z(0)-nach,
             start-z(F(1,16)),z(F(11,16))-ende)
    l,h=grenzen(c,neu)
    assert (min(abstand)>=0)==(l<=eps<=h)
    return abstand

def alt():
    # Ungestörte F-Branche in der vollen Maske. Nur die X-Stufe bestimmt
    # den neuen Zeiger. Die geglättete Stufe aus #590 trägt 3/2 bei.
    data=[]
    for i in (-2,-1,0,1,2):
        c=1+i/1024
        h=sqrt(c*c+3)/2
        def integral(n):
            def f(j):
                d=1+g(j/n)
                return d/sqrt(d*d+c*c-1)
            return sum(f(j)*(1 if j in (0,n) else 2 if j%2==0 else 4) for j in range(n+1))/(48*n)
        assert abs(integral(512)-integral(256))<1e-12
        ux=-13/32/c+integral(512)
        d=-11/32-h*ux
        assert abs(2*(h*h-1)-(c*c-1)/2)<1e-14
        if i:assert h!=1 and abs(d)>1e-5
        data.append(dict(c=c,Delta=round(d,11),Tempo=round(h,11),Fehler_bei_Wiederbereitschaft=round(d+h-1,11)))
    # Z: Widerlegung des geforderten konstanten Schalters schon in der
    # zweiten Rampe. Die erste Rampe speichert b=eps-59(c-1)/64.
    ztests=[]
    for c in (F(255,256),F(257,256)):
        bm=-F(59,64)*(c-1)
        u=-F(49,64)
        z=c*u-F(1,8)-bm/2
        # h=1/2, h'=14, h''=0, eps=0. Teste U=1, b'=0.
        assert anflug.fenster(Jet(z)).v==1 and abs(bm)<F(1,16)
        el,p,E=anflug.auswertung([tj(u,1),tj(z,c-14*bm),tj(bm)])
        assert el[2]==14*(1-c) and p[1]==c
        assert E==2+c*c/2
        ztests.append(dict(c=str(c),Lage=str(bm),EL_b=str(el[2])))
    return data,ztests

def run():
    rows=['c;epsilon;R;R_plus;u_ein_R_plus;u_aus_R_plus;u_Leser']
    count=[0,0]
    for i,j in product(range(-16,17),repeat=2):
        c,e=1+F(i,128),F(j,256)
        valid=[int(min(pruefe(c,e,k))>=0) for k in (False,True)]
        count=[a+b for a,b in zip(count,valid)]
        rows.append(';'.join(map(str,(c,e,*valid,(F(5,32)-e)/c,(F(17,32)-e)/c,(F(3,4)-e)/c))))
    assert count==[663,1089]
    # Alle Abstände sind affin, daher genügt die Prüfung der vier Ecken.
    vals=[pruefe(c,e,True) for c,e in product([F(7,8),F(9,8)],[-F(1,16),F(1,16)])]
    margin=[min(row[k] for row in vals) for k in range(5)]
    assert margin==[F(1,16),F(1,64),F(1,64),F(3,128),F(1,128)]
    assert F(3,32)/F(9,8)==F(1,12)
    assert F(11,16)-F(19,32)/F(7,8)==F(1,112)
    assert (F(5,8)/F(7,8))==F(5,7)>F(11,16)
    assert F(13,16)/F(7,8)==F(13,14)
    for neu,low,high in [(False,F(10,11),F(9,8)),(True,F(17,22),F(11,8))]:
        assert all(min(pruefe(c,F(0),neu))==0 for c in (low,high))
    for c in [F(19,22),F(5,4)]:
        assert min(min(pruefe(c,e,True)) for e in (F(-1,16),F(1,16)))==0
    # Stückweise linearer Querschnitt bei R; Fläche bezogen auf die Box.
    pts=[F(7,8),F(1),F(9,8)]
    widths=[]
    for c in pts:
        l,h=grenzen(c,False)
        assert -F(1,16)<=l<=h<=F(1,16)
        widths.append(h-l)
    fraction=sum((pts[i+1]-pts[i])*(widths[i]+widths[i+1])/2 for i in range(2))/(F(1,4)*F(1,8))
    assert fraction==F(5,8)
    rank={}
    for n,idx in [('festes_epsilon',[0,1,2,3,4,5,6,7,9]),('freies_epsilon',range(10))]:
        dim,r,k,m=eingeschraenkt([einheit(10,i,4 if i==7 else 1) for i in idx])
        assert m==10
        rank[n]=dict(Dimension=dim,Rang=r,Nullitaet=k,Mindestzahl_Paare=m//2)
    f,z=alt()
    return dict(F=f,Z=z,R_Raster=count[0],R_plus_Raster=count[1],Rasterpunkte=len(rows)-1,
                Flaechenanteil_R=str(fraction),R_plus_Ortsreserven=list(map(str,margin)),
                R_plus_Zeitreserve_Austritt='1/112',Rang=rank),('\n'.join(rows)+'\n').encode()


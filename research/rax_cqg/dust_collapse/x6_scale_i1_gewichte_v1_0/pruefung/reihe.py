# SPDX-License-Identifier: Apache-2.0
"""Univariate Reihen mit ganzzahliger Rechnung im normierten Parameter u.
Keine Auswertung eines Präparationspunkts, keine Eingabe von Lösungsdaten.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from entwurf import *
from math import lcm
def mul(a,b):
    h=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): h[i+j]+=x*y
    return h
def werk(T,grad,scale):
    # c_ij = a_ij/D, v_j = p_j/scale. Das zusätzliche Symbol -1 steht für u.
    D=lcm(*(c.denominator for row in T for c in row.values()))
    a=[[(k,int(c*D)) for k,c in row.items()] for row in T]
    def bild(p):
        u=p+[[0,scale]]
        prod={():[scale**2]}
        for r in a:
            for k,c in r:
                if k not in prod:
                    prod[k]=mul(u[k[0]],u[k[1]] if len(k)==2 else [scale])
        val=[]
        for row in a:
            v=[0]*(2*grad+1)
            for k,c in row:
                for i,h in enumerate(prod[k]):v[i]+=c*h
            val.append(v)
        return val
    def runde(b):
        den=D*scale
        return [[(2*z+den)//(2*den)for z in row[:grad+1]]for row in b]
    def rest(p,b):
        return [Q(sum(abs(c-(p[j][k]*D*scale if k<=grad else 0))for k,c in enumerate(row)),D*scale**2)for j,row in enumerate(b)]
    return bild,runde,rest
def tafel(T,r,q,g=8,a=72,anz=24):
    unit=10**a
    bild,runde,rest=werk(T,g,unit)
    u=[[0]*(g+1)for row in T]
    for k in range(1,anz+1):
        v=runde(bild(u))
        if u==v:break
        u=v
    err=rest(u,bild(u))
    assert all(Q(sum(map(abs,v)),unit)<t for v,t in zip(u,r,strict=True))
    loss=max(e/t for e,t in zip(err,r,strict=True))/(1-q)
    return u,loss,k,err

def enger(T,r,loss,defekt):
    # Fehlerfortpflanzung mittels Eintragsmajorante, nach oben gerundet.
    from math import ceil
    unit=10**112
    e=[ceil(unit*loss*x)for x in r]
    mat=[]
    for row in T:
        line=[Q(0)]*len(T)
        for k,c in row.items():
            ids=[j for j in k if j>=0]
            if len(ids)==1:line[ids[0]]+=abs(c)
            if len(ids)==2:
                i,j=ids
                line[i]+=abs(c)*r[j];line[j]+=abs(c)*r[i]
        mat.append([ceil(unit*x)for x in line])
    for _ in range(20):
        e=[min(old,ceil(z*unit)+ceil(Q(sum(h*v for h,v in zip(row,e,strict=True)),unit)))
           for row,z,old in zip(mat,defekt,e,strict=True)]
    return [Q(v,unit)for v in e]

def zertifikat(T,grad=10,stellen=112,anz=42):
    r=propose(T)
    assert min(r)>0
    info=[bounds(v,r)for v in T]
    q=max((y+2*z)/x for (_,y,z),x in zip(info,r,strict=True))
    bild=max(sum(h)/x for h,x in zip(info,r,strict=True))
    assert q<Q('.496') and bild<Q('.801')
    u,verlust,k,defekt=tafel(T,r,q,grad,stellen,anz)
    fehler=enger(T,r,verlust,defekt)
    return r,q,bild,u,fehler,k


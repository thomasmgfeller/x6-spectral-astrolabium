# SPDX-License-Identifier: Apache-2.0
"""Numerische Gegenrechnung am freien Kontakt und an beiden gekoppelten Enden.

Die drei neuen Feldvariablen werden gemeinsam aus der Stationarität bestimmt.
Die Rechnung verwendet keine neuen Ergebnisintervalle oder Startwerte daraus.
Auch algebraische Lösungen mit verletzter Elternzeit werden für den getrennten
Vergleich ausgegeben. Die Gleitkommaprobe ist kein Eindeutigkeitsnachweis.
"""
import sys
from math import fsum
from pathlib import Path

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from seiten import seiten
import historie as h

S=786361718748578919257229775609/(2*10**32)
G=3/2**40

def wert(x):
    return (x.a+x.b)/(2*h.B)

def forme(n):
    """Die aktiven Gewichte direkt aus der jeweils vereinigten Vergangenheit."""
    _,_,E,_=h.a.graph0(n)
    for eltern in h.load(h.HERE/'daten/Ordnung.json')[str(n)]:
        past=set().union(*(h.a.past(E,i) for i in eltern))
        coeff={}
        for a in sorted(past):
            d=sum((a,b) in E for b in past)
            if d<4:
                coeff[a]=(1,-9,16,-8)[d]+(G if a==10 else 0.)
        assert 10 in eltern and set(eltern)<=coeff.keys()
        yield tuple(eltern),coeff

def loese(A,f):
    # Newton-Korrektur mit Zeilenpivotisierung.
    m=[row+[-x] for row,x in zip(A,f,strict=True)]
    for j in range(3):
        i=max(range(j,3),key=lambda b:abs(m[b][j]))
        m[i],m[j]=m[j],m[i]
        p=m[j][j]
        assert abs(p)>1.e-9
        m[j]=[x/p for x in m[j]]
        for i in range(3):
            if i!=j:
                v=m[i][j]
                m[i]=[a-v*b for a,b in zip(m[i],m[j],strict=True)]
    return [row[-1] for row in m]

def probe(k,H,u,edges,Pt,Pu,Pg,factor):
    # Zur Konditionierung d=1+u+x und U=u+z. Die Ableitungen nach
    # (x,v,z) sind dieselben wie nach (d,v,U). Mit Psi/Lambda rechnen.
    inv=1/(factor*H) if factor else 0.
    x,v,z=0.,u,0.
    for _ in range(12):
        d=1+u+x
        w=S*(1+v)
        p=k*(z-x)
        mu=H*z
        q=k*(u+z-v)
        f=[p,q-19*S/2,mu-p-q]
        D=[[-k,0.,k],[0.,-k,k],[k,k,H-2*k]]
        # Einziger nichtverschwindender zweiter Kontaktterm ist die
        # gemischte Ableitung nach d und v. Der Gegenzweig wird mitvariiert.
        contacts=[]
        for c,r,old,direct in edges:
            y=d+r
            a=-c*w
            b=-c*S*y
            f[0]+=a*y
            f[1]+=b*y/2
            D[0][0]+=a
            D[0][1]+=b
            D[1][0]+=b
            if factor:
                l=k if direct else 0.
                contacts.append((a*y+(p if direct else 0.),a-l,b,l,-c*S))
        if factor:
            recoil=tuple(-fsum(vals) for vals in zip(*contacts))
            for P,(j,jd,jv,ju,jdv) in zip([e[2] for e in edges]+[Pt],contacts+[recoil],strict=True):
                grad=(jd,jv,ju)
                post=(P+j)*inv
                for a in range(3):
                    f[a]+=post*grad[a]
                    for b in range(3):
                        D[a][b]+=inv*grad[a]*grad[b]
                D[0][1]+=post*jdv
                D[1][0]+=post*jdv
            f[2]+=inv*H*(Pu-Pg+2*mu)
            D[2][2]+=2*inv*H*H
        if max(map(abs,f))<2.e-13:
            break
        dx,dv,dz=loese(D,f)
        x+=dx
        v+=dv
        z+=dz
    else:
        raise ArithmeticError('Newton-Schritt nicht konvergiert')

    # Eigenständige Kontrolle der drei partiellen Ableitungen am Ergebnis
    # aus der skalaren Wirkung mittels komplexer Schritte.
    def wirkung(d,v,U):
        w=S*(1+v)
        e=U+1-d
        g=H*(U-u)**2/2-k*(e*e+(U-v)**2)/2-19*w/2
        J=[]
        for c,r,old,direct in edges:
            g-=w*c*(d+r)**2/2
            J.append(-c*w*(d+r)+(k*e if direct else 0.))
        if not factor:
            return g
        m=H*(U-u)
        bank=(Pu+m)**2+(Pg-m)**2+(Pt-sum(J))**2
        bank+=sum((j+edge[2])**2 for j,edge in zip(J,edges,strict=True))
        return g+inv*bank/2

    y=(d,v,u+z)
    assert d>0 and 0<w<1
    for i in range(3):
        t=list(y)
        t[i]+=1.e-20j
        assert abs(wirkung(*t).imag/1.e-20)<1.e-10
    return (*y,mu)

def raster():
    forms={n:list(forme(n)) for n in (25,26)}
    for tag,mode,H0,cases in h.cases():
        n=int(tag[:2])
        side=seiten(tag)
        for word in h.WORDS:
            row,state,stock=cases[word]
            t={int(i):h.read(v) for i,v,_ in state['active']}
            assert set(t)=={7,8,9,10}
            t.update(side)
            k=wert(h.read(state['k']))
            H=wert(H0)
            u=wert(h.read(state['u']))
            P={int(i):wert(h.read(v)) for i,v in stock['t'].items()}
            M={int(i):wert(h.read(v)) for i,v in stock['u'].items()}
            Pt=-fsum(P.values())
            Pg=-fsum(M.values())
            for eltern,C in forms[n]:
                edges=[(c,wert(t[10]-t[i]),P.get(i,0.),i==10) for i,c in C.items()]
                fields=[probe(k,H,u,edges,Pt,M[10],Pg,m) for m in (0,1,4)]
                yield tag,mode,word,eltern,fields

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions erforderlich')
    count=sum(1 for _ in raster())
    assert count==7560
    print('PASS 7560 Kombinationen, 22680 Feldlösungen und 68040 Gradientenkomponenten')

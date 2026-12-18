# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Existenzkontrolle der Zeugen bei festem w16, t9 und t10.

python3 -IBS zeugen_kontrolle.py X6_Anfangsreaktionen Zeugen.json

Liest nur Modell.json und die vollständigen Mittelpunktvektoren samt Parametern.
Die ursprünglichen Reaktionszeilen 17 und 20 werden einzeln erzwungen.
Die drei Anfangsreaktionen sind freie Ausgaben. Alle Tests und sämtliche
Fehlerschranken verwenden ausschliesslich Ganzzahlen oder rationale Zahlen.
"""
from fractions import Fraction as Q
from hashlib import sha256
from math import lcm
from pathlib import Path
import argparse
import json

if not __debug__:
    raise RuntimeError('Ohne -O oder -OO ausführen.')

MODELL='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
S=2**21
C=10**11                  # Nenner der Kopplungen
U=10**72                  # Raster der gespeicherten Mittelpunkte
B=10**100                 # Raster des ganzzahligen Matrixvorschlags
R=Q('1e-38')              # Radius des Einschlusses
Z=(15,17,20,22)


def relation(n,modell):
    E=set(map(tuple,modell[str(n)]['E']))
    assert len(E)==len(modell[str(n)]['E'])=={25:190,26:205}[n]
    assert all(0<=i<n and 0<=j<n and i!=j for i,j in E)
    assert all((i,l) in E for i,j in E for k,l in E if k==j)
    extra={(15,16):-1,(16,18):-1,(17,18):-1,(18,7):-1,
           (22,7):-89*C//8,(22,21):19969*C//256}
    assert extra.keys()<=E and C%256==0
    kanten=[]
    for i,j in sorted(E):
        r=sum((i,k) in E and (k,j) in E for k in range(n))
        a=C*(1,-9,16,-8,0)[min(r,4)]+extra.get((i,j),0)
        if a:
            kanten.append((i,j,a))
    return E,kanten


def vorschlag(M,nenner):
    """Ganzzahlige Näherung an B*(M/nenner)^(-1). Fehler später exakt prüfen."""
    n=len(M)
    A=[[v*B//nenner for v in row]+[B*int(i==j) for j in range(n)]
       for i,row in enumerate(M)]
    for i in range(n):
        k=max(range(i,n),key=lambda j:abs(A[j][i]))
        A[k],A[i]=A[i],A[k]
        pivot=A[i][i]
        assert pivot
        A[i]=[v*B//pivot for v in A[i]]
        for j in range(n):
            if j!=i and A[j][i]:
                faktor=A[j][i]
                A[j]=[v-u*faktor//B for v,u in zip(A[j],A[i],strict=True)]
    return [row[n:] for row in A]


def dot(a,b):
    return sum(v*w for v,w in zip(a,b,strict=True))


def pruefe(z,modell,tau,graph):
    n,k,g,W,K=[z[q] for q in ('n','k','g','W','K')]
    assert all(type(h) is int for h in (n,k,W,K))
    assert n in (25,26) and 1<=abs(k)<={'H':32,'G':6}[g] and 0<=W<=4096 and K>=S
    assert type(z['d']) is type(z['x']) is str
    d,x=Q(z['d']),Q(z['x'])
    p=dict(zip(Z,(Q(0),-d/(2*C),d/(2*C),Q(0)),strict=True))
    assert 0<d<Q(1,5) and 0<x<1 and max(map(abs,p.values()))<=Q('1e-7')
    T=n-1
    roh=z['center']
    assert len(roh)==2*n and all(type(i) is int for i in roh)
    fest={0:Q(0),1:Q(1),2:2+Q(k,S),9:Q(roh[9],U),10:Q(roh[10],U)}
    for i,v in zip(Z,tau[g][str(k)],strict=True):
        fest[i]=Q(v)+(p[i]+sum(p.values()))/K
    assert (fest[20]-fest[17])*K==p[20]-p[17]
    fest.update({n+i:Q(1,8) for i in range(4)})
    fest[n+7]=Q(786361718748578919257229775609,2*10**32)
    fest[n+16]=x
    fest[n+T]=Q(1,2**20)
    fest.update({n+i:Q(0) for i in Z})
    assert all(Q(modell[str(n)]['fixed'][str(n+i)])==fest[n+i] for i in (*range(4),7,*Z))
    assert all(round(h*U)==roh[i] for i,h in fest.items())
    X=sorted(set(range(2*n))-fest.keys())
    F=[4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    J=sorted(set(range(3,n))-{8,9,10,T})
    assert {17,20}<=set(J) and len(X)==len(F)+len(J)==2*n-20
    E,kanten=graph[n]
    # Der gemeinsame Nenner übernimmt alle festen Randwerte exakt.
    D=lcm(U,6,*(v.denominator for v in (*fest.values(),*p.values())))
    center=[a*(D//U) for a in roh]
    for i,h in fest.items():
        center[i]=h.numerator*(D//h.denominator)
    assert all(Q(center[i],D)==h for i,h in fest.items())
    soll={i:v.numerator*(D//v.denominator) for i,v in p.items()}
    def direkt(u):
        # Zeilen sind mit C*D² multipliziert. Reaktionen werden vor den
        # Sollabzügen auf die exakte Identität sum_i J_i=0 geprüft.
        a=[19*C*D*D]*n
        b=[0]*n
        for i,j,h in kanten:
            diff=u[j]-u[i]
            a[j]+=h*diff*diff
            fluss=h*diff*u[j+n]
            b[i]+=fluss
            b[j]-=fluss
        assert sum(b)==0
        b[3]-=C*D*(S*(u[3]-19*D//6)-(W-2048)*D)
        b[7]-=C*D*S*(u[7]-7*D)
        for i,v in soll.items():
            b[i]-=C*D*v
        return [a[i] for i in F]+[b[i] for i in J]
    f=direkt(center)
    # Zentrale Differenz mit Schritt einer einzigen Einheit des D-Rasters.
    # Grad höchstens 2, daher keine Approximation und kein Rundungsfehler.
    cols=[]
    for j in X:
        u=center[:]
        u[j]+=1
        plus=direkt(u)
        u[j]-=2
        minus=direkt(u)
        differenzen=[a-b for a,b in zip(plus,minus,strict=True)]
        assert all(h%2==0 for h in differenzen)
        cols.append([h//2 for h in differenzen])
    # Zusätzlich analytisch differenzieren. Hier ist eine Änderung des
    # Zielgewichts getrennt vom Beitrag der beiden Zeitvariationen behandelt.
    for v,col in zip(X,cols,strict=True):
        da=[0]*n
        db=[0]*n
        for i,j,h in kanten:
            dt=int(v==j)-int(v==i)
            diff=center[j]-center[i]
            da[j]+=2*h*diff*dt
            dj=h*(dt*center[n+j]+int(v==n+j)*diff)
            db[i]+=dj
            db[j]-=dj
        if v in (3,7):
            db[v]-=C*D*S
        assert col==[da[i] for i in F]+[db[i] for i in J]
    M=list(zip(*cols,strict=True))
    Y=vorschlag(M,C*D)
    # H beschränkt C-mal die Summe der absoluten Hesse-Einträge.
    H=[8*sum(abs(h) for i,j,h in kanten if j==r) for r in F]
    H+=[4*sum(abs(h) for i,j,h in kanten if i==r or j==r) for r in J]
    e=Q(max(abs(dot(row,f)) for row in Y),B*C*D*D)
    linear=max(sum(abs(B*C*D*int(i==j)-dot(row,col)) for j,col in enumerate(cols))
               for i,row in enumerate(Y))
    q0=Q(linear,B*C*D)
    L=Q(max(dot(map(abs,row),H) for row in Y),B*C)
    q=q0+R*L
    assert e<Q('5e-73') and q<Q('7.811e-21')
    for radius in (R,Q('1e-60')):
        faktor=q0+radius*L
        assert faktor<1 and e+faktor*radius<radius,(n,g,k,d,x,e,faktor)
    gap=Q(min(center[j]-center[i] for i,j in E),D)-2*R
    wt=Q(min(min(center[n+i],D-center[n+i]) for i in range(n) if i not in Z),D)-R
    assert all(center[n+i]==0 for i in Z) and gap>Q(".083836") and wt>Q("9.2726e-8")
    # Vorzeichen der tatsächlich realisierten Zweige im ganzen Würfel.
    for j,sg in ((18,-1),(21,-1 if n==25 else 1)):
        terms=[(i,h) for i,k0,h in kanten if k0==j]
        g0=sum(h*(center[j]-center[i]) for i,h in terms)
        assert sg*g0>2*D*R*sum(abs(h) for i,h in terms)
    return n,e,q0,L,q,gap,wt


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('ordner',type=Path)
    cli.add_argument('zeugen',type=Path)
    args=cli.parse_args()
    raw=(args.ordner/'Modell.json').read_bytes()
    assert sha256(raw).hexdigest()==MODELL
    modell,tau=json.loads(raw)
    eingaben=json.loads(args.zeugen.read_bytes())
    assert type(eingaben) is list and eingaben
    graph={n:relation(n,modell) for n in (25,26)}
    daten=[pruefe(z,modell,tau,graph) for z in eingaben]
    # Vergleich mit den konkret vorgesehenen elf Präparationen je Ordnung.
    phase={1901:Q('.036'),2099:Q('.063'),**dict.fromkeys(range(1941,2022,10),Q('.048'))}
    keys={(r['n'],r['g'],r['k'],r['W'],r['K'],Q(r['d']),Q(r['x'])) for r in eingaben}
    assert len(keys)==len(daten)==22
    assert keys=={(n,'H',32,2049,2*S,Q(d,10**6),x)
                  for n in (25,26) for d,x in phase.items()}
    def oben(q,stellen):
        return -(-q*10**stellen//1)
    print('PASS |',len(daten),'lokale Lösungen, davon',sum(r[0]==25 for r in daten),'in N25.')
    print('PASS | Originalzeilen J17 und J20 separat, Radien 10^-38 und 10^-60.')
    print('Obere Grenzen für e in 10^-80 und q bei Radius 10^-38 in 10^-30',
          oben(max(r[1] for r in daten),80),oben(max(r[4] for r in daten),30))
    print('Untere Grenzen für Ordnung und Gewichtsspielraum in 10^-18',
          *(min(r[i] for r in daten)*10**18//1 for i in (5,6)))


if __name__=='__main__':
    main()

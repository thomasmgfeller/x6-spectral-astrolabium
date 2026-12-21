# SPDX-License-Identifier: Apache-2.0
"""I1.3: Irrtum der affinen Vorschau und Krümmung der stationären Gewichte.

Aufruf: python3 -IBS affin.py Pfad/zum/Ordner_von_I1.3
Die beiden Zweige liegen jeweils in den zertifizierten Boxen aus intervall.py.
Aus diesen Boxen werden die Fixpunktabbildung, die Radien und die eindeutige
Lösung übernommen. Die Auswertung des Fehlers ist neu. Alle Schranken werden
mit Brüchen berechnet. Kein Test ausserhalb dieser sechs Boxen ist impliziert.

Der normierte Parameter a durchläuft [-1,1]. Ein Strich ist eine Ableitung
nach a, nicht nach d. Die Fehler sind Lösung minus prognose. Die beiden
Komponenten sind x = w16 und y = w19. Eine affine Regel darf je Zweig eigene
Koeffizienten haben. U besitzt im Archiv keine solche Vorschau.
"""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path
import sys, json

if not __debug__:
    raise RuntimeError("Ohne Optimierungsoption starten.")
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from intervall import PARTS, proof, system
from lokal import prognose

def mass(row,r):
    # Auf der Radienbox ist T(a,v) = A + B*a + C*a² + L*v + a*M*v + N(v,v).
    # L, M, N unten sind die Summen der Beträge, mit den Radien gewichtet.
    A,B,C,L,M,N=(Q() for _ in range(6))
    for key,c in row.items():
        if not key:A+=c
        elif key==(-1,):B+=c
        elif key==(-1,-1):C+=c
        elif len(key)==1 and key[0]>=0:L+=abs(c)*r[key[0]]
        elif len(key)==2 and key[0]==-1 and key[1]>=0:M+=abs(c)*r[key[1]]
        else:
            assert len(key)==2 and 0<=key[0]<=key[1]
            N+=abs(c)*r[key[0]]*r[key[1]]
    return A,B,C,L,M,N

def derivatives(T,r):
    # Die Matrix I-T_v ist invertierbar. Implizite Differentiation liefert
    # (I-T_v)v' = T_a und (I-T_v)v'' = T_aa + 2 T_av v' + T_vv[v',v'].
    # p und h begrenzen die gewichteten Maximumsnormen von v' und v''.
    rows=[mass(t,r) for t in T]
    q=max((L+M+2*N)/w for (A,B,C,L,M,N),w in zip(rows,r,strict=True))
    assert q<1 and all(abs(A)+abs(B)+abs(C)+L+M+N<w
                     for (A,B,C,L,M,N),w in zip(rows,r,strict=True))
    p=max((abs(B)+2*abs(C)+M)/w for (A,B,C,L,M,N),w in zip(rows,r,strict=True))/(1-q)
    h=max((2*abs(C)+2*M*p+2*N*p*p)/w for (A,B,C,L,M,N),w in zip(rows,r,strict=True))/(1-q)
    return rows,p,h,q

def value(poly,a):
    A,B,C,L,M,N=poly
    return A+B*a+C*a*a

def error(poly,a):
    A,B,C,L,M,N=poly
    return L+M*abs(a)+N

def lower(poly,a):
    return value(poly,a)-error(poly,a)

def upper(poly,a):
    return value(poly,a)+error(poly,a)

def uniform(poly,edge):
    # Die stärkere untere Hülle folgt durch Minimierung zweier Parabeln.
    # Das Maximum einer konvexen Funktion liegt an einem Endpunkt.
    A,B,C,L,M,N=poly
    assert C>0
    pts=[Q(-1),Q(0),Q(1)]
    for s in (-1,1):
        a=(s*M-B)/(2*C)
        if 0<s*a<1:pts.append(a)
    mn=min(lower(poly,a) for a in pts)
    mx=max(value(poly,a)+edge*error(poly,a) for a in (-1,1))
    return mn,mx

def sign(poly,a):
    if upper(poly,a)<0:return -1
    assert lower(poly,a)>0
    return 1

def joint_gap(x,y,edge):
    # Der Maximalfehler des Paares ist mindestens |e_y - c e_x|/(1+c).
    # c beseitigt den exakt bekannten quadratischen Anteil. Auf den beiden
    # Randstücken genügt die affine Restfunktion, in der Mitte allein e_x.
    c=y[2]/x[2]
    assert c>0
    def f(a):return value(y,a)-c*value(x,a)
    def eps(a):return error(y,a)+c*error(x,a)
    assert y[2]-c*x[2]==0
    cut=Q(999,1000)
    middle=-max(upper(x,-cut),upper(x,cut))
    def end(a,b):
        return max(min(f(a),f(b)),-max(f(a),f(b)))-max(eps(a),eps(b))
    sep=min(middle,end(-1,-cut)/(1+c),end(cut,1)/(1+c))
    # Alternativ kann eine Komponente bereits überall strikt negativ sein.
    return max(sep,-uniform(x,edge)[1],-uniform(y,edge)[1])

def floor(v,power=24):
    return v*10**power//1

def ceil(v,power=24):
    return -floor(-v,power)

def check(typ,n):
    left,right=PARTS[typ]
    with redirect_stdout(StringIO()):
        stats,r,free,T=proof(typ,n,left,right)
    eq,free2,t,w,E,G,J2,d=system(typ,n,left,right)
    assert free==free2 and stats[0]<1 and stats[1]<1
    rows,p,h,q=derivatives(T,r)
    # An den Endpunkten ist T(a,0) besonders klein. Kontraktion liefert
    # ||v(a)||_r <= ||T(a,0)||_r/(1-q). Dies schärft die Randfehler.
    edge=max(abs(value(row,a))/r0 for row,r0 in zip(rows,r,strict=True)
             for a in (-1,1))/(1-q)
    assert 0<=edge<1
    s=2*n-51
    guess=prognose(typ,d,s) if typ!='U' else (0,0)
    output={'typ':typ,'s':s,'komponenten':{}}
    errors=[]
    for j,tag,v in zip((16,19),('x','y'),guess,strict=True):
        i=free.index(n+j)
        z=w[j]-v
        assert z.get((i,))==1 and set(z)<={(),(-1,),(i,)}
        A,B,C,L,M,N=rows[i]
        # Die affine Ausgangsinterpolation hat keine zweite Ableitung.
        deviation=2*M*p+2*N*p*p+(L+M+2*N)*h
        assert 2*C-deviation>0
        # Jede affine Funktion hat verschwindende zweite Differenz. Der
        # maximale Fehler an den drei Stellen ist mindestens ein Viertel
        # der absoluten zweiten Differenz der tatsächlichen Lösung.
        distance=(2*C-2*edge*(L+M+N)-2*(L+N))/4
        # Eine explizite affine Näherung erhält man durch Subtrahieren
        # der linearen Teile der Interpolation und des Terms A+B*a.
        # Die verbleibende konvexe Funktion C*a²+Rest liegt durch
        # quadratische Ergänzung und Endpunktkontrolle zwischen m und b.
        # Die Konstante (m+b)/2 ergänzt die affine Näherung.
        m=-(L+N+M*M/(4*C))
        b=C+edge*(L+M+N)
        attained=(b-m)/2
        assert 0<distance<=attained
        item={'zweite_ableitung_unten':floor(2*C-deviation,24),
              'zweite_ableitung_oben':ceil(2*C+deviation,24),
              'bester_affiner_maximalfehler_unten':floor(distance,24),
              'bester_affiner_maximalfehler_oben':ceil(attained,24)}
        if typ!='U':
            poly=(A+z.get((),Q()),B+z.get((-1,),Q()),C,L,M,N)
            errors.append(poly)
            mn,mx=uniform(poly,edge)
            def endpoint(a):
                bound=abs(value(poly,a))-edge*error(poly,a)
                assert bound>0
                return 1 if value(poly,a)>0 else -1
            a,b,c=endpoint(-1),sign(poly,0),endpoint(1)
            assert b<0
            # Strikte Konvexität schliesst zusätzliche Nullstellen aus.
            count=int(a>0)+int(c>0)
            assert count=={('L',-1):(0,0),('L',1):(2,0),('B',-1):(0,1),('B',1):(2,1)}[typ,s][j==19]
            item.update(fehler_unten=floor(mn,24),fehler_oben=ceil(mx,24),
                        supremum_unten=floor(-upper(poly,0),24),
                        supremum_oben=ceil(max(-mn,mx),24),
                        vorzeichen=[a,b,c],anzahl_nullstellen=count)
        output['komponenten'][tag]=item
    if errors:
        gap=joint_gap(*errors,edge)
        assert gap>Q('1e-13')
        output['paar_mindestfehler']=floor(gap,24)
    return output

if __name__=='__main__':
    assert PARTS['L']==[Q('1938.81'),Q('1948.07')]
    assert PARTS['B']==[Q(1901),Q(2050)]
    assert PARTS['U']==[Q('1940.9995'),Q('1941.002')]
    cases=[check(typ,n) for typ in ('L','B','U') for n in (25,26)]
    print(json.dumps({'faktor_fuer_schranken':'1e-24','vorzeichen_an':[-1,0,1],
                      'fehler':'stationaere Loesung minus prognose','faelle':cases},indent=2))

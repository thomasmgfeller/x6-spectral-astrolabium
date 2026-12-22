# SPDX-License-Identifier: Apache-2.0
"""I1.9. Exakte Ausschlüsse in der zweidimensionalen Endzeitfamilie."""
from pathlib import Path
from functools import cache
from itertools import combinations_with_replacement
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
from starre import daten,feld,spalten,alt as ordnung,I,norm,nah
from entscheidung import FEST
from wachstum import S,GEW7,FENSTER
from sekanten import inverse,mid,rad
if not __debug__:raise SystemExit('Ohne -O starten.')
W=Q(1,2**20);EPS=Q('1e-11');O=(8,9,10)
Z=(15,17,20,22)
ZEIT=Q('1e-22')
MASSE=Q('1e-17')
REST=Q('7e-21')
FENSTER_MODI='LBU'
DEN=10**26

def box(x):return x if isinstance(x,I) else I(x)
def fix(x):return box(x).raster(DEN)
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True) if x and y)
def tr(A):return list(zip(*A,strict=True))
def mm(A,B):
    C=tr(B)
    return [[dot(row,col)for col in C] for row in A]

def kern(A,positiv):
    # Lineare Gleichungen A x + f = 0. Drei freie Restzeilen.
    k=len(A[0]);n=len(A);assert n==k+3
    M=[[Q(round(mid(x)*10**17),10**17)for x in a] for a in A]
    # Pivotierung nur zur Wahl der Basis.
    idx=list(range(n)); B=[list(a) for a in M]
    for j in range(k):
        i=max(range(j,n),key=lambda i:abs(B[i][j]))
        idx[i],idx[j]=idx[j],idx[i];B[i],B[j]=B[j],B[i]
        for h in range(j+1,n):
            z=B[h][j]/B[j][j]
            B[h]=[x-z*y for x,y in zip(B[h],B[j])]
    extra=idx[k:]
    aug=[a+[Q(i==j)for j in extra] for i,a in enumerate(M)]
    V=[[Q(round(x*DEN),DEN)for x in a]for a in inverse(aug)]
    assert all([v[j] for j in extra]==[int(i==k+j)for j in range(3)]for i,v in enumerate(V))
    # R = I - V[A,E] schliesst alle Störungen ein.
    D=mm(V,A)
    R=[[fix(int(i==j)-x) for j,x in enumerate(row)]for i,row in enumerate(D)]
    q=max(sum(map(norm,row))for row in R)
    assert q<Q(1,2),float(q)
    # [A,E]^-1 = V + R V + R^2 (I-R)^-1 V
    # Nach dem linearen Term eine komponentenweise Resthülle.
    V0=V[:k]; Y=V[k:]+[V[i]for i in positiv]; Ry=R[k:]+[R[i]for i in positiv];Rk=R[:k]
    L=mm(Ry,V0)
    E=mm([[norm(x)for x in a]for a in Ry],[[norm(x)for x in a]for a in Rk])
    def obere(v):
        d=[abs(a)for a in v]
        e=[max(d)/(1-q)]*k
        for _ in range(3):
            e=[fix(x+dot([norm(a)for a in row],e)).h for x,row in zip(d,Rk)]
        return e
    bounds=tr([obere(v)for v in tr(V0)])
    err=mm(E,bounds)
    YY=[[fix(nah(x+y,z))for x,y,z in zip(a,b,c)] for a,b,c in zip(Y,L,err)]
    return YY

def hull(v):
    return I(min(x.l for x in v),max(x.h for x in v))

@cache
def altbox(n):
    mode=FENSTER_MODI;u0=-1;u1=1
    data=[feld(m,2*n-51) for m in mode]
    def bound(d):
        u=I(u0,u1)
        y=I(0)
        for j in reversed(range(5)):
            z={k//32:v for k,v in d.items()if k%32==j}
            y=y*u+nah(I(z.get(0,0)),sum(abs(v)for k,v in z.items()if k))
        return fix(nah(y,Q('6e-20')))
    def get(k):return hull([bound(d[k])for d in data])
    t={i:get('t'+str(i))for i in range(1,n)if i not in O}
    t.update({0:I(0),1:I(1),2:I(2+Q(32,S)),15:I(Q(196609,65536))})
    w={i:get('w'+str(i)) for i in range(4,n-1)if i not in Z}
    w[7]=I(GEW7)
    d=hull([(I(l+h)+(h-l)*I(u0,u1))/(2*10**6*2*S)for l,h in (FENSTER[m]for m in mode)])
    return t,w,d

def grund(n,fl,extra=None):
    mode=FENSTER_MODI
    C,P,sp,target=daten(n)
    old,w,d=altbox(n);t=old.copy()
    E=spalten(n,ordnung(n))
    for k,v in FEST.items(): E[k]+=v
    assert {j:v for (i,j),v in E.items() if i==7 and v}=={8:1,9:-9,10:16}
    assert all(j in O for (i,j) in E if i in O)
    assert all(P[j]==P[23] for j in C)
    assert all({k for i,k in E if i==j}=={n-1} for j in C)
    T=n-1
    # In der exakten Lösung folgt die Kinderabdeckung aus J.
    # Zusätzlich prüfen wir eine kleine Umgebung. δ7 wird getrennt als Variable geführt.
    delta={i:Q()for i in t}
    delta[3]=ZEIT
    for j in (4,5,6,11,12,13,14,16,19,18,21,*sorted(C)):
        row={i:v for (i,k),v in E.items() if k==j and v}
        assert not (P[j] & set((7,*O)))
        def moeglich(u,rest):
            # 19 wird durch 19 + [-rest,rest] ersetzt.
            a=sum(row.values());b=sum(c*u[i] for i,c in row.items())
            h=nah(I(19),rest)+sum(c*u[i]*u[i]for i,c in row.items())
            if not a:v=[h/(2*b)]
            else:
                r=(b*b-a*h).sqrt()
                if b.l>0:v=[h/(b+r),(b+r)/a]
                elif b.h<0:v=[(b-r)/a,h/(b-r)]
                else:v=[(b-r)/a,(b+r)/a]
            return sorted([fix(x)for x in v if x.h>max(u[i].l for i in P[j])],key=lambda x:x.l)
        alt=moeglich(t,Q())
        hin={i:nah(t[i],delta[i]) for i in t}
        neu=moeglich(hin,REST)
        if j in (18,21):
            assert len(neu)==len(alt)==2 and neu[0].h<neu[1].l
            use=int(j==21 and n==26)
            assert alt[use].l<=old[j].h and alt[use].h>=old[j].l
            assert not (alt[1-use].l<=old[j].h and alt[1-use].h>=old[j].l)
            if fl&(1 if j==18 else 2):
                use=1-use
                t[j]=alt[use]
        else:
            assert len(alt)==len(neu)==1,(n,j,alt)
            use=0
            if j in C and fl&2:t[j]=alt[0]
        if j in C:
            assert sum(v*(neu[use]-hin[i])for i,v in row.items()).l>19
            assert Q('1e-20')*19>REST
        # Sekante zwischen exakter Vergleichsuhr und gestörter Uhr desselben Zweigs.
        m={i:c*(neu[use]+t[j]-hin[i]-t[i]) for i,c in row.items()}
        g=sum(m.values());assert g.h<0 or g.l>0
        delta[j]=fix((REST+sum(norm(m[i])*delta[i]for i in m))/min(abs(g.l),abs(g.h))).h
    assert max(delta.values())<Q('1e-12')
    # Zeile 20 wird neu skaliert und von 17 getrennt.
    rows=[i for i in range(T) if i not in O]
    cols=[i for i in range(4,T) if i not in Z and i!=7]
    def coeff(i,j,b):
        if i==20:
            assert E.get((20,j),0)-E.get((17,j),0)==(EPS if j==18 else 0)
            return (b[18]-b[17] if j==18 else 0)-d*E.get((20,j),0)
        if i==j:return -sum(v*(b[j]-b[h])for(h,k),v in E.items()if k==j)
        return E.get((i,j),0)*((0 if j in O else b[j])-b[i])
    # t7 frei über S Delta t7. Die drei offenen Gewichte liegen zwischen 0 und 1.
    def col7(i):
        if i==7:return (-S-sum(v for(h,k),v in E.items() if k==7)*GEW7+I(-18,10))/S
        if i==20:return 0
        return E.get((i,7),0)*GEW7/S
    def line(i):
        a=[coeff(i,j,t)for j in cols if j!=19]
        a+=[E.get((i,j),0)if i!=20 else 0 for j in O]
        a.append(col7(i))
        return [fix(x)for x in a]
    A=[line(i) for i in rows]
    # Alle Zeitfehler ausser 7 werden als additive Zeilenfehler abgedeckt.
    err=[]
    for i in rows:
        if i==20:
            g=delta[18]
        else:
            g=sum(abs(v)*(delta.get(h,0)+delta.get(j,0)) for (h,j),v in E.items()
                  if j<T and (i==h or i==j))
            g+=16*W*delta[i]
            if i==3:g+=S*ZEIT
        g+=norm(box(coeff(i,19,t)))*MASSE
        err.append(fix((g+REST)*2/W).h)
    if extra is not None:
        for x in extra:
            c=sp[x];asym=c[17]!=c[20]
            for i,row in zip(rows,A):
                row.append(I((c[20]-c[17] if i==20 else c[i]*(EPS if asym else 1))))
        return A,rows,old,t,d,sp,target,cols,P,err
    frei=[j for j in cols if j!=19]
    pos=[frei.index(j) for j in (4,5,14,16)] if fl&1 else []
    Y=kern(A,pos)
    # Bei einem Wechsel des Wurzelzweigs bleibt eine bekannte Inhomogenität.
    shifted=({18} if fl&1 else set()) | (({21}|set(C)) if fl&2 else set())
    assert all(t[j] is old[j] for j in t if j not in shifted)
    def gew(k):
        # Behalte die Korrelation der Gewichte über den gesamten Parameterquader.
        def for_mode(m):
            pol=feld(m,2*n-51)
            q={}
            for j,cj in k.items():
                if not cj:continue
                for a,v in pol['w'+str(j)].items():q[a]=q.get(a,0)+v*cj
            return nah(I(q.get(0,0)),sum(abs(v)for a,v in q.items()if a)+Q('6e-20')*sum(map(abs,k.values())))
        return fix(hull([for_mode(m) for m in mode]))
    # Spaltenvektoren bei Wechsel einzelner Zeiten.
    D=[nah(I(0),sum(norm(v)*e for v,e in zip(y,err))) for y in Y]
    for k in sorted(shifted):
        V=[]
        for i in rows:
            def partial(j):
                if i==20:return int(k==18 and j==18)
                if i==j:return -sum(v*(int(j==k)-int(h==k))for(h,l),v in E.items()if l==j)
                return E.get((i,j),0)*(int(j==k)-int(i==k))
            V.append({j:partial(j) for j in cols+[7]})
        for h,y in enumerate(Y):
            kv={j:sum(mid(b)*a[j] for b,a in zip(y,V)) for j in cols+[7]}
            r=sum(rad(b)*sum(norm(w[j])*abs(cj) for j,cj in a.items()) for b,a in zip(y,V))
            D[h]+=nah(gew(kv),r)*(t[k]-old[k])*(2/W)
    for p,idx in enumerate(pos,3):
        D[p]-=w[frei[idx]].h*2/W
    return C,P,sp,target,rows,old,t,d,Y,D,E

def impossible(U,V,R0,R1):
    # x U + y V + (1-z) R0 + z R1 = 0; x,y >= 0, z in [0,1].
    # Einträge sind ganzzahlige äussere Intervalle mit einheitlicher Skala.
    m=[(-1,0,0,0),(0,-1,0,0),(0,0,-1,0),(0,0,1,-1)]
    for i,(a,b,c,d) in enumerate(zip(U,V,R0,R1)):
        m.append((a[0],b[0],d[0]-c[0],c[0]))
        if i<3:m.append((-a[1],-b[1],c[1]-d[1],-c[1]))
    for _ in range(2):
        plus=[];neg=[];zero=[]
        for l in m:(plus if l[0]>0 else neg if l[0]<0 else zero).append(l)
        m=[l[1:]for l in zero]
        for x,*a in plus:
            for y,*b in neg:
                c=tuple(x*v-y*u for u,v in zip(a,b))
                if not any(c[:-1]):
                    if c[-1]>0:return True
                else:m.append(c)
    l=0;b=1;h=1;d=1
    for x,c in m:
        if x>0:
            if -c*d<h*x:h,d=-c,x
        elif x<0:
            if c*b>-l*x:l,b=c,-x
        elif c>0:return True
        if h*b<l*d:return True
    return False
def summe(*args):
    return [(sum(x for x,y in a),sum(y for x,y in a)) for a in zip(*args)]
def test(n,fl):
    C,P,sp,target,rows,old,t,d,Y,D,E=grund(n,fl)
    def proj(v):
        return [dot(y,v).ints(DEN) if any(v) else [0,0] for y in Y]
    @cache
    def endpoint(x):
        c=sp[x]
        asym=c[17]!=c[20]
        # Falls 17 und 20 verschieden beitragen, ist nur einer enthalten.
        if asym:
            assert (17 in x)!=(20 in x)
            j=17 if 17 in x else 20
            h=t[j]
        else:
            h=I(max([t[j].l-Q('1e-12') for j in x if j not in O and j!=7]+[Q(0)]))
        v=[(c[20]-c[17] if i==20 else c[i]*(EPS if asym else 1)) for i in rows]
        b=[(0 if asym else -c[20]*d) if i==20 else c[i]*(h-t[i]) for i in rows]
        if x in [P[j] for j in O]:
            # Hier sind Steigung und Achsenabschnitt Kombinationen der freien
            # X_j- und w_j-Spalten. Keine der Positivitätszeilen bezieht sich auf O.
            j=next(j for j in O if x==P[j])
            assert all(E.get((i,j),0)==c[i]for i in rows)
            assert not asym
            return [(0,0)]*len(Y),[(0,0)]*len(Y)
        return proj(v),proj(b)
    def end(z,D):
        c=sp[target]
        return summe([a.ints(DEN)for a in D],proj([-2*(-c[20]*d if i==20 else c[i]*(z-old[i])) for i in rows]))
    if fl==0:
        v=[sp[target][i] if i!=20 else 0 for i in rows]
        h=dot(Y[0],v)
        assert h.l>1 or h.h< -1
        a=1 if n==25 else 2
        g=dot(Y[a],v)
        assert g.h<0 or g.l>0
        assert norm(D[a] / (2*g))<Q("5e-11")
    lo=end(old[n-1].l,D);hi=end(old[n-1].h,D)
    lost=[]
    total=fehlt=0
    for x,y in combinations_with_replacement(sp,2):
        total+=1
        if (x|y)&C!=C:
            fehlt+=1
            continue
        if x==y==target and not fl:continue
        u,b=endpoint(x);v,c=endpoint(y)
        if not impossible(u,v,summe(lo,b,c),summe(hi,b,c)):lost.append((x,y))
    return total,fehlt,lost
def parents(n,x):
    P=daten(n)[1]
    return tuple(sorted(j for j in x if not any(j in P[k]for k in x)))


def scharf(n,pair):
    A,rows,t,_,d,sp,target,cols,P,err=grund(n,0,pair)
    k=len(A[0]);assert k+1==len(A)
    # Jede Zeile in A enthält eine Schar, ergänze um eine Hilfsvariable.
    M=[[Q(round(mid(x)*10**17),10**17)for x in a] for a in A]
    z=list(range(k+1));B=[list(a) for a in M]
    for j in range(k):
        i=max(range(j,k+1),key=lambda i:abs(B[i][j]))
        z[i],z[j]=z[j],z[i];B[i],B[j]=B[j],B[i]
        for h in range(j+1,k+1):
            u=B[h][j]/B[j][j]
            B[h]=[x-u*y for x,y in zip(B[h],B[j])]
    for j,row in enumerate(A):
        row.append(I(j==z[-1]))
        M[j].append(Q(j==z[-1]))
    V=[[Q(round(x*DEN),DEN)for x in a]for a in inverse(M)]
    R=[[norm(fix(int(i==j)-x)) for j,x in enumerate(a)] for i,a in enumerate(mm(V,A))]
    # Wähle den Ursprung der Endzeiten bei 0 bzw. für einseitige Vorfahren 17 und 20 an ihrer eigenen Uhr.
    def cst(i,T):
        def val(x):
            c=sp[x]
            if c[17]!=c[20]:
                h=17 if 17 in x else 20
                return I(0) if i==20 else (t[h]-t[i])*c[i]
            return -c[20]*d if i==20 else -t[i]*c[i]
        return 2*(-sp[target][20]*d if i==20 else (T-t[i])*sp[target][i])-sum(val(x) for x in pair)
    def enclose(T):
        b=[fix(nah(cst(i,T),e))for i,e in zip(rows,err)]
        z=[mid(fix(dot(v,list(map(mid,b)))))for v in V]
        h=[fix(a-dot(aa,z)) for a,aa in zip(b,A)]
        r=[norm(fix(dot(v,h)))for v in V]
        u=[max(x,Q('1e-28'))for x in r]
        for _ in range(25):
            q=[fix(a+dot(row,u)).h for row,a in zip(R,r)]
            if all(x<y for x,y in zip(q,u)):return [nah(I(x),y) for x,y in zip(z,u)]
            u=[fix(a*Q(11,10)+Q('1e-28')).h for a in q]
        return None
    X=[enclose(T)for T in (t[n-1].l,t[n-1].h)]
    if not all(X):return None
    return [hull(v) for v in tr(X)][-3:]

def rechnen(arg):
    n,fl=arg
    total,fehlt,lost=test(n,fl)
    assert (total,fehlt)=={25:(102378,94395),26:(119316,110361)}[n]
    assert len(lost)==(0 if fl else {25:4,26:3}[n])
    lines=[f'N{n} Wurzelzweig {fl} | {total} Paare, {fehlt} ohne vollständige Kinderabdeckung, {len(lost)} Nachprüfungen.']
    for pair in lost:
        r=scharf(n,pair)
        assert r is not None and r[-1].l>Q('2.49e-7')
        lo,hi=r[-1].ints(10**10)
        a,b=(parents(n,x)for x in pair)
        lines.append(f'  {a} / {b} | Hilfskoordinate mal 10^10 in [{lo}, {hi}]')
    return '\n'.join(lines)

if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as pool:
        for line in pool.map(rechnen,[(n,f)for n in (25,26)for f in range(4)]):
            print(line,flush=True)
    print('PASS | 221694 Paare, jeweils nur die doppelte Referenz. Zwei Bindungen t3 und w19.')
    print('Exakt oder mit zusätzlicher Prüfung der Differenz an 17 und 20, Feldgrenzen und positiven Kindgewichten gemäss kegel.md.')

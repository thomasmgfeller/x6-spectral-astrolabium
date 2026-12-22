# SPDX-License-Identifier: Apache-2.0
"""I1.12. Endimpulse auf dem stationären D2-Zweig, inklusive relativer Zeit."""
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne -O ausführen.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'ref'/'ref'))
from uhr import diff,tangente,dbox,I,A,DW,spalten,teilen,GRENZEN
from starre import daten
from teilung import eltern,lo,hi,dsystem,fix,sym,normiere


from vergleich import differenz

h=Q(1,2**21)
def mag(x):return max(abs(x.l),abs(x.h))
def cross(a,b):
    return [a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1))]
def det(a,b,c):
    return sum(v*w for v,w in zip(a,cross(b,c),strict=True))

def pruefe(m,j=2,du=Q(1,128)):
    phi,r,q,eq,b,free,G,t,w,origin,status,krit=dbox(m,1,j)
    assert status=='OK' and len(free)==len(phi)==35 and b[-1]==2*h
    _,P,sp,pa=daten(26)
    pb=frozenset(eltern(26)[j-1]).union(*(P[i] for i in eltern(26)[j-1]))
    ca,cb=sp[pa],sp[pb]
    delta,split=teilen(26,j)
    c=spalten(27,split)
    assert all((ca[i],cb[i])==(c.get((i,25),0),c.get((i,26),0)) for i in range(25))
    assert all(ca[i]==cb[i]==0 for i in (8,9,10))
    assert sum(ca)==-4 and sum(cb)==(-4 if j==1 else 50)
    assert delta==({} if j==1 else {4:16,5:16,6:24,11:-1,13:-1})
    H,bb,ff,GG,z=dsystem(m,1,j)
    assert (bb,ff,GG)==(b,free,G) and normiere(H,origin)==eq
    # u=(t_A-t_B)/2. Abweichung gegenüber der gemeinsamen Endzeit.
    ids=[i for i in range(25) if i not in (8,9,10)]
    for i,v in delta.items():H[13+ids.index(i)]-=h*v*du*sym(-50)
    if du and delta:phi,r,q,eq=fix(H,origin)
    assert min(lo(v,r) for v in krit.values())>0
    assert all(lo(t[25]-t[i],r)>du for i,k in split if k in (25,26))
    # Für alle drei Tangenten die explizite Abhängigkeit der affinen Basis addieren.
    scale=[(GRENZEN[m][1]-GRENZEN[m][0])/2,A,DW]
    assert [A,DW]==[Q('1.5e-9'),Q('.01')]
    dx=[[diff(v,i) for i in range(len(phi))] for v in phi]
    def d(k,s):
        u=tangente(phi,r,k,s,dx)
        for i,p in enumerate(t):
            assert all(not key or len(key)==1 and (key[0]<0 or free[key[0]]==i and p[key]==1) for key in p)
            assert (i in free)==((free.index(i),) in p if i in free else False)
        return [(I(*u[free.index(i)]) if i in free else I(0))+p.get((k,),Q())/s for i,p in enumerate(t)]
    grad=list(zip(*(d(-k,s) for k,s in enumerate(scale,1))))
    E=grad[25]
    assert E[0].l>0
    shift=(mag(E[1])*A+mag(E[2])*DW)/E[0].l
    assert shift<scale[0]
    # Erst die Vielfachen der T-Zeile eliminieren, dann einschliessen.
    def imp(c):return [sum(v*y[k] for v,y in zip(c,grad[:25],strict=True) if v) for k in range(3)]
    x,y=imp(ca),imp(cb)
    M=[[(v[k]-v[0]*E[k]/E[0])*scale[k] for k in (1,2)] for v in (x,y)]
    assert M[0][1].l>0 and M[0][0].l*M[0][0].h>0
    assert shift<dict(L=Q('.00006'),B=Q('.00091'),U=Q('.00006'))[m]
    assert q<Q('.055')
    print(m,'D'+str(j),'|u| <=',du,'KONTRAKTION <',int(q*10**6)+1,'/10^6',flush=True)
    print('T_D * 10^12',E[0].ints(10**12),'|D-D0| <',(int(shift*10**11)+1),'/10^11')
    print('M * 10^17',[v.ints(10**17) for row in M for v in row])
    dat=(phi,r,q,eq,b,free,G,t,w,origin,status)
    if j==1:
        assert ca==cb and [v.ints() for v in x]==[v.ints() for v in y]
        print('Rang 1. Gleiche Antwort.')
        return dat
    three=det(E,x,y)
    assert three.l>0
    two=three/E[0]
    assert Q('1.973e-7')<two.l<=two.h<Q('1.978e-7')
    lower=A*DW*two.l/max(sum(mag(row[k]) for row in M) for k in (0,1))
    print('det3 * 10^16',three.ints(10**16),'det2 * 10^12',two.ints(10**12))
    # Fehler bei Codierung der Differenz. Jede Faser ist ein kompakter Bogen.
    ra,rz=[M[0][k]-M[1][k] for k in (0,1)]
    assert rz.l>mag(ra) and ra.l*ra.h>0 and M[1][1].h<0
    upper=A*DW*two.h/rz.l
    assert lower<=upper and upper/lower<Q('1.001')
    print('Fehlerquote obere/untere Grenze < 1.001')
    assert lower*h>Q('7.39e-18') and upper*h<Q('7.41e-18')
    # Wenn nur die aktuelle A-Reaktion eingeht: Eine Niveaulinie über das ganze Quadrat.
    assert M[0][1].l>mag(M[0][0])
    old=A*DW*two/M[0][1]
    print('Delta ell_B bei Pi_A fest und v=1 mal 10^17',(-old).ints(10**17))
    print('z bei Pi_A fest und v=1 mal 10^9',(-M[0][0]/M[0][1]).ints(10**9))
    print("Bei Signal Pi_A, Fehler mal 10^23",(old*h).ints(10**23))
    assert old.l*h>Q('3.69e-17') and old.h*h<Q('3.71e-17')
    print("obere Fehlerschranken normiert * 10^17",int(upper*10**17)+1,"original * 10^23",int(upper*h*10**23)+1)
    print('untere Fehlerschranken normiert * 10^17',int(lower*10**17),'original * 10^23',int(lower*h*10**23))
    print('Rang 2. Zweidimensionale Antwort.')
    return dat
if __name__=='__main__':
    for m in 'LBU':
        one,two=pruefe(m,1),pruefe(m,2)
        x,y,t=differenz(one,two)
        assert -95<t.l<=t.h<-91 and -19<1000*y.l<=1000*y.h<-17
        assert -840<1000*x.l<=1000*x.h<-780
        print('D2-D1',m,'w16, w19, t3 *10^15',x.ints(10**6),y.ints(10**6),t.ints(10**3),flush=True)
    print('PASS | D1 und D2, feste Endzeiten, gleiche Eingaben und Fehlerschranken.')

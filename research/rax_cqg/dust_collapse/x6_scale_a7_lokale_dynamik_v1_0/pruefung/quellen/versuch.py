# SPDX-License-Identifier: Apache-2.0
"""S2 • S1-Kern, quellenneutrale Rollen und zwei konkurrierende Gerätegesetze."""
from fractions import Fraction as Q
from itertools import product
from random import Random
if not __debug__:
    raise RuntimeError("Ohne -O ausführen.")
EPS=Q(1,10**11)
S=2**21
K=2**22
D0=Q(1901,10**6)
WIDTH=EPS*D0/K
GAMMA=Q(89,8)
LAMBDA=Q(19969,256)
Z=(15,17,20,22)
A=(0,1,2)
P=(3,7)
def only(items):
    item,=tuple(items)
    return item

def roles(E,initial,controls):
    """Retrospektiver Test auf die eindeutige Gerätegeometrie. Keine Indexordnung.
    Die Vergleichsregel am Empfänger liest nur die beiden dort vorhandenen Uhren.
    """
    m,b,c=initial
    first,last=controls
    V={i for e in E for i in e}
    past={j:{i for i,k in E if k==j} for j in V}
    assert all(i!=j and past[i]<past[j] for i,j in E)
    L={(i,j) for i,j in E if not any((i,k) in E for k in past[j])}
    def out(i):return {j for a,j in L if a==i}
    def parents(j):return {i for i,k in L if k==j}
    if not {(m,b),(b,c),(c,first)}<=L:raise ValueError("Anfangsrand")
    twins=out(m)-{b}
    if len(twins)!=2:raise ValueError("Quellenpaar")
    u=only(out(c)-{first})
    q=only(i for i in out(b) if parents(i)==twins|{b})
    # Prinzip der gemeinsamen Auslese über positive Zwischenstationen.
    empty=twins|{u,q}
    a,r=only((i,j) for i in out(u)-empty for j in (out(i)&parents(last))-empty
             if twins<=parents(j))
    if last not in out(q):raise ValueError("Anschluss der Sonde")
    l=only(out(q)-{last})
    if l in empty: raise ValueError("Unzulässiges Ziel")
    return twins,r,{(u,a):-EPS,(a,r):-EPS,(r,last):-EPS,(q,last):-GAMMA,(q,l):LAMBDA}

def rule(E,initial,controls,time):
    twins,r,delta=roles(E,initial,controls)
    i,j=twins
    if time[i]==time[j]:raise ValueError("Zeitgleichheit")
    delta[min(twins,key=time.__getitem__),r]=-EPS
    return delta

def kernel(E,delta):
    return {(i,j):Q((1,-9,16,-8,0)[min(4,sum((i,k) in E for k,l in E if l==j))])
                       +delta.get((i,j),0) for i,j in sorted(E)}

def phi(x,h):
    assert h>=0
    if not h and not x:raise ValueError("Knick")
    r=max(-1,min(1,x/h)) if h else (1 if x>0 else -1)
    return r*x+Q(h)*(1-r*r)/2,r

def pair(t,w,h,a=17,b=20,r=18):
    """Zusatz zu I (einschl. 1/2), Gradient nach a,b,r,w_r."""
    x=t[b]-t[a];D=t[r]-(t[a]+t[b])/2
    assert D>abs(x)/2 and w[r]>0
    f,sigma=phi(x,h)
    R=D*D+x*x/4+D*f
    dD=2*D+f
    dx=x/2+D*sigma
    B=EPS*w[r]/2
    return B*R, (B*(-dD/2-dx),B*(-dD/2+dx),B*dD,EPS*R/2)

def differences(t,w,c,W,p,h):
    """F und J minus Quellen und Steller. c enthält nur die fünf festen Zusätze."""
    n=len(t);F=[Q(19)]*n; J=[Q(0)]*n
    for (i,j),v in c.items():
        if not v:continue
        dt=t[j]-t[i]
        F[j]+=v*dt**2
        flux=w[j]*v*dt
        J[i]+=flux;J[j]-=flux
    J[3]-=S*(t[3]-Q(19,6))-(W-2048)
    J[7]-=S*(t[7]-7)
    for i,p_i in p.items():J[i]-=p_i
    if h is not None:
        _,(a,b,r,z)=pair(t,w,h)
        J[17]+=a;J[20]+=b;J[18]+=r;F[18]-=2*z
    return F,J

def apparatus():
    # Getrennte Ableitungen des unreduzierten Geräts bei festem optimalem sigma.
    tests=0
    for w0,D,x,h in product([Q('0.04'),Q('0.2')],[Q(2),Q(3)],
                             [Q(-2),Q(-1),Q(-1,3),Q(0),Q(1,3),Q(1),Q(2)],[Q(0),Q(1)]):
        if x==h==0:continue
        y=[-x/2,x/2,D,w0]
        def full(y):
            a,b,r,w=y
            s=phi(x,h)[1]
            # X1 und X2 sind ihre Werte am Ausgangspunkt, bei Variation fest.
            u,v=D+x/2,D-x/2
            g=((1+s)*(u*u-2*u*(r-a))+(1-s)*(v*v-2*v*(r-b)))/2
            g-=h*(r-(a+b)/2)*(1-s*s)/2
            return -EPS*w*g/2
        z,grad=pair(y[:3],[0,0,w0],h,0,1,2)
        assert full(y)==z
        for i in range(4):
            up=y.copy();dn=y.copy()
            up[i]+=1;dn[i]-=1
            assert (full(up)-full(dn))/2==grad[i]
            tests+=1
        assert sum(grad[:3])==0
    return tests

def checks(models,tab,rows):
    rng=Random(20261218);nperm=0;num=0
    # Exakte Rohzeilen der möglichen leeren Orte. Nur ein Test der unmarkierten Stauboption.
    assert sum(len(v) for v in tab.values())==76
    for group in tab.values():
        for ts in group.values():
            assert Q(ts[1])==Q(ts[2]) and Q(ts[1])-Q(5,10**7*S)>4
    for n in (25,26):
        E=set(map(tuple,models[str(n)]['E']))
        twins,r,extra=roles(E,A,P)
        assert twins=={17,20} and r==18
        baseline=kernel(E,{})
        for j,ref in [(17,{0:1}),(20,{0:1}),(15,{0:16,1:-9,2:1}),(22,{0:-8,1:1,17:1,20:1})]:
            assert {i:v for (i,k),v in baseline.items() if k==j}==ref
        assert all(baseline[e]==1 for e in extra)
        c=kernel(E,extra)
        assert {j:v for (i,j),v in c.items() if i==17}=={j:v for (i,j),v in c.items() if i==20}
        assert sum(abs(v) for (i,j),v in c.items() if i==20)<=67
        for row in [u for u in rows if u['n']==n]:
            v=[Q(u,10**72) for u in row['center']]
            t,w=v[:n],v[n:]
            d=Q(row['d'])
            assert t[20]-t[17]==EPS*d/K>=WIDTH
            desired={(15,16):-EPS,(16,18):-EPS,(17,18):-EPS,(18,7):-EPS,
                     (22,7):-GAMMA,(22,21):LAMBDA}
            assert rule(E,A,P,t)==desired
            p={15:0,17:-EPS*d/2,20:EPS*d/2,22:0}
            ref=differences(t,w,kernel(E,desired),2049,p,None)
            for h in (0,WIDTH):
                assert differences(t,w,c,2049,p,h)==ref
                assert pair(t,w,h)[0]==EPS*w[18]*(t[18]-t[17])**2/2
            num+=2*n+4
            rev=t.copy();rev[17],rev[20]=t[20],t[17]
            assert rule(E,A,P,rev)==extra|{(20,18):-EPS}
            for _ in range(16):
                labels=list(range(51,n+51));rng.shuffle(labels)
                edges={(labels[i],labels[j]) for i,j in E}
                corr=rule(edges,tuple(labels[i]for i in A),tuple(labels[i]for i in P),dict(zip(labels,t)))
                assert corr=={(labels[i],labels[j]):v for (i,j),v in desired.items()}
                nperm+=1
        # Neue terminale Ereignisse ohne Eingriff in die Schnittstelle.
        for k in (1,5,17):
            larger=E|{(i,j) for i in range(n) for j in range(n,n+k)}
            assert rule(larger,A,P,t)==desired
        # Ein dritter Zwilling oder ein zweiter gemeinsamer Empfänger muss zum Abbruch führen.
        more=E|{(0,n)}|{(n,j) for i,j in E if i==17}
        duplicate=E|{(i,n) for i,j in E if j==18}|{(n,j) for i,j in E if i==18}
        for bad in (more,duplicate):
            try: roles(bad,A,P)
            except ValueError:continue
            raise AssertionError('Mehrdeutige Geometrie')
        try:rule(E,A,P,{17:0,20:0})
        except ValueError:pass
        else:raise AssertionError('Zeitgleichheit')
    assert num==1210
    return dict(archived_cases=len(rows),tw_gradient_entries=num-4*len(rows),
                unchanged_pi_entries=4*len(rows),relabelings=nperm,
                future_extensions=6,ambiguous_geometry_rejections=4,tie_rejections=2,
                apparatus_partials=apparatus(),width=str(WIDTH))

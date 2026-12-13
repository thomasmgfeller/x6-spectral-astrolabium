"""Kontrollordnungen aus dem bekannten Vorwärtsversuch. Die fünf exakten Nullpaare je Puls folgen analytisch."""
from fractions import Fraction as F
from itertools import combinations

ROLES=('S','K_n','K_f','E_n','E_f')
NULL=((0,1),(0,2),(1,2),(1,3),(2,4))
RAYS=((F(3,5),0,-F(4,5)),(0,F(5,13),-F(12,13)),(-F(5,13),0,-F(12,13)),(0,-F(7,25),-F(24,25)))


def build(old_t,old_p,old_rel,emissions,arrivals,geometry):
    I=geometry.I
    t=old_t.copy()
    p=old_p.copy()
    labels=[str(i) for i in range(23)]
    null=set(); groups=[]
    station=p[17]
    for k,(s,row) in enumerate(zip(emissions,arrivals,strict=True)):
        n,f=[I(*v) for v in row]
        a,b=(n-s)/2,(f-s)/2
        assert a.l>0 and b.l>a.h
        nvec=RAYS[k]
        assert sum(x*x for x in nvec)==1
        def place(leg):
            return [q+v*leg for q,v in zip(station,nvec,strict=True)]
        base=len(t)
        t.extend([I(s),s+a,s+b,n,f])
        p.extend([station,place(a),place(b),station,station])
        labels.extend(f'{r}{k+1}' for r in ROLES)
        null.update((base+i,base+j) for i,j in NULL)
        groups.append(list(range(base,base+5)))
    rel=set()
    for i,j in combinations(range(len(t)),2):
        dt=t[j]-t[i]
        gap=geometry.square(dt)-geometry.norm2(geometry.diff(p[i],p[j]))
        if (i,j) in null:
            assert gap.l<=0<=gap.h and dt.l>0
            rel.add((i,j))
        elif gap.l>0:
            assert dt.l*dt.h>0
            rel.add((i,j) if dt.l>0 else (j,i))
        else:
            assert gap.h<0,(labels[i],labels[j],float(gap.l),float(gap.h))
    assert not any((j,i) in rel for i,j in rel)
    assert all((i,k) in rel for i,j in rel for b,k in rel if j==b)
    assert {(i,j) for i,j in rel if i<23 and j<23}==old_rel
    return t,p,labels,groups,null,rel


def layers(rel,n):
    past=[set() for _ in range(n)]
    future=[set() for _ in range(n)]
    for i,j in rel:
        future[i].add(j);past[j].add(i)
    return {(i,j):len(future[i]&past[j]) for i,j in rel}


def coeff(layers):
    return {e:(1,-9,16,-8)[k] for e,k in layers.items() if k<4}


def propagate(rel,n):
    """(Id−L)g=e_s, L_ji=b(|I(i,j)|), frei auf der erweiterten Ordnung."""
    k=coeff(layers(rel,n))
    sorted_ids=sorted(range(n),key=lambda i:sum(b==i for a,b in rel))
    G=[[0]*n for _ in range(n)]
    for j in sorted_ids:
        G[j][j]=1
        for i in sorted_ids:
            if (i,j) in k:
                for s in range(n):
                    G[j][s]+=k[i,j]*G[i][s]
    for j in range(n):
        for s in range(n):
            assert G[j][s]-sum(v*G[i][s] for (i,b),v in k.items() if b==j)==int(j==s)
            assert G[j][s]==0 or j==s or (s,j) in rel
    return G


def read_scatter(rel,t,labels,groups):
    G=propagate(rel,len(t))
    station=[i for group in groups for i in (group[0],group[3],group[4])]
    out=[]
    for s,n,f,u,v in groups:
        for b,q in [(n,u),(f,v)]:
            signal={i:G[i][b]*G[b][s] for i in station}
            assert signal[q]!=0
            assert all(t[q].h<t[i].l for i,val in signal.items() if val and i!=q)
            out.append({'Sender':labels[s],'lokaler_Streuer':labels[b],'erster_Empfang':labels[q],
                        'Uhr':t[q].data(),'Amplitude_am_ersten_Empfang':signal[q],
                        'alle_Stationsamplituden':{labels[i]:v for i,v in signal.items()}})
    return out

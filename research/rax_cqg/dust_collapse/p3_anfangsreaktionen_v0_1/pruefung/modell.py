# SPDX-License-Identifier: Apache-2.0
"""Autonomie 5, Variante A. Zeitintervalle ohne externe Lösungszentren."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from intervalle import I, roots
BASE=Path(__file__).resolve().parent
data=(BASE/'Modell.json').read_bytes()
assert sha256(data).hexdigest()=='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
model,target=json.loads(data)
Z=(15,17,20,22)
S=2**21
R=Q(1,10**7)
EPS=Q(1,10**11)
SCALE=10**18
Amax=Q(1,5*S)
w7=Q(786361718748578919257229775609,2*10**32)
WIDE=(4,5,6,11,12,13,14,23)
def grid():
    for g,l in [('H',32),('G',6)]:
        assert set(target[g])=={str(k) for k in range(-l,l+1) if k}
        for k in range(-l,l+1):
            if k: yield g,k

@lru_cache(None)
def graph(n):
    E=set(map(tuple,model[str(n)]['E']))
    assert all(0<=i<n and 0<=j<n and i!=j for i,j in E)
    assert all((i,j) in E for i,h in E for u,j in E if u==h)
    assert all((0,i) in E for i in range(1,n))
    src={j:{i for i,b in E if b==j}for j in range(n)}
    extra={(i,j):-EPS for i,j in [(15,16),(16,18),(17,18),(18,7)]}
    extra.update({(22,7):Q(-89,8),(22,21):Q(19969,256)})
    assert set(extra)<=E
    rows={i:{}for i in src}
    for i,j in sorted(E):
        r=sum((i,h)in E for h in src[j])
        v=(1,-9,16,-8,0)[min(4,r)]+extra.get((i,j),Q(0))
        if v: rows[j][i]=v
    out={i:{j:r[i]for j,r in rows.items()if i in r}for i in src}
    fixed={i:Q(model[str(n)]['fixed'][str(n+i)]) for i in (0,1,2,3,7,*Z)}
    assert fixed=={0:Q(1,8),1:Q(1,8),2:Q(1,8),3:Q(1,8),7:w7,**dict.fromkeys(Z,0)}
    assert all(src[j]<={0,1,2,*Z} for j in (0,1,2,*Z))
    assert all(rows[i]=={0:-8,1:16,2:-9,3:1} for i in (4,5,6))
    assert rows[13]=={3:-8,4:1,5:1,6:1}
    assert rows[3]=={0:16,1:-9,2:1}
    assert out[3]=={4:1,5:1,6:1,11:16,13:-8,**{i:-8 for i in range(23,n-1)}}
    assert out[11]=={7:16,8:-8,12:1,14:-9}
    assert out[12]=={7:-9,8:16,9:-8,14:1}
    h={7:1,8:-9,9:16,10:-8}
    assert out[14]==h and out[18]=={**h,7:1-EPS}
    assert out[19]=={**h,21:1,**{i:-9 for i in range(23,n-1)},n-1:16 if n==25 else -8}
    assert out[21]=={**{i:1 for i in range(23,n-1)},n-1:-9 if n==25 else 16}
    assert sum(rows[21].values())==Q(15617,256) and sum(rows[18].values())==2-2*EPS
    assert all(src[i]==src[23] and rows[i]==rows[23] and out[i]=={n-1:1} for i in range(23,n-1))
    assert (3,4)in E and (4,13)in E
    assert all((i,j)in E for i,j in [(11,12),(12,14),(14,7),(7,8),(8,9),(9,10),(23,n-1)])
    assert [sum(map(abs,rows[i].values()))for i in (11,12,14)]==[26,20,43]
    assert sum(map(abs,rows[7].values()))<120 and out[7]=={8:1,9:-9,10:16}
    assert 16+1+26+8<8*7 and 16*7+1+20+8<8*18 and 1+16*18+43+8<8*43
    assert 7+9*18+16*43+120<1000 and Q(7000,S-1000)<Q('0.0034')
    assert sum(map(abs,out[20].values()))<=67
    assert all(out[20].get(j,0)-out[17].get(j,0)==(EPS if j==18 else 0)for j in range(n))
    assert all(j in (8,9,10,n-1)for i in (8,9,10,n-1) for j in out[i])
    return src,rows,out

def hull(v):
    v=list(v)
    return I(min(x.l for x in v),max(x.h for x in v)).raster(10**22)
def G(row,t,j):
    return sum(row.values())*t[j]-sum(v*t[i]for i,v in row.items())
@lru_cache(None)
def early(g,k):
    src,c,_=graph(25)
    t={0:I(0),1:I(1),2:I(2+Q(k,S))}
    assert target[g][str(k)][1]==target[g][str(k)][2]
    for j,v in zip(Z,target[g][str(k)],strict=True):
        t[j]=Q(v)+I(-5*R,5*R)/S
    alternatives={}
    for j in (16,18,19,21):
        assert c[j]==graph(26)[1][j] and src[j]==graph(26)[0][j]
        rr=roots(c[j],t)
        admissible=[v for v in rr if v.h>max(t[i].l for i in src[j])]
        assert len(admissible)==(2 if j in (18,21) else 1)
        assert all(v.l>max(t[i].h for i in src[j])for v in admissible)
        if len(admissible)==2:
            v,w=admissible
            assert v.h<w.l
            assert G(c[j],t|{j:v},j).h<0<G(c[j],t|{j:w},j).l
            alternatives[j]=admissible
        t[j]=hull(admissible)
    return t,alternatives

def solve_inner(t):
    src,c,_=graph(25)
    t=t.copy()
    for j in WIDE:
        assert c[j]==graph(26)[1][j] and src[j]==graph(26)[0][j]
        rr=roots(c[j],t)
        assert all(z.h<max(t[i].l for i in src[j])for z in rr[:-1])
        assert rr[-1].l>max(t[i].h for i in src[j])
        t[j]=rr[-1]
    return t

@lru_cache(None)
def broad(g):
    src,c,o=graph(25)
    # Enclose all k and BOTH roots at 18/21 first.
    ts=[early(gg,k)[0]for gg,k in grid() if gg==g]
    t={j:hull(z[j]for z in ts)for j in ts[0]}
    assert all(t[i].l>0 and t[i].h<6 for i in t if i)
    b=t[2]
    assert Q('1.999')<b.l<b.h<Q('2.001') and 16-9*b.h+4>0
    assert (3+8*(4-2)**2)-9*(4-b.h)**2<0 and 18*b.h-32<8
    t[3]=I(1,4)
    for i in (4,5,6):t[i]=I(1,6)
    for j,z in [(11,25),(23,30)]:
        a=sum(c[j].values())
        bb=sum(v*t[i] for i,v in c[j].items()).h
        dd=(19+sum(v*t[i]*t[i]for i,v in c[j].items())).l
        assert a>0 and a*z>bb and a*z*z-2*bb*z+dd>0
    assert 3*6+16*25+8*6+16*30+26*4==1050
    assert Q(19,6)-Q(2048+1050,S)>Q('3.165') and Q(19,6)+Q(2048+1050,S)<Q('3.169')
    chunks=[solve_inner(t|{3:Q('3.165')+I(i,i+1)/25000}) for i in range(100)]
    u={j:hull(q[j]for q in chunks)for j in chunks[0]}
    def gr(j):return G(c[j],u,j)
    assert gr(14).h<-10 and gr(19).h<Q('-.99') and gr(23).l>19
    assert Q('-.067')<gr(21).l<gr(21).h<Q('.067')
    x=u[23]-u[21];y=u[23]-u[19];z=u[21]-u[19]
    assert 1<x.l<x.h<Q('1.5') and 0<y.l<y.h<Q('1.5') and z.l>Q('.2')
    assert {4,5,6} <= src[13]
    assert u[19].h<u[18].l<u[18].h<u[14].l and u[23].l>Q('6.35')
    assert Q('.2')-Q(4,3)*Q('.067')>Q('.11')
    assert u[17].l>Q('4.846') and Q(191,1000)/(1-Q(67,S))<Q(1,5)
    assert all(early(gg,k)[1][18][0].h<Q('5.037') for gg,k in grid()if gg==g)
    # J3 after the branch/weight inequalities
    assert Q('.067')/(8*19)<Q(1,2000)
    assert 3*(u[4]-u[3]).h+16*(u[11]-u[3]).h<32
    assert gr(3).l>0 and gr(3).h/8+8*(u[13]-u[3]).h+16*Q(1,2000)*(u[23]-u[3]).h<32
    # derivative with respect to t3 for fixed remaining inputs
    dr={j:I(0)for j in u}
    dr[3]=I(1)
    for j in WIDE:
        dr[j]=(sum(v*dr[i]*(u[j]-u[i])for i,v in c[j].items())/gr(j)).raster(10**18)
        assert dr[j].l*dr[j].h>0
    assert [dr[j].l>0 for j in WIDE]==[False,False,False,True,False,True,True,False]
    return dr

@lru_cache(None)
def edge_time(g,k,n,w):
    t,alt=early(g,k)
    t=t.copy()
    t[18]=alt[18][0];t[21]=alt[21][n-25]
    t[3]=I(Q(19,6)+Q(w-2048,S))
    return solve_inner(t)

def boxes(g,k,n,wrange):
    dr=broad(g)
    l,h=wrange
    a=edge_time(g,k,n,l-32);b=edge_time(g,k,n,h+32)
    t=dict(a)
    t[3]=I(a[3].l,b[3].h)
    for j in WIDE:
        u,v=(a[j],b[j]) if dr[j].l>0 else (b[j],a[j])
        assert u.l<v.h
        t[j]=I(u.l,v.h)
    if n==26:t[24]=t[23]
    t[7]=7+I(-34,34)/10000
    for i in (8,9,10):t[i]=I(t[7].l)
    t[n-1]=I('6.35')
    return [t[i].ints(SCALE) for i in range(n)]

# SPDX-License-Identifier: Apache-2.0
"""Zwei echte Geburten oberhalb 18. Ganzzahlige Einschlüsse für alle 52 Boxen.
Die Eingangszeiten und deren Radien werden aus den Vorgängerstudien übernommen.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json,runpy

M=10**80

def _read(file,h):
    raw=Path(file).read_bytes()
    assert sha256(raw).hexdigest()==h
    return json.loads(raw)

def _boxes(root,z):
    old=_read(root/'Zeugen.json','2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0')
    new=_read(z,'928e00471b51c38eb6644fe4f589e4fcda4a1a069703512084767b12fcd7ea84')
    for row in old:
        n=row['n']
        yield n,[k*10**8 for k in row['center'][:n]],[10**16]*n
    for name,v in new.items():
        n=int(name[:2])
        if name=='26_8.45_4_+1':
            assert Q(v[n+6])<-Q('1e-58')
            continue
        y=[Q(x)*M for x in v[:n]]
        assert all(x.denominator==1 for x in y)
        yield n,[int(x) for x in y],[10**22]*n

def _graph(n,model,roles):
    E=set(map(tuple,model[str(n)]['E']))
    S={i for i,j in E if j==18}|{18}
    assert S=={0,1,2,15,16,17,18,20}
    def coeff(order,z):
        return {i:(1,-9,16,-8,0)[min(4,sum((i,j) in order and (j,z) in order
                  for j in range(z)))] for i,q in order if q==z}
    e1=E|{(i,n) for i in S}
    orig=roles(E,(0,1,2),(3,7))
    assert roles(e1,(0,1,2),(3,7))==orig
    c1=coeff(e1,n)
    assert c1=={0:0,1:0,2:-8,15:16,16:-9,17:-9,18:1,20:-9}
    extensions={}
    variants=[X for k in range(3) for X in combinations(sorted(set(range(n))-S),k)]
    for X in variants+[(3,4,5,6)]:
        T=S|set(X)
        if any(j in T and i not in T for i,j in E):
            continue
        e2=e1|{(i,n+1) for i in T|{n}}
        try:
            ok=roles(e2,(0,1,2),(3,7))==orig
        except ValueError:
            ok=False
        assert ok==(22 not in X)
        extensions[X]=(coeff(e2,n+1),ok)
    assert set(extensions)=={(),(3,),(19,),(22,),(3,4),(3,5),(3,6),(3,19),
                              (3,22),(19,22),(3,4,5,6)}
    return c1,extensions

def _step(t,r,b,grid,ref):
    # Koordinate d ab der Zeit des letzten Vorgängers, hier 18 bzw. z₁.
    assert t[ref]-r[ref]>max(t[i]+r[i] for i in b if i!=ref)
    assert ref in b and b[ref]==1
    a=sum(b.values())
    B=C=eB=eC=0
    for i,k in b.items():
        y=t[ref]-t[i]
        dy=r[ref]+r[i] if i!=ref else 0
        B+=k*y
        C+=k*y*y
        eB+=abs(k)*dy
        eC+=abs(k)*dy*(2*y+dy)
    C+=19*M*M
    vals={'A':(a*M,a*M),'B':(B-eB,B+eB),'C':((C-eC)//M,-(-(C+eC)//M))}
    if a>0 and C>eC and (B>=eB or (abs(B)+eB)**2<a*(C-eC)):
        return vals,None
    # Positives und negatives Wurzelpaar. Nur die positive gehört zur Ordnung.
    assert (a>0 and C+eC<0) or (a<0 and C-eC>0)
    def F(x):
        return a*x*x+2*B*x+C
    sign=1 if a>0 else -1
    d=10**grid
    lo,hi=0,10*d
    while hi-lo>1:
        k=(lo+hi)//2
        if sign*F(k*(M//d))<0:
            lo=k
        else:
            hi=k
    center=lo*(M//d)
    err=2*(M//d)
    assert center>err
    for s in (-1,1):
        x=center+s*err
        assert s*sign*F(x)>2*eB*x+eC
    vals['d']=(center-err,center+err)
    z=t[ref]+center
    dz=r[ref]+err
    f={i:(k*(z-t[i]),abs(k)*(dz+r[i])) for i,k in b.items()}
    f[len(t)]=(-sum(x for x,e in f.values()),sum(e for x,e in f.values()))
    assert sum(x for x,e in f.values())==0
    return vals,(z,dz,f)

def _inner(f,g):
    # Nullfortsetzung auf die nicht beteiligten Kanäle.
    v=e=0
    for i in f.keys() & g.keys():
        a,da=f[i]
        b,db=g[i]
        v+=a*b
        e+=abs(a)*db+abs(b)*da+da*db
    return (v-e)//M,-(-(v+e)//M)

def _decimal(k,up=False,d=12):
    q=M//10**d
    x=-((-k)//q) if up else k//q
    a,b=divmod(abs(x),10**d)
    return ('-' if x<0 else '')+str(a)+'.'+str(b).zfill(d)

def run(quellen,zentren=None):
    if not __debug__:
        raise RuntimeError('Ohne -O prüfen.')
    root=Path(quellen)
    model=_read(root/'Modell.json','785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3')[0]
    path=root/'versuch.py'
    assert sha256(path.read_bytes()).hexdigest()=='e168a02915c27ffe0cabe73a8b4e1607c4553ab1a508907e1eb17c6f9efaf5bf'
    roles=runpy.run_path(str(path))['roles']
    graphs={n:_graph(n,model,roles) for n in (25,26)}
    hulls,info={},{}
    def merge(key,vals,ok):
        status={'S2':ok,'Wurzel':'d' in vals}
        assert info.setdefault(key,status)==status
        out=hulls.setdefault(key,{})
        for k,(l,u) in vals.items():
            a,b=out.get(k,(l,u))
            out[k]=(min(l,a),max(u,b))
    count=0
    for n,t,r in _boxes(root,zentren or root.parent/'Zentren_neu.json'):
        count+=1
        first,extensions=graphs[n]
        v1,(x,dx,f)=_step(t,r,first,24,18)
        v1['G11']=_inner(f,f)
        merge('z1',v1,True)
        for X,(second,ok) in extensions.items():
            v2,result=_step(t+[x],r+[dx],second,18,n)
            if result:
                y,dy,g=result
                v2.update(G22=_inner(g,g),G12=_inner(f,g))
            merge('z2+'+','.join(map(str,X)),v2,ok)
    assert count==52
    return {'Boxen':count,'Varianten':{s:{**info[s],**{k:[_decimal(l),_decimal(h,True)]
        for k,(l,h) in bounds.items()}} for s,bounds in hulls.items()}}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('quellen',type=Path)
    p.add_argument('--zentren',type=Path)
    args=p.parse_args()
    print(json.dumps(run(args.quellen,args.zentren),ensure_ascii=False,indent=2))

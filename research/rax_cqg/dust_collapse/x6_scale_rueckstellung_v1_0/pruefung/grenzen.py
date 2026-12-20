# SPDX-License-Identifier: Apache-2.0
"""Rationale Neuauswertung der 832 Fälle. Quelle sind die archivierten Zeitboxen.
Kein Import von Code aus Vorarchiven für diese Rechnung.
"""
from fractions import Fraction as Q
from itertools import product
from zipfile import ZipFile
from io import BytesIO
import json

def boxes(folder):
    z=ZipFile(folder/'X6_SCALE_Stoerung18_Pruefpaket.zip')
    for component in ['Reaktionsspeicher','Kompensation','Schnittstellen','A7_Zweigwahl']:
        path=next(p for p in z.namelist() if p.endswith('/X6_SCALE_'+component+'_Pruefpaket.zip'))
        z=ZipFile(BytesIO(z.read(path)))
    get=lambda f:json.loads(z.read('X6_SCALE_A7_Zweigwahl/basis/'+f+'.json'))
    models=get('quellen/Modell')[0]
    old,new=get('quellen/Zeugen'),get('Zentren_neu')
    assert len(old)==22 and len(new)==31
    for j,v in enumerate(old):
        n=v['n']
        yield 'S1-%02d-N%d'%(j+1,n),models[str(n)],[(Q(x,10**72),Q(1,10**64)) for x in v['center'][:n]]
    for name,v in sorted(new.items()):
        n=int(name[:2])
        if name=='26_8.45_4_+1':
            assert Q(v[n+6])<-Q('1e-58')
            continue
        yield 'A7-'+name,models[str(n)],[(Q(x),Q(1,10**58)) for x in v[:n]]

def weights(E,z):
    past={i for i,j in E if j==z}
    return {i:(1,-9,16,-8,0)[min(4,sum((i,j) in E for j in past))] for i in past}

def root(times,b,ref):
    """Isoliere den positiven Abstand vom jeweils letzten Vorgänger.
    Die Schranken folgen aus entgegengesetzten Vorzeichen von A und C
    und aus zwei unabhängigen Einschliessungen des Funktionswerts.
    """
    t,r=times[ref]
    assert b[ref]==1
    A=sum(b.values())
    loB=hiB=Q(0)
    loC=hiC=Q(19)
    for i,k in b.items():
        if i==ref:continue
        v,e=times[i]
        l,h=t-r-v-e,t+r-v+e
        assert 0<l<=h
        loB+=min(k*l,k*h)
        hiB+=max(k*l,k*h)
        loC+=min(k*l*l,k*h*h)
        hiC+=max(k*l*l,k*h*h)
    assert (A<0<loC or hiC<0<A)
    def bracket(x):
        low=A*x*x+2*x*loB+loC
        high=A*x*x+2*x*hiB+hiC
        return (low,high) if A>0 else (-high,-low)
    L,U=Q(0),Q(2)
    assert bracket(L)[1]<0<bracket(U)[0]
    for _ in range(82):
        mid=(L+U)/2
        lo,hi=bracket(mid)
        if hi<0:L=mid
        elif lo>0:U=mid
        else:break
    assert U-L<Q(1,10**19) and bracket(L)[1]<0<bracket(U)[0]
    return (L,U),(t+(L+U)/2,r+(U-L)/2)

def dec(q,up=False,n=12):
    m=10**n
    k=-((-q*m)//1) if up else (q*m)//1
    a,b=divmod(abs(k),m)
    return ('-' if k<0 else '')+str(a)+'.'+str(b).zfill(n)

def geometry(folder):
    bounds=[]
    records=['Box;X;eta1;eta2;c1_min;c1_max;C_min;C_max']
    for name,model,times in boxes(folder):
        E=set(map(tuple,model['E']))
        n=len(times)
        S={18}|{i for i,j in E if j==18}
        assert S=={0,1,2,15,16,17,18,20}
        E1=E|{(i,n) for i in S}
        b=weights(E1,n)
        assert b[18]==1
        (l1,u1),t1=root(times,b,18)
        assert 0<l1<=u1<Q(4,25)
        for X in [(3,4),(3,5),(3,6),(3,4,5,6)]:
            past=S|set(X)|{n}
            assert all(i in past for i,j in E1 if j in past)
            b=weights(E1|{(i,n+1) for i in past},n+1)
            assert b[18]==-9
            (l2,u2),_=root(times+[t1],b,n)
            assert 0<l2<=u2<Q(36,25)
            for i,j in product([64,32],repeat=2):
                c1,d1=l1/(2*i),u1/(2*i)
                low=c1-9*(u1+u2)/(2*j)
                high=d1-9*(l1+l2)/(2*j)
                assert Q(1,1000)<c1<=d1<Q(1,400)
                assert -Q(9,40)<low<=high<0
                bounds.append((c1,d1,low,high))
                vals=[name,'+'.join(map(str,X)),'1/'+str(i),'1/'+str(j),
                      dec(c1),dec(d1,True),dec(low),dec(high,True)]
                records.append(';'.join(vals))
    assert len(bounds)==len(set(records[1:]))==832
    return dict(Faelle=len(bounds),c1=[dec(min(x[0] for x in bounds)),dec(max(x[1] for x in bounds),True)],
                C=[dec(min(x[2] for x in bounds)),dec(max(x[3] for x in bounds),True)]),('\n'.join(records)+'\n').encode()

def limits():
    J=Q(1,2)
    b=Q(1,4)
    gp=Q(35,16)
    H=8*(1+b*b)*J**2
    Y,D,C=Q(101,100),Q(26,25),Q(9,40)
    assert H==Q(17,8)<min(32*(Y-J)**4,2*D**2)
    dr=gp*b*D*J/4
    assert dr==Q(91,1280)
    j=Y+b*D+C
    assert j<Q(3,2)
    a=Q(7,12)+(gp*Q(3,2))**2/192+(b*gp*D)**2/256
    u=3*Q(121,50)-2*Q(3,2)**2
    assert a<Q('0.641') and u==Q('2.76')
    arch=[2*Q(29,64)**2,2+2*Q(99,64)**2]
    port=[2*(1-dr)**2,H+2*(1+dr)**2]
    base=Q(292,25)
    assert base+4==Q(392,25)
    return dict(Grundenergie=base+4,Archiv=arch,Arbeitsblock=port,
                Energie_nach_zwei_Fenstern=[base+x+y for x,y in zip(arch,port)],
                E_ohne_Zeiger_max=H,Y_max=Y,D_max=D,Zeigerabweichung_max=dr,
                Fehler_max=j,Schur_max=a,DeltaU_min=u)


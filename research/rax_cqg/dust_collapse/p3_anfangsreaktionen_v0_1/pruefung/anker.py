# SPDX-License-Identifier: Apache-2.0
"""Kontrolle der Nichtleere für H, k=32. Die drei Reaktionen sind hier je Ordnung separat vorgegeben."""
from modell import *
from decimal import Decimal as D,localcontext

def matrix(M):
    # Nur Vorschlag für die linke Inverse. Die nachfolgende Prüfung ist rational.
    b=10**85
    with localcontext() as ctx:
        ctx.prec=115
        a=[[D(v.numerator)/v.denominator for v in r]+[D(i==j) for j in range(len(M))]for i,r in enumerate(M)]
        for i in range(len(M)):
            k=max(range(i,len(M)),key=lambda j:abs(a[j][i]))
            a[k],a[i]=a[i],a[k]
            x=a[i][i]
            a[i]=[z/x for z in a[i]]
            for j,r in enumerate(a):
                if j!=i:
                    a[j]=[v-r[i]*w for v,w in zip(r,a[i],strict=True)]
        return [[Q(round(x*b),b) for x in r[len(M):]]for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def verify(record):
    n=record['N']
    src,c,o=graph(n)
    r=Q(1,10**28)
    T=n-1
    p=dict(zip(Z,[Q(0),Q(-1,10**14),Q(1,10**14),Q(0)],strict=True))
    j0=list(map(Q,record['J']))
    assert j0==list(map(Q,(['-.15303505','3.40154929','.44458061'] if n==25 else ['-.15129794','3.39691264','.46230185'])))
    x={0:Q(0),1:Q(1),2:2+Q(32,S),n+T:Q(1,2**20)}
    for i in (0,1,2,3,7,*Z):x[n+i]=Q(model[str(n)]['fixed'][str(n+i)])
    for j,t in zip(Z,target['H']['32'],strict=True):x[j]=Q(t)+(p[j]+sum(p.values()))/S
    free=[j for j in range(2*n)if j not in x]
    assert free==record['variables']
    x.update({i:Q(v,10**72)for i,v in zip(free,record['center72'],strict=True)})
    F=[4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    J=[i for i in range(n) if i not in (8,9,10,T)]
    assert len(F)+len(J)==len(free)==2*n-17
    def func(u):
        a=[Q(19)]*n
        b=[Q(0)]*n
        for j in range(n):
            for i,h in c[j].items():
                dt=u[j]-u[i]
                a[j]+=h*dt**2
                q=h*dt*u[n+j]
                b[i]+=q
                b[j]-=q
        assert sum(b)==0
        b[3]-=S*(u[3]-Q(19,6))
        b[7]-=S*(u[7]-7)
        return [a[j]for j in F]+[b[i]-p.get(i,0)-(j0[i] if i<3 else 0)for i in J]
    # Exakte zentrale Differenzen der quadratischen Gleichungen.
    f=func(x)
    columns=[]
    for i in free:
        plus=func(x|{i:x[i]+1});minus=func(x|{i:x[i]-1})
        columns.append([(u-v)/2 for u,v in zip(plus,minus,strict=True)])
    B=matrix(list(zip(*columns,strict=True)))
    h=[8*sum(map(abs,c[i].values()))for i in F]+[4*(sum(map(abs,c[i].values()))+sum(map(abs,o[i].values()))) for i in J]
    q=max(sum(abs(int(i==j)-dot(v,col))for j,col in enumerate(columns))+r*dot(list(map(abs,v)),h) for i,v in enumerate(B))
    e=max(abs(dot(v,f))for v in B)
    assert q<Q('0.000007') and e<Q('1e-71') and e+q*r<r
    gap=min(x[j]-x[i]-2*r for j in src for i in src[j])
    slack=min(min(x[n+j],1-x[n+j])-r for j in range(n)if j not in Z)
    assert slack>Q('9e-8') and gap>Q('.09') and all(x[n+j]==0 for j in Z)
    return j0,x[21],r

def check():
    raw=(BASE/'Anker.json').read_bytes()
    assert sha256(raw).hexdigest()=='bec2da9e0891626054a3523413a81bf237e58593c834186ef2f3ce7f51d492a6'
    data=json.loads(raw)
    assert [a['N'] for a in data]==[25,26]
    (u,t,r),(v,s,h)=map(verify,data)
    assert max(abs(j-k)for j,k in zip(u,v,strict=True))==Q('0.01772124')
    assert s-t-r-h>Q('0.000127')
    print('PASS | H, k=32, W=2048. Zwei lokal zertifizierte Lösungen bei verschiedenen J. Abstand 0,01772124.')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne Optimierung ausführen.')
    check()

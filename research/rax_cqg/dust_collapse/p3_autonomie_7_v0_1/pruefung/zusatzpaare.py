# SPDX-License-Identifier: Apache-2.0
"""H, k=32. Eingriff an 3 und Gegenpaare bei festem J. Standardbibliothek."""
from pathlib import Path
from hashlib import sha256
import sys
import json
if not __debug__:raise RuntimeError("Ohne Optimierung starten")
if __name__=='__main__':
    sys.path.insert(0,str(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent))
from modell import graph,model,target,Q,S,Z,EPS,BASE
from anker import matrix,dot

R=Q(1,10**31)
GRID=10**76
def case(rec,mode,sign):
    n=rec['N']
    src,c,o=graph(n)
    assert src[16]=={0,1,2,15} and src[19]=={0,1,2,15,16}
    assert all(j not in src[3] and 3 not in src[j] for j in (16,19))
    JA=list(map(Q,rec['J']))
    T=n-1
    x={0:Q(0),1:Q(1),2:2+Q(32,S),n+T:Q(1,2**20)}
    for i in (0,1,2,3,7,*Z):x[n+i]=Q(model[str(n)]['fixed'][str(n+i)])
    assert set(rec['variables'])==set(range(2*n))-set(x)-set(Z)
    x.update({i:Q(v,10**72)for i,v in zip(rec['variables'],rec['center72'],strict=True)})
    # Ganzzahliger Eingriff mit freiem w16 oder festes w16 und freie Hilfsvariable.
    if mode=='I':
        aux=n+16
    else:
        aux=2*n
        x[aux]={'u':Q(0),'d':Q(1,500),'W':Q(2048)}[mode]
    variables=[j for j in rec['variables'] if j!=n+16]+[aux]
    F=[4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    J=[i for i in range(n) if i not in (8,9,10,T)]
    assert len(F)+len(J)==len(variables)==2*n-17
    tau=dict(zip(Z,map(Q,target['H']['32']),strict=True))
    def controls(z):
        a=z[aux]
        if mode=='I':
            W,K,u,d=Q(2048+sign),S,Q(0),Q(1,500)
        if mode=='u':
            W,K,u,d=2048+Q(sign,20),S,a,Q(1,500)
        if mode=='d':
            W,K,u,d=Q(2048),S,Q(sign,10**9),a
        if mode=='W':
            W,K,u,d=a,(S if sign<0 else 2*S),Q(0),Q(1,500)
        p=dict(zip(Z,(Q(0),u-EPS*d/2,u+EPS*d/2,-2*u),strict=True))
        assert sum(p.values())==0
        fixed={j:tau[j]+p[j]/K for j in Z}
        return W,K,p,fixed
    def func(z):
        W,K,p,fixed=controls(z)
        u=z|fixed
        a=[Q(19)]*n
        b=[Q(0)]*n
        for j in range(n):
            for i,h in c[j].items():
                dt=u[j]-u[i]
                a[j]+=h*dt**2
                flow=h*dt*u[n+j]
                b[i]+=flow
                b[j]-=flow
        assert sum(b)==0
        b[3]-=S*(u[3]-Q(19,6))-(W-2048)
        b[7]-=S*(u[7]-7)
        return [a[j]for j in F]+[b[j]-p.get(j,0)-(JA[j]if j<3 else 0) for j in J]
    def linear(z):
        columns=[]
        for i in variables:
            plus=func(z|{i:z[i]+1});minus=func(z|{i:z[i]-1})
            columns.append([(u-v)/2 for u,v in zip(plus,minus,strict=True)])
        return matrix(list(zip(*columns,strict=True))),columns
    # Newton-Schritte geben nur ein Zentrum vor.
    for _ in range(12):
        f=func(x)
        B,cols=linear(x)
        dx=[dot(row,f) for row in B]
        e=max(map(abs,dx))
        if e<Q('1e-60'):break
        x.update({j:Q(round((x[j]-v)*GRID),GRID)for j,v in zip(variables,dx,strict=True)})
    else:
        raise ArithmeticError('Kein ausreichend genaues Zentrum erreicht')
    # Jede Zeit hängt mit Koeffizient <=1 von höchstens einer Variablen ab.
    H=[8*sum(map(abs,c[i].values())) for i in F]+[4*(sum(map(abs,c[i].values()))+sum(map(abs,o[i].values()))) for i in J]
    q=max(sum(abs(int(i==j)-dot(v,col))for j,col in enumerate(cols))+R*dot(list(map(abs,v)),H) for i,v in enumerate(B))
    W,K,p,fixed=controls(x)
    assert K>=S and R<W<4096-R
    assert all(abs(a)+2*R<Q('1e-7')for a in p.values())
    assert all(abs(controls(x|{aux:x[aux]+1})[3][j]-fixed[j])<=1 for j in Z)
    assert p[15]==0 and fixed[15]==tau[15]
    xx=x|fixed
    gap=min(xx[j]-xx[i]-2*R for j,pre in src.items() for i in pre)
    slack=min(min(xx[n+j],1-xx[n+j])-R for j in range(n)if j not in Z)
    if mode!='I':assert abs(W-2048)+R<Q('0.1')
    assert q<(Q('2.5e-8') if mode=='I' else Q('4.1e-9')) and e<Q('2e-67')
    def bounds(q):return q-R,q+R
    wlo,whi=bounds(x[n+19]);alo,ahi=bounds(x[aux])
    # Ausgaben der Einschliessungen nach aussen in Einheiten 10^-18.
    print(n,mode,sign,'w16' if mode=='I' else 'Hilfsvariable',alo*10**18//1,-(-ahi*10**18//1),
          'w19',wlo*10**18//1,-(-whi*10**18//1))
    assert gap>Q('.09') and slack>Q('9e-8')
    assert q<Q('0.01')and e<Q('1e-57')and e+q*R<R
    return x[aux],x[n+16],x[n+19]

def run():
    raw=(BASE/'Anker.json').read_bytes()
    assert sha256(raw).hexdigest()=='bec2da9e0891626054a3523413a81bf237e58593c834186ef2f3ce7f51d492a6'
    for rec in json.loads(raw):
        _,i,j=case(rec,'I',0)
        _,h,l=case(rec,'I',1)
        assert h-i-2*R>Q('3.049e-6') and l-j-2*R>Q('7.57e-8')
        print('W=2048 und 2049. Mindestabstände w16 und w19 in 10^-18',
              (h-i-2*R)*10**18//1,(l-j-2*R)*10**18//1,flush=True)
        for mode in ('u','d','W'):
            x,a,b=case(rec,mode,-1)
            y,c,d=case(rec,mode,+1)
            assert a==c
            thresholds={'u':Q('2.4e-9'),'d':Q('4e-10'),'W':Q('2.7e-12')}
            v=abs(d-b)-2*R
            assert v>thresholds[mode] and abs(y-x)>2*R
            print('Mindestabstand w19 in 10^-18',v*10**18//1)
    print('PASS | 2 ganzzahlige W-Paare mit festem J, 6 Gegenpaare mit festem J und w16, 16 lokale Existenzzertifikate.')
if __name__=='__main__':run()

"""Lossless one-photon dilation. No fits, detector data or stored predictions."""
import sys, math, cmath, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import compute, diag, gram_rows, sub, sum_all

def eye(n):
    return [[complex(i==j) for j in range(n)] for i in range(n)]

def adj(m):
    return [[complex(x).conjugate() for x in c] for c in zip(*m)]

def mul(a,b):
    assert len(a[0])==len(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def err(a,b):
    assert len(a)==len(b) and len(a[0])==len(b[0])
    return max(abs(x-y) for ra,rb in zip(a,b) for x,y in zip(ra,rb))

def inverse(a):
    n=len(a)
    y=[u+v for u,v in zip(a,eye(n))]
    for k in range(n):
        p=max(range(k,n),key=lambda j:abs(y[j][k]))
        y[k],y[p]=y[p],y[k]
        assert abs(y[k][k])>1.e-12
        y[k]=[x/y[k][k] for x in y[k]]
        for i in range(n):
            if i!=k:y[i]=[x-y[i][k]*z for x,z in zip(y[i],y[k])]
    return [r[n:] for r in y]

def diagonalize(f):
    n=len(f); U=eye(n)
    assert err(f,adj(f))<1.e-11
    for rep in range(60):
        a=mul(mul(adj(U),f),U)
        v,p,q=max((abs(a[i][j]),i,j) for i in range(n) for j in range(i+1,n))
        if v<3.e-15:break
        ph=a[p][q]/v
        t=0.5*math.atan2(2*v,(a[p][p]-a[q][q]).real)
        c,s=math.cos(t),math.sin(t)
        G=eye(n)
        G[p][p],G[p][q],G[q][p],G[q][q]=ph*c,-ph*s,s,c
        U=mul(U,G)
    else:raise ValueError('Jacobi did not converge')
    lam=[a[i][i].real for i in range(n)]
    assert min(lam)>-1.e-12 and max(lam)<1+1.e-12
    return U,[min(1.,max(0.,x)) for x in lam]

def rows(m):
    return [[complex(x)/math.sqrt(d) for x in h] for d,h in gram_rows(m)]

def stochastic(P,A,B):
    # R^* R = P-A on its exact support. Compute L with R^* L R = B-A.
    factors=gram_rows(sub(P,A))
    J=[next(j for j,z in enumerate(h) if z.r or z.i) for _,h in factors]
    R=rows(sub(P,A))
    T=inverse([[row[j] for j in J] for row in R])
    D=sub(B,A)
    F=mul(mul(adj(T),[[complex(D[i][j]) for j in J] for i in J]),T)
    U,lam=diagonalize(F)
    return rows(A)+mul(adj(U),R), [[1.,0.,0.]]+[[0.,x,1.-x] for x in lam]

def gates(W):
    # Rectangular QR by adjacent two-mode rotations. Replay is the reverse.
    v=[list(r) for r in W]
    m,n=len(v),len(v[0])
    assert m>=n
    rotations=[]
    for k in range(n):
        for j in range(m-1,k,-1):
            i=j-1
            if abs(v[j][k])<1.e-16:continue
            x,y=v[i][k],v[j][k]
            r=math.hypot(abs(x),abs(y))
            x,y=x/r,y/r
            v[i],v[j]=([x.conjugate()*a+y.conjugate()*b for a,b in zip(v[i],v[j])],
                        [-y*a+x*b for a,b in zip(v[i],v[j])])
            rotations.append([i,j,math.atan2(abs(y),abs(x)),cmath.phase(x),cmath.phase(y)])
    return {'input_phases':[cmath.phase(v[k][k]) if k<n else 0. for k in range(m)],
            'mixers':rotations[::-1]}

def replay(c):
    n=len(c['input_phases'])
    w=eye(n)
    for i,p in enumerate(c['input_phases']):w[i][i]=cmath.exp(1j*p)
    for i,j,theta,alpha,beta in c['mixers']:
        assert 0<=i<j==i+1<n
        x=math.cos(theta)*cmath.exp(1j*alpha)
        y=math.sin(theta)*cmath.exp(1j*beta)
        w[i],w[j]=([x*a-y.conjugate()*b for a,b in zip(w[i],w[j])],
                    [y*a+x.conjugate()*b for a,b in zip(w[i],w[j])])
    return w

def compile_cases(cases):
    objects=[]
    for a,g,d,p,A,B,r,s in cases:
        P=diag(p)
        e=[math.sqrt(t) for t in p]
        for name,targets,m in zip(('A','B','joint','classical'),
                    ([A,sub(P,A)],[B,sub(P,B)],[A,sub(B,A),sub(P,B)],[A,sub(B,A),sub(P,B)]),s):
            if name=='classical':
                V,map_out=stochastic(P,A,B)
            else:
                V=[];map_out=[]
                for k,x in enumerate(targets):
                    block=rows(x);V+=block
                    map_out+=[[float(j==k) for j in range(len(targets))] for _ in block]
            assert len(V)==m
            V=[[z/y for z,y in zip(row,e)] for row in V]
            device=gates(V)
            objects.append({'case':[a,g,d],'profile':name,'modes':m,'input':e,
                    'readout':map_out,'optical_network':device})
    return objects

def verify(configs,cases):
    table={(a,g,d):(p,A,B,s) for a,g,d,p,A,B,r,s in cases}
    worst=[0.,0.,0.]
    seen=set()
    for obj in configs:
        case=tuple(obj['case']);name=obj['profile'];m=obj['modes']
        assert (case,name) not in seen
        seen.add((case,name))
        p,A,B,s=table[case];P=diag(p)
        assert m==s[('A','B','joint','classical').index(name)]
        X={'A':[A,sub(P,A)],'B':[B,sub(P,B)]}.get(name,[A,sub(B,A),sub(P,B)])
        V=replay(obj['optical_network'])
        assert len(V)==m and len(obj['readout'])==m and len(obj['input'])==3
        assert max(abs(x-math.sqrt(y)) for x,y in zip(obj['input'],p))<1.e-14
        worst[0]=max(worst[0],err(mul(adj(V),V),eye(m)))
        for rule in obj['readout']:
            assert len(rule)==len(X) and abs(sum(rule)-1)<1e-14 and min(rule)>=0
            if name!='classical':assert max(rule)==1.
        for k,x in enumerate(X):
            # All matrix elements: holds for every input superposition, not just sqrt(p).
            Q=[[sum(V[l][i].conjugate()*V[l][j]*obj['readout'][l][k] for l in range(m))
                      for j in range(3)] for i in range(3)]
            E=[[complex(x[i][j])/math.sqrt(p[i]*p[j]) for j in range(3)] for i in range(3)]
            worst[1]=max(worst[1],err(E,Q))
            y=sum(abs(sum(v*t for v,t in zip(row,obj['input'])))**2 *rule[k]
                         for row,rule in zip(V,obj['readout']))
            worst[2]=max(worst[2],abs(y-float(sum_all(x))))
    assert len(seen)==4*len(table)==48 and max(worst)<1.e-11
    return worst

if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne -O ausführen')
    c=compute();cfg=compile_cases(c)
    w=verify(cfg,c)
    if '--json' in sys.argv:print(json.dumps(cfg,indent=2,allow_nan=False))
    else:print('PASS 48 Netzwerke, max. Fehler Unitarität / Effekte / Standardsignal',w)

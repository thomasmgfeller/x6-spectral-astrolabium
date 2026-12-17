# SPDX-License-Identifier: Apache-2.0
"""Nichtlineare Messzellen für X6 #541."""
from pathlib import Path
import sys, json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'old'))
from modell import Model,Q,D,dec,controls,force_der,K,Z,S,inv,trans,norm
from collections import defaultdict
from functools import lru_cache
from math import lcm
W=(2042,2054,2051)
USE=(0,1,3,7,8)
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def read(f):return json.loads((ROOT/'old'/'daten'/(f+'.json')).read_text())
def zparam(p):
    k,m,a,b,c=p;h=k*m
    return [k,h,h*a,h*b,h*c]
def unparam(t):
    k,h,a,b,c=t
    return [k,h/k,a/h,b/h,c/h]
def basic(q,x,p,w):
    g,A,B=q.eq(x,p,w)
    k,h,*_=zparam(p)
    return g,A,[[b[0]-p[1]*b[1]/k,b[1]/k-sum(a*d for a,d in zip(p[2:],b[2:]))/h,*(d/h for d in b[2:])] for b in B]
def system(q,p,X,obs):
    m=len(q.idx);r=3*m+5; n=q.n
    G=[]; L=[]
    g0,A0,B0=basic(q,X[0],p,W[0])
    for t,(x,w) in enumerate(zip(X,W)):
        g,A,B=basic(q,x,p,w)
        G+=sub(g,g0) if t else g
        for i in range(m):
            u=[Q(0)]*r
            u[:m]=sub(A[i],A0[i]) if t else A[i]
            if t:u[m*t:m*(t+1)]=A[i]
            u[-5:]=sub(B[i],B0[i]) if t else B[i]
            L.append(u)
    acts=controls(X[0])+controls(X[1])+[X[0][n+4]]
    for a in USE:
        u=[Q(0)]*r
        if a==8:u[q.idx.index(n+4)]=Q(1)
        else:
            for j,t in enumerate(Z):
                v=Q(K)*((j==a%4)-Q(1,5))
                for b in range(1+int(a>=4)):u[b*m+q.idx.index(t)]=v
        L.append(u);G.append(acts[a]-obs[a])
    return G,L
@lru_cache(None)
def polynomial(n):
    q=Model(n);I=q.idx;m=len(I)
    poly=defaultdict(lambda:defaultdict(Q))
    def ins(i,j,k,c):
        if i in I and j in I and k in I:
            x,y=sorted((I.index(j),I.index(k)))
            poly[(x,y)][I.index(i)]+=c
    for i,j,c in q.r:
        for t,l in ((j,1),(i,-1)):
            ins(i,n+j,t,c*l);ins(j,n+j,t,-c*l)
            for u,f in ((j,1),(i,-1)):ins(n+j,t,u,-c*l*f/2)
    x=list(map(Q,q.seed()))
    A,B,C=[q.eq(x,list(map(Q,[k,h,0,0,0])),2042)[1] for k,h in ((0,0),(1,0),(1,1))]
    for i in range(m):
        for j in range(m):
            for h,c in enumerate((B[i][j]-A[i][j],C[i][j]-B[i][j])):
                if c:poly[(j,3*m+h)][i]+=c
    out=defaultdict(lambda:defaultdict(Q))
    for (a,b),v in poly.items():
        for i,c in v.items():
            if not c:continue
            out[a,b][i]+=c
            for d in (m,2*m):
                if b>=3*m:out[d+a,b][d+i]+=c
                else:
                    out[a,d+b][d+i]+=c;out[b,d+a][d+i]+=c;out[d+a,d+b][d+i]+=c
    return {k:dict(v)for k,v in out.items()}
from modell import solve, mv
from inverse import begin
def fit(n,obs):
    # Gemeinsamer Newton-Vorschlag für die fünf Ausgänge, adaptiert aus
    # #541/inverse.py und zusatz.py. Keine Kenntnis von Ordnung oder Ziel
    # im Datensatz erforderlich. Beide Ordnungen werden separat gerechnet.
    q,p,X=begin(n)
    for it in range(24):
        u=[];T=[];R=[];E=[]
        for w,x in zip(W[:2],X,strict=True):
            g,A,B=q.eq(x,p,w)
            h=q.padded(solve(A,[[a]+b for a,b in zip(g,B)]))
            H=trans(h);u.append(H[0]);T.append([row[1:] for row in h])
            R+=trans(list(map(force_der,H[1:])))
            E.extend(a-b for a,b in zip(controls(x),force_der(H[0])))
        E.append(X[0][n+4]-u[0][n+4]);R.append(T[0][n+4])
        dp=[v[0] for v in solve([R[i] for i in USE],[[E[i]-dec(obs[i])] for i in USE])]
        dx=[[a+b for a,b in zip(z,mv(L,dp))] for L,z in zip(T,u)]
        if max(norm(dp),norm(dx[0]),norm(dx[1]))<D('1e-65'):break
        p=[a+b for a,b in zip(p,dp)]
        X=[[a-b for a,b in zip(x,v)] for x,v in zip(X,dx)]
    else:raise ValueError("kein lokaler Fit")
    y,_=q.solve(p,2051,X[1])
    return q,list(map(Q,p)),[list(map(Q,x))for x in X+[y]]
def words():
    a=read('Zusatzmessung')
    obs={i:list(map(Q,v['forces']+[v['w4']['9']])) for i,v in a.items()}
    for i,v in json.loads((ROOT/'pair'/'certificate.json').read_text()).items():
        obs[i[:-1]]=[Q(x,b) for x,b in zip(v['packet'],[10**13]*8+[10**9])]
    return obs

# Arithmetik ab hier exakt, einschliesslich aufwärts gerundeter Schranken.
# U ist der Nenner der diskreten Betragsgrenzen, V derjenige der Newton-Matrix.
U=10**34
V=10**65
ERR=Q('1.117e-11')
CHK=(2,4,5,6)
def ceil(x):return -((-x.numerator)//x.denominator)
def upper(x):return ceil(x*U)
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True) if x and y)
def num(x):return str(dec(x))
def io(q,X):
    n=q.n
    return [X[2][n+9]-X[2][n+8]]+[ (controls(X[0])+controls(X[1]))[a] for a in CHK ]
def monitors(q):
    # Zeilen der exakten linearen Funktionale D, A2, A4, A5, A6.
    m=len(q.idx);n=q.n
    rows=[]
    v={q.idx.index(n+j)+d:Q(e) for j,e in ((9,1),(8,-1)) for d in (0,2*m)}
    rows.append(v)
    for a in CHK:
        rows.append({q.idx.index(j)+d*m:Q(K)*((a%4==i)-Q(1,5))
                     for i,j in enumerate(Z) for d in range(1+int(a>=4))})
    return rows
def polynomial_test(q,p,X,obs,g,L):
    # Ohne Gleitkomma. Vergleicht die gesamte Entwicklung mit direkter
    # Auswertung des Modells an rational verschobenen Zuständen.
    m=len(q.idx)
    for seed in (17,53):
        z=[Q(((i+seed)**3*seed)%139-69,10**7) for i in range(len(g))]
        Y=[x[:] for x in X]
        for t in range(3):
            for j,i in enumerate(q.idx):
                Y[t][i]+=z[j]+(z[j+t*m] if t else 0)
        v=unparam([a+b for a,b in zip(zparam(p),z[-5:])])
        s,_=system(q,v,Y,obs)
        h=[u+dot(a,z) for u,a in zip(g,L)]
        for (a,b),vals in polynomial(q.n).items():
            for i,c in vals.items():h[i]+=c*z[a]*z[b]
        assert s==h
        assert [dot(z,[row.get(i,0) for i in range(len(z))]) for row in monitors(q)]==sub(io(q,Y),io(q,X))
def linop(q,g,L):
    size=len(L)
    R=[[round(Q(x)*V) for x in row] for row in inv([list(map(dec,u)) for u in L])]
    # R/V ist NIE als exakte Inverse vorausgesetzt.
    H=lcm(*(v.denominator for row in L for v in row))
    cols=[[(i,v.numerator*(H//v.denominator)) for i,v in enumerate(c) if v] for c in trans(L)]
    defect=max(sum(abs((V*H if i==j else 0)-sum(r[k]*x for k,x in c)) for j,c in enumerate(cols)) for i,r in enumerate(R))
    assert defect*10**50 < V*H
    # Zusatzzeilen werden VOR Betragsbildung kombiniert.
    mat=[[5*v for v in r] for r in R]
    for row in monitors(q):
        assert sum(map(abs,row.values())) < 10**7
        out=[sum(int(5*v)*R[k][i] for k,v in row.items()) for i in range(size)]
        assert all((5*v).denominator==1 for v in row.values())
        mat.append(out)
    # Alle Residuen und einheitliche Schranke für (I-RA) auf der ganzen Box.
    Y=lcm(*(v.denominator for v in g))
    g0=[v.numerator*(Y//v.denominator) for v in g]
    assert all(abs(dot(row,g0))*10**40 < Y*5*V for row in mat)
    # 10^-40 + 10^7 · 2 · 10^-50 < 1/U, für jede Auswertungszeile
    P=polynomial(q.n)
    den=lcm(*(v.denominator for row in P.values() for v in row.values()))
    fac=5*V*den
    poly=[[(i,v.numerator*(den//v.denominator)) for i,v in vals.items()] for vals in P.values()]
    # Kürzen auf ganze Vielfache von 10^-26, stets zur sicheren Seite.
    C=10**26
    rows=[[(abs(sum(row[i]*v for i,v in part))*C+fac-1)//fac for part in poly] for row in mat]
    return [row[-5:] for row in mat],list(P),rows,C
def images(model,t):
    _,pairs,rows,C=model
    y=[t[a]*t[b] for a,b in pairs]
    den=U*C
    # Abstände sind in Einheiten 1/U. Der Zusatz 1 deckt Defekt und Rest.
    return [1+(sum(map(int.__mul__,row,y))+den-1)//den for row in rows]
def inside(p):
    k,h,*_=zparam(p)
    return 50<k+Q('0.1') and k-Q('0.1')<160 and h+2>2*(k-Q('0.1')) and h-2<6*(k+Q('0.1'))
def radius(q):return [U//10**5]*(3*len(q.idx))+[U//10]+[2*U]*4
def checks(q,p,X,obs,model,test,steps=15):
    y,places,force22=test
    t=radius(q)
    e4=Q(1,2*10**places)+ERR
    if abs(X[0][q.n+4]-y[8])>Q('1e-5')+e4:return {'out':'w4'}
    width=[Q('5e-14')]*2+[Q(1,2*10**force22)]*2+[e4]
    delta=[y[a]-obs[a] for a in USE]
    shift=[Q(dot(r,delta),5*V) for r in model[0]]
    lin=[Q(dot(list(map(abs,r)),width),5*V) for r in model[0]]
    total=[upper(abs(x)+a)for x,a in zip(shift,lin)]
    io0=io(q,X)
    for it in range(1,steps+1):
        e=images(model,t)
        # Feasibility of each coordinate interval and each unused measurement
        for j,lim in enumerate(t):
            if abs(shift[j])-lin[j]>Q(lim+e[j],U):return {'out':'box','step':it,'j':j}
        for a in range(4):
            j=len(t)+1+a
            gap=abs(io0[1+a]+shift[j]-y[CHK[a]])-lin[j]-Q(e[j],U)-Q('5e-14')
            if gap>0:return {'out':'control','step':it,'j':CHK[a],'gap_floor':str(int(gap*U))}
        nxt=[min(v,z+u)for v,z,u in zip(t,total,e)]
        if nxt==t:break
        t=nxt
    def output(j,base):
        z=base+shift[j]
        lo=((z-lin[j])*U).__floor__()-e[j]
        hi=upper(z+lin[j])+e[j]
        return [lo,hi]
    interval=output(-5,io0[0])
    zp=[output(j,c) for j,c in zip(range(-10,-5),zparam(p))]
    def quotient(a,b):
        assert b[0]>0
        v=[Q(i*U,j) for i in a for j in b]
        return [min(v).__floor__(),ceil(max(v))]
    pars=[zp[0],quotient(zp[1],zp[0])]+[quotient(v,zp[1]) for v in zp[2:]]
    return dict(D=interval,theta=pars,step=it,linear=upper(lin[-5]),nonlinear=e[-5])
@lru_cache(None)
def readings():
    words0=words()
    tests={k:(a,9,13)for k,a in words0.items()}
    zz=json.loads((ROOT/'caltest'/'eichung.json').read_text())['pairs']
    for i,data in zz.items():
        tests[i]=(words0[i[:3]][:8]+[Q(data["w4_10"],10**10)],10,13)
        # Auch die bei Eichfehler möglichen Nachbarzellen auf neun Stellen.
        word=words0[i[:3]]
        tests['R'+i]=(word[:8]+[word[-1]+(1 if i.endswith('+') else -1)*Q('1e-9')],9,13)
    f=json.loads((ROOT/'fixed.json').read_text())
    for key,r in f.items():
        n=str(r['n'])
        word=words0['N'+n][:]
        tests['M'+n]=(word[:],10,13)
        for a,b in zip((3,7),r['P22_14']):word[a]=Q(b,10**14)
        tests[key]=(word,10,14)
    return tests
def analysis(task):
    key,n=task
    obs=words()[key]
    q,p,X=fit(n,obs)
    assert 0<X[0][n+4]-Q('1e-5') and X[0][n+4]+Q('1e-5')<Q('.012')
    result=dict(n=n,key=key,p=list(map(num,p)),X=[list(map(num,x)) for x in X])
    if not inside(p):
        result['skipped']='material'
        return result
    g,L=system(q,p,X,obs)
    polynomial_test(q,p,X,obs,g,L)
    model=linop(q,g,L)
    result['cases']={i:checks(q,p,X,obs,model,t) for i,t in readings().items()}
    return result
def raw(obj):return json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False)+'\n'
def aggregate(charts):
    # Die festen Ganzzahlgrenzen in dieser Datei haben die Einheit 10^-34.
    out={}
    for label,(y,w4places,fplaces) in readings().items():
        rows=[(z['n'],z['cases'][label]) for z in charts if 'cases' in z and 'D' in z['cases'][label]]
        assert rows
        def hull(seq):return [min(v[0] for v in seq),max(v[1]for v in seq)]
        Dlo,Dhi=hull([r['D'] for n,r in rows])
        out[label]=dict(D=[Dlo,Dhi],n=sorted(set(n for n,r in rows)),boxes=len(rows),
             decision='+' if Dlo>0 else '-' if Dhi<0 else '?',
             theta=[hull([r['theta'][i] for n,r in rows]) for i in range(5)],
             w4_digits=w4places,P22_digits=fplaces,measurements=list(map(num,y)))
    return out
def run(pool):
    charts=pool.map(analysis,[(k,n)for k in words()for n in (25,26)],chunksize=1)
    return {'boxen.json':raw(charts),'intervalle.json':raw(aggregate(charts))}
if __name__=='__main__':
    if not __debug__:raise SystemExit('Optimierung deaktivieren.')
    from multiprocessing import Pool
    with Pool(4) as pool:
        for file,data in run(pool).items():
            if '--generate' in sys.argv:(ROOT/file).write_bytes(data.encode())
            else:assert (ROOT/file).read_bytes()==data.encode()
            print(file,'PASS')

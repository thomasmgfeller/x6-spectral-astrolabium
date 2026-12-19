# SPDX-License-Identifier: Apache-2.0
"""S4. Zwei simultane Fortsetzungsnachweise mit rationaler Arithmetik."""
import csv, io, json, sys
from fractions import Fraction as Q
from pathlib import Path
from math import lcm
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'quellen'
sys.path.insert(0,str(SRC))
import kontrollweg as kw
import gegenprobe
import wirkung as s1
import versuch as s2
if not __debug__: raise RuntimeError('Ohne -O starten.')
A=(0,1,2); Z=(15,17,20,22); E=Q(1,10**11); K=2**22; S=2**21
FIX=(0,1,2,3,7,*Z)
def data():
    m,tab=json.loads((SRC/'Modell.json').read_bytes())
    rows=json.loads((SRC/'Zeugen.json').read_bytes())
    plan=json.loads((SRC/'Plan.json').read_bytes())
    assert len(rows)==22 and sum(len(t) for t in tab.values())==76
    assert all(Q(t[1])==Q(t[2]) for a in tab.values() for t in a.values())
    assert {(r['n'],Q(r['d'])) for r in rows}=={(n,Q(j,10**6)) for n in (25,26)
                   for j in plan['pruefe_16']+plan['pruefe_19']}
    return m, list(map(Q,tab['H']['32'])),rows

def graph(n,model):
    rel=set(map(tuple,model['E']))
    twin=lambda i:20 if i==17 else 17 if i==20 else i
    assert rel=={(twin(i),twin(j)) for i,j in rel}
    _,c,_=s1.kernels(range(n),rel,s1.marks)
    assert c==kw.kopplungen(n,model['E'])
    c={ij:Q(a) for ij,a in c.items()}
    twins,r,other=s2.roles(rel,A,(3,7))
    assert twins=={17,20} and r==18
    assert s2.kernel(rel,other)==c|{(17,18):Q(1)}
    line={7:16,8:-8,18:1,21:-9,22:1,23:16,24:-8 if n==25 else 16}
    for i in twins:
        assert {j:v for (k,j),v in c.items() if k==i and v}==line|{18:1-E*int(i==17)}
    assert sum(map(abs,line.values()))=={25:59,26:67}[n]
    assert Q(model['fixed'][str(n+7)])*16>8*Q(1,2**20)
    return rel,c

def make(row,model,tau):
    n=row['n'];d=Q(row['d']);T=n-1
    assert (row['g'],row['k'],row['K'],row['W'])==('H',32,K,2049)
    u=[Q(k,10**72) for k in row['center']]
    assert u[:3]==[0,1,2+Q(32,S)] and u[n+16]==Q(row['x'])
    assert all(u[n+j]==Q(model['fixed'][str(n+j)]) for j in (0,1,2,3,7))
    assert u[n+T]==Q(1,2**20) and all(u[n+j]==0 for j in Z)
    assert tau[1]==tau[2]
    for j,v in zip(Z,tau,strict=True): u[j]=v
    return u

def eval_system(n,u,c0,d,z,flat=False,strength=Q(1)):
    """Pfad I: z = relative Aufteilung. Pfad II: z = Rücknahme des gemeinsamen Abzugs."""
    T=n-1
    if flat: m=1-(1-z)*E/2; delta=x=Q(0)
    else: m=1-E/2; delta=E*z*strength; x=E*z*d/K
    c=c0|{(17,18):m-delta/2,(20,18):m+delta/2}
    t=u[:n];w=u[n:]; mean=u[17]
    assert mean==u[20]
    t[17]-=x/2;t[20]+=x/2
    p={15:0,17:-K*x/2,20:K*x/2,22:0}
    # Analytischer Aufbau der Jacobi-Matrix. Erste n Zeilen J, danach F.
    J=[Q(0)]*n;F=[Q(19)]*n
    M=[[Q(0)]*(2*n) for _ in range(2*n)]
    for (i,j),a in c.items():
        if not a:continue
        h=t[j]-t[i]; v=a*h; b=a*w[j]
        J[i]+=v*w[j];J[j]-=v*w[j];F[j]+=v*h
        M[i][i]-=b;M[i][j]+=b;M[j][i]+=b;M[j][j]-=b
        M[i][n+j]+=v;M[j][n+j]-=v
        M[n+j][i]-=2*v;M[n+j][j]+=2*v
    J[3]-=S*(t[3]-Q(19,6))-1;J[7]-=S*(t[7]-7)
    M[3][3]-=S;M[7][7]-=S
    for i,v in p.items():J[i]-=v
    assert (F,J)==s2.differences(t,w,c,2049,p,None)
    out={j:Q(c[17,j]+a)/2 for (i,j),a in c.items() if i==20}
    L=sum(b*w[j] for j,b in out.items())
    D=t[18]-mean
    assert J[20]-J[17]==delta*w[18]*D-(K+L)*x
    jrows=[j for j in range(3,T) if j not in (8,9,10)]
    frows=[4,5,6,11,12,13,14,16,18,19,21,*range(23,T)]
    fixed={*A,*Z,9,10}|{n+i for i in (*FIX,16,T)}
    # Bei Nullimpuls sind die beiden Quellengleichungen identisch.
    J[17]+=J[20];M[17]=[a+b for a,b in zip(M[17],M[20])]
    if flat:
        assert J[20]*2==J[17]
        jrows.remove(20);fixed.add(n+18)
    else:
        J[20]=w[18]*D-d/strength*(1+L/K)
        M[20]=[Q(0)]*(2*n)
        M[20][18]=w[18];M[20][n+18]=D
        for j,b in out.items():M[20][n+j]-=d*b/(strength*K)
    free=[i for i in range(2*n) if i not in fixed]
    eq=jrows+[n+i for i in frows]
    assert len(eq)==len(free)==2*n-20-int(flat)
    obs=[*A,8,9,10,T,n+8,n+9,n+10,2*n-1]
    G=J+F
    return ([G[i] for i in eq],[[M[i][k] for k in free] for i in eq],free,
            [G[i] if i<n else -G[i]/2 for i in obs],
            [[M[i][k] if i<n else -M[i][k]/2 for k in free] for i in obs])

def scaled(f,M):
    den=lcm(*(a.denominator for a in f),*(a.denominator for r in M for a in r))
    def toint(a):return a.numerator*(den//a.denominator)
    return den,list(map(toint,f)),list(zip(*[list(map(toint,r)) for r in M]))

def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))

def proposal(M):
    # Dezimalrechnung liefert nur eine Vermutung. Test von I-BM mit ganzen Zahlen.
    from decimal import Decimal as D,localcontext
    n=len(M);scale=10**65
    def dec(x):return D(x.numerator)/D(x.denominator)
    with localcontext() as ctx:
        ctx.prec=90
        rows=[[dec(x) for x in row]+[D(i==j) for i in range(n)] for j,row in enumerate(M)]
        for j in range(n):
            k=max(range(j,n),key=lambda i:abs(rows[i][j]))
            rows[k],rows[j]=rows[j],rows[k]
            div=rows[j][j]
            rows[j]=[x/div for x in rows[j]]
            for i in range(n):
                if i==j or not rows[i][j]:continue
                a=rows[i][j]
                rows[i]=[x-a*y for x,y in zip(rows[i],rows[j])]
        return [([int(x*scale) for x in row[n:]],scale) for row in rows]

def bern(vec):
    # Vier Werte auf 0, 1/3, 2/3, 1 in kubische Bernstein-Koeffizienten umrechnen.
    a,b,c,d=vec
    u=[(-5*x+18*y-9*z+2*w)/6 for x,y,z,w in zip(a,b,c,d)]
    v=[(2*x-9*y+18*z-5*w)/6 for x,y,z,w in zip(a,b,c,d)]
    return [a,u,v,d]
def bern_mat(mats):
    return [list(t) for t in zip(*(bern(z) for z in zip(*mats)))]
def cert(n,u,c,d,flat=False,verbose=False):
    f1,M1,free,_,_=eval_system(n,u,c,d,Q(1),flat)
    inv=proposal(M1)
    move=[Q(0)]*(2*n)
    if flat:
        for i,(row,den) in zip(free,inv):
            move[i]=Q(round(-dot(row,f1)*10**65/den),10**65)
    def system(z):
        v=[x+z*y for x,y in zip(u,move)]
        result=eval_system(n,v,c,d,z,flat)
        if z in (0,1,-1):gegenprobe.polynomial(n,v,c,d,z,flat,Q(1),result)
        return result
    if flat:
        F,M,_,O,H=zip(*(system(Q(i,3)) for i in range(4)))
        F,M,O,H=bern(F),bern_mat(M),bern(O),bern_mat(H)
        mid=system(Q(1,2))
        for arr,arr1 in zip((F,O,*zip(*M),*zip(*H)),(mid[0],mid[3],*mid[1],*mid[4])):
            assert all(a+3*b+3*g+h==8*w for (a,b,g,h),w in zip(zip(*arr),arr1))
    else:
        F,M,_,O,H=zip(system(Q(0)),system(Q(1)))
        f0,M0=F[0],M[0]
        v,B,_,r,C=system(Q(1,2))
        for t,a,b in zip([v,r,*B,*C],[f0,O[0],*M0,*H[0]],[f1,O[1],*M1,*H[1]]):
            assert all(4*e==3*i+j for e,i,j in zip(t,a,b))
        assert system(Q(-1))==system(Q(1))
    e=eta=beta=Q(0)
    for D,b,cols in (scaled(f,Mp) for f,Mp in zip(F,M)):
        for i,(row,den) in enumerate(inv):
            beta=max(beta,Q(sum(map(abs,row)),abs(den)))
            p=D*den
            e=max(e,abs(Q(dot(row,b),p)))
            eta=max(eta,Q(sum(abs(int(i==j)*p-dot(row,col)) for j,col in enumerate(cols)),abs(p)))
    assert max(map(abs,c.values()))<80 and 2*(n-1)*8*80+2<10**5
    R=Q(1,10**26) if not flat else Q(1,10**15)
    q=eta+beta*10**5*R
    if verbose: print(n,float(d),flat,'e beta eta q',*[float(a) for a in (e,beta,eta,q)],'R',float(R),flush=True)
    assert q<1 and e+q*R<R,(n,d,flat,float(e),float(q))
    dist=max(map(abs,move))+R
    assert min(u[j]-u[i] for i,j in c)>2*dist+E*d/K+Q('0.08')
    assert min(min(u[n+j],1-u[n+j])for j in range(n) if j not in Z)>dist+Q(9,10**8)
    err=[max(sum(map(abs,a)) for a in arr)*R+10**5*R**2/2 for arr in zip(*H)]
    seq=[(min(t)-s,max(t)+s) for t,s in zip(zip(*O),err)]
    assert seq[4][1]<0<seq[5][0] and sum(a for a,b in seq[:3])>Q('2.6')
    assert all(l>Q(1,10000) or r<-Q(1,10000) for l,r in seq)
    assert (seq[6][0]>0 and seq[10][0]>0) if n==25 else (seq[6][1]<0 and seq[10][1]<0)
    return e,eta,beta,q,R,seq,dist

def alternative(n,u,c,d,strength,verbose=False):
    assert Q('0.98')<=strength<1
    v=u.copy()
    for step in range(8):
        f,M,free,obs,B=eval_system(n,v,c,d,Q(1),False,strength)
        inv=proposal(M)
        corrections=[Q(round(dot(row,f)*10**65/den),10**65) for row,den in inv]
        if max(map(abs,corrections))<=Q(1,10**55):break
        for j,h in zip(free,corrections):v[j]-=h
    f,M,free,obs,B=eval_system(n,v,c,d,Q(1),False,strength)
    gegenprobe.polynomial(n,v,c,d,Q(1),False,strength,(f,M,free,obs,B))
    inv=proposal(M)
    D,b,cols=scaled(f,M)
    e=eta=beta=Q(0)
    for i,(row,den) in enumerate(inv):
        beta=max(beta,Q(sum(map(abs,row)),abs(den)))
        p=D*den
        e=max(e,abs(Q(dot(row,b),p)))
        eta=max(eta,Q(sum(abs(int(i==j)*p-dot(row,col)) for j,col in enumerate(cols)),abs(p)))
    R=Q(1,10**45)
    q=eta+beta*10**5*R
    assert q<1 and e+q*R<R
    assert min(v[j]-v[i] for i,j in c)>2*R+E*d/K
    low=min(min(v[n+j],1-v[n+j])for j in range(n) if j not in Z)
    if verbose:print(n,float(d),float(strength),step,float(low),float(e),float(q),float(v[n+18]),float(obs[6]),flush=True)
    assert low>R
    err=[sum(map(abs,a))*R+10**5*R**2/2 for a in B]
    seq=[(x-e,x+e) for x,e in zip(obs,err)]
    return e,eta,beta,q,R,seq,max(abs(a-b) for a,b in zip(v,u))+R,v
def init_alt(n,u,d,a):
    assert a['n']==n and Q(a['d'])==d and len(a['start'])==2*n
    return [x if i in (*A,*Z) or i-n in (*FIX,n-1) else Q(b,10**13) for i,(x,b) in enumerate(zip(u,a['start']))]

def up(x,p=18):
    # Positive Zahlen mit p signifikanten Stellen nach oben runden
    if x==0:return '0'
    assert x>0
    k=len(str(x.numerator))-len(str(x.denominator))
    if x<Q(10)**k:k-=1
    a=str(-((-x*Q(10)**(p-1-k))//1))
    return a[0]+'.'+a[1:]+'e'+str(k)

def make_files(full=True):
    import dual
    m,tau,rows=data()
    duals=dual.check()
    low={n:Q('0.002099')*(1-Q(17,K))/(w*Q('0.145424')) for n,w in [(25,Q('0.014646')),(26,Q('0.014565'))]}
    assert low[25]>Q('.9854') and low[26]>Q('.9909')
    # Selbst nach unten gerundeter Wert ist strikt kleiner als die Untergrenze.
    assert E*Q('.001901')*(1-Q(17,K))/2>Q('9.5049e-15')
    header=['J0','J1','J2','J8','J9','J10','JT','mF8h','mF9h','mF10h','mFTh']
    buf=io.StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(['N','d_Millionstel','Test','w16','t9','t10','e_max','eta_max','beta_max','q_max','R','Abstand_max']+[name+s for name in header for s in ['_min','_max']])
    a7=list(csv.reader((SRC/'Randdaten.csv').read_text().splitlines()))[1:]
    alts=[];counts={};sums={}
    def save(k,v,sol):
        e,eta,beta,q,R,seq,dist=sol[:7]
        assert all(type(x)==Q for a in seq for x in a)
        assert e+q*R<R and q<1
        if k in ('p993','p99999'):
            assert all(x[0]>0 or x[1]<0 for x in seq)
        line=[n,int(d*10**6),k,str(v[n+16]),str(v[9]),str(v[10]),*map(up,[e,eta,beta,q,R,dist])]
        for i,(l,h) in enumerate(seq):
            assert l<=h
            line.extend([(l*10**18)//1,-((-h*10**18)//1)])
        out.writerow(line)
        counts[k]=counts.get(k,0)+1
        y=[e,eta,beta,q,R,dist,max(b-a for a,b in seq)]
        sums[k]=[max(a,b) for a,b in zip(sums.get(k,y),y)]
    for row,alt,r in zip(rows,json.loads((ROOT/'Start.json').read_bytes()),a7,strict=True):
        n=row['n'];model=m[str(n)];rel,c=graph(n,model)
        d=Q(row['d']);u=make(row,model,tau)
        assert r[:2]==[str(n),str(int(d*10**6))]
        assert E*d/K>=s2.WIDTH and E*d/K>2*kw.R
        if full:
            old=kw.fall(row,c,tau)
            a7u=u.copy();a7u[17]-=E*d/(2*K);a7u[20]+=E*d/(2*K)
            assert all(abs(Q(v,10**72)-b)<=kw.R for v,b in zip(row['center'],a7u))
        for flat,key in [(False,'I'),(True,'II')]:
            sol=cert(n,u,c,d,flat)
            save(key,u,sol)
            if not flat:
                # Auf Pfad I stimmen alle elf S1-Intervalle auf dem publizierten Raster.
                for i,(l,h) in enumerate(sol[5]):
                    assert [int(r[2+2*i]),int(r[3+2*i])]==[l*10**12//1,-((-h*10**12)//1)]
                ref=sol[5][6]
        for k,start in [('p993',init_alt(n,u,d,alt)),('p99999',u)]:
            lam=Q(int(k[1:]),10**(len(k)-1))
            v=alternative(n,start,c,d,lam)
            save(k,v[7],v)
            jt=v[5][6]
            assert jt[0]>ref[1] or jt[1]<ref[0]
            alts.append(dict(N=n,d=str(d),lambda_fixed=str(lam),t_w=[str(x) for x in v[7]]))
    assert counts==dict(I=22,II=22,p993=22,p99999=22)
    summary=dict(faelle=counts,dual_1e12=duals,untere_schranke_fuer_lambda={str(n):str(x) for n,x in low.items()},
        maxima={k:dict(zip(['e','eta','beta','q','R','Abstand','Spanne_aller_Ausgaben_max'],map(up,v))) for k,v in sums.items()},
        raster_1e12_identisch_auf_I=22*11,neue_JT_getrennt=44,keine_neuen_Felder=True,P3='HOLD')
    def enc(x):return (json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    return {'Ergebnisse.json':enc(summary),'Pruefungen.csv':buf.getvalue().encode(),'Zentren.json':enc(alts)}

if __name__=='__main__':
    print(make_files()['Ergebnisse.json'].decode())

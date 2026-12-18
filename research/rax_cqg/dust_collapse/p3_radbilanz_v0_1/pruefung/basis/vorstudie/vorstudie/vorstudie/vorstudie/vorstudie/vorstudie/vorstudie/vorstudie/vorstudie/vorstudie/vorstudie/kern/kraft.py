# SPDX-License-Identifier: Apache-2.0
"""Antwort aus der quadratisch-kubischen Wirkung. Input nur früh vorbereitete Daten."""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intervall import *
P=tuple(range(8))+tuple(range(11,21))+(22,)
T=(8,9,10)
S=num(Q(786361718748578919257229775609,2*10**32))
gM=num(Q(3,4*2**38))
C=[(a,j,num(c)+(gM if a==j-1 else ZERO))for a,j,c in json.loads((Path(__file__).parent/'vertrag.json').read_bytes())if j in T]
def pack(x):return [x.a,x.b]
def point(x):return pt(x.mid())
def diag(r):return [pack(x)for x in r]
def around(x,r):return I(x-r,x+r)
def maximum(v):return max(z.norm()for z in v)
def dot(a,b):return sum((u*v for u,v in zip(a,b,strict=True)),ZERO)
def matvec(A,b):return [dot(r,b) for r in A]
def defect(R,A):
    return max(sum((num(int(i==j))-prod(r,c)).norm()for j,c in enumerate(zip(*A)))for i,r in enumerate(R))
def minus(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def trial(eval0,x0):
    x=list(map(point,x0))
    for _ in range(16):
        f,J=eval0(x);R=approx_inv(J)
        dx=[prod(a,f).mid() for a in R]
        x=[pt(v.mid()-d)for v,d in zip(x,dx)]
        if max(map(abs,dx))<10**17:break
    return x
def certify(fun,x,large):
    f,J=fun(x);R=approx_inv(J)
    beta=maximum(prod(r,f)for r in R)
    def check(rad):
        X=[around(u.mid(),rad)for u in x]
        V,D=fun(X);d=defect(R,D)
        assert beta*B+d*rad<rad*B,(beta/B,d/B,rad/B)
        assert all(u.zero()for u in V)
        return X,d
    _,d=check(large)
    small=-(-beta*B//(B-d))+1
    assert small<=large
    Y,e=check(small)
    return Y,dict(aussen=large,innen=small,fehler=beta,defekt=d,defekt_innen=e)
def interval_inverse(A,b):
    R=approx_inv(A);d=defect(R,A)
    assert d<B
    x=[point(prod(row,b))for row in R]
    v=minus(matvec(A,x),b)
    beta=maximum(prod(r,v)for r in R)
    rad=-(-beta*B//(B-d))+1
    return [around(t.mid(),rad)for t in x],d
class Chain:
    def __init__(self,m):
        assert set(m)=={'zeit','k','H','A','B'}and set(m['zeit'])==set(map(str,P))
        self.k,self.h,self.a,self.b=[I(*m[x])for x in ('k','H','A','B')]
        self.p={i:I(*m['zeit'][str(i)])for i in P}
        assert self.k.a>50*B and self.k.b<160*B and (self.h-2*self.k).a>0
        seed=[y for i in T for y in (self.p[7]+i-7,ZERO,ZERO)]
        def old(X):
            f,J=self.action(X)
            return f[1:],[r[1:]for r in J[1:]]
        x=trial(old,seed)
        self.X,self.cert=certify(old,x,B//100)
        self.domain(self.X)
    def domain(self,x):
        t0=max(z.b for z in self.p.values())
        for i in range(3):
            t,v,u=x[3*i:3*i+3];w=S*(ONE+v)
            assert t.a>t0 and t.b-min(z.a for z in self.p.values())<16*B and w.a>0 and w.b<B
            t0=t.b
    def action(self,X):
        # Koordinaten t7, dann (t, v=w/S−1, U) der drei Orte.
        # Nur die von diesen drei Orten stammenden Beiträge der Zeitzeile 7 werden benötigt.
        k,h=self.k,self.h
        t=dict(self.p);w={};u={};ti={7:0};vi={};ui={}
        for i in T:
            a=1+3*(i-8);ti[i]=a;vi[i]=a+1;ui[i]=a+2
            t[i]=X[a-1];w[i]=S*(1+X[a]);u[i]=X[a+1]
        f=[ZERO]*10;J=[[ZERO]*10 for _ in range(10)]
        def quad(k,r,b):
            for j,v in b.items():
                f[j]+=k*r*v
                for l,q in b.items():J[j][l]+=k*(v*q)
        for i in T:
            f[vi[i]]-=19*S/2
            if i==8:quad(h,u[i],{ui[i]:1});f[ui[i]]-=self.a
            else:quad(h,u[i]-u[i-1],{ui[i]:1,ui[i-1]:-1})
            quad(-k,u[i]+1-t[i]+t[i-1],{ui[i]:1,ti[i]:-1,ti[i-1]:1})
            quad(-k,u[i]-X[vi[i]-1],{ui[i]:1,vi[i]:-1})
        f[ui[10]]-=self.b
        for a,i,c in C:
            d=t[i]-t[a];b={ti[i]:1}
            if a in ti:b[ti[a]]=-1
            quad(-c*w[i],d,b)
            f[vi[i]]-=c*S*d*d/2
            for j,z in b.items():
                dv=-c*S*d*z
                J[vi[i]][j]+=dv;J[j][vi[i]]+=dv
        return f,J
    def block(self,j,X):
        _,J=self.action(X)
        i=1+3*(j-8)
        prev=0 if i==1 else i-3
        return [r[i:]for r in J[i:]],J[prev][i:]
    def matrix(self,j,X,mode):
        A,r=self.block(j,X);m=len(A)
        if mode=='Quelle':return A
        M=[a+[num(-int(i==m-1))]for i,a in enumerate(A)]+[r+[ZERO]]
        if mode=='Bilanz':return M
        assert mode=='Hub'
        M=[a+[num(int(i==0))]for i,a in enumerate(M)]
        return M+[[num(int(i==m-1)) for i in range(m+2)]]
    def measures(self,j,q):
        # Rechteck aller Mittelpunkte für |Δ(t,v,U)| ≤ q.
        s=3*(j-8);X=self.X[:s]+[I(x.a-q//2,x.b+q//2)for x in self.X[s:]]
        A,r=self.block(j,X)
        m=len(A);e=[ZERO]*m;e[0]=-ONE;f=[ZERO]*m;f[-1]=ONE
        v,defect0=interval_inverse(A,e);z,_=interval_inverse(A,f)
        a,b,d=v[0],z[0],z[-1]
        assert b.meet(-v[-1]) and min(a.a,b.a,d.a)>0
        lower=a/(a*d+b*b);upper=1/d
        assert lower.b<upper.a
        return dict(a=pack(a),b=pack(b),d=pack(d),untere=pack(lower),obere=pack(upper),defekt=defect0)
    def compute(self,j,mode,level):
        # Y ist die Antwort je Einheit L bzw. je Einheit ΔU10.
        s=3*(j-8);m=9-s
        M=self.matrix(j,self.X,mode)
        b=[ZERO]*len(M)
        if mode=='Hub':b[-1]=ONE
        else:b[0]=-ONE
        def joint(y):
            return self.X[:s]+[x+level*z for x,z in zip(self.X[s:],y[:m],strict=True)]
        def fun(y):
            full=joint(y)
            mean=[(x+u)/2 for x,u in zip(self.X,full)]
            return minus(matvec(self.matrix(j,mean,mode),y),b),self.matrix(j,full,mode)
        x=trial(fun,[ZERO]*len(b))
        # Skalierter Lösungsraum. Ein kleinerer Würfel wird gesondert eingeschlossen.
        y,cert=certify(fun,x,10*B)
        end=ZERO if mode=='Quelle'else y[m]
        load=y[-1]if mode=='Hub'else ONE
        state=joint(y)
        self.domain(state)
        assert maximum(level*t for t in y[:m])<=B//10000
        q=self.block(j,[(u+v)/2 for u,v in zip(self.X,state)])[1]
        flux=dot(q,y[:m])
        if mode=='Quelle':assert flux.a>0 and y[0].a>0 and y[m-1].b<0
        else:assert flux.zero()
        if mode=='Bilanz':assert end.b<0 and y[0].b<0 and y[m-1].b<0
        if mode=='Hub':assert (y[m-1]-1).zero()and load.b<0 and end.a>0
        # Unmittelbarer Abgleich am unveränderten Wirkungsgradienten, ohne Inversen.
        f,_=self.action(state)
        f[1+s]+=level*load;f[-1]-=level*end
        assert all(z.zero()for z in f[1+s:])
        if mode!='Quelle':
            prev=0 if j==8 else s-2
            assert (f[prev]-self.action(self.X)[0][prev]).zero()
        return dict(Y=diag(y[:m]),dB=pack(end),dL=pack(load),dT=pack(flux),zertifikat=cert)

def test(m):
    c=Chain(m)
    size=B//10**6
    out=dict(null=diag(c.X),zertifikat=c.cert,orte={})
    for j in T:
        v=out['orte'][str(j)]={'sektor':c.measures(j,B//10000)}
        s=v['sektor']
        for mode in ['Quelle','Bilanz','Hub']:
            rows=v[mode]={}
            for key,step in [('Band',I(-size,size)),('-',pt(-size)),('+',pt(size))]:
                z=rows[key]=c.compute(j,mode,step)
                y=[I(*a)for a in z['Y']]
                force=I(*z['dB']);load=I(*z['dL'])
                if key!='Band':
                    r=rows['Band']
                    for a,b in zip(z['Y']+[z['dB'],z['dL']],r['Y']+[r['dB'],r['dL']],strict=True):
                        assert (I(*a)-pt(I(*b).mid())).norm()<r['zertifikat']['aussen']
                        assert I(*a).meet(I(*b))
                # Zusätzliche Kontrolle der exakten Differenz am Ende.
                u9=ZERO if j==10 else y[-4]
                t9=ZERO if j==10 else y[-6]
                h=(c.h-2*c.k)*y[-1]-c.h*u9+c.k*(y[-3]-t9+y[-2])
                assert h.meet(force)
                if mode=='Hub':
                    assert load.norm()<B and y[-3].a>B//2 and y[0].a>0
                    assert s['untere'][1]<force.a<force.b<s['obere'][0]
                    z['pro_zeit']=pack(force/y[-3])
        z=v['Hub']['Band'];w=v['Bilanz']['Band']
        # Auch die angeglichenen Antworten liegen in der eindeutigen Bilanz-Box.
        for a,b in zip(z['Y']+[z['dB']],w['Y']+[w['dB']],strict=True):
            assert (I(*a)/I(*z['dL'])-pt(I(*b).mid())).norm()<w['zertifikat']['aussen']
    return out
def run(entries):
    results=[test(v) for v in entries]
    assert len(results)==8
    rows=[ [x['orte'][str(j)] for x in results] for j in T ]
    for a,b in zip(rows,rows[1:]):
        assert max(r['sektor']['obere'][1] for r in a)<min(r['sektor']['untere'][0]for r in b)
        for key in ['dB','pro_zeit']:
            assert max(r['Hub']['Band'][key][1]for r in a)<min(r['Hub']['Band'][key][0]for r in b)
    return results
if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne Optimierung starten')
    print(json.dumps(run(json.load(sys.stdin)),sort_keys=True))

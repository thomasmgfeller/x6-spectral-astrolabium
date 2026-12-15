# SPDX-License-Identifier: Apache-2.0
"""Stationäre Randwirkung und lokale Antwort in den X6-Zeugen von #527.
Alle Beweisschritte mit ganzen Zahlen und Brüchen. Decimal schlägt nur R vor."""
from fractions import Fraction as Q
from decimal import Decimal,localcontext
from itertools import permutations
from input_x6 import row,Z,K,P,rad

def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def dec(x,n=18):
    v=round(x*10**n)
    return ('-' if v<0 else '')+str(abs(v)//10**n)+'.'+str(abs(v)%10**n).zfill(n)
def box(x,e=Q(0),n=18):
    a=10**n
    return [dec(Q(floor((x-e)*a),a),n),dec(Q(ceil((x+e)*a),a),n)]
def dot(v,w):return sum((a*b for a,b in zip(v,w,strict=True)),Q(0))
def mv(A,u):return [dot(v,u)for v in A]
def tp(A):return list(map(list,zip(*A,strict=True)))
def mm(A,B):return [mv(tp(B),r)for r in A]
def norm(u):return max(map(abs,u))
def op(A):return max(sum(map(abs,r))for r in A)
def take(M,i,j):return [[M[s][t]for t in j]for s in i]
def Rproposal(A):
    n=len(A)
    with localcontext() as ctx:
        ctx.prec=104
        a=[[Decimal(q.numerator)/Decimal(q.denominator)for q in r]+
           [Decimal(int(i==j))for j in range(n)] for i,r in enumerate(A)]
        for i in range(n):
            k=max(range(i,n),key=lambda k:abs(a[k][i]))
            a[i],a[k]=a[k],a[i]
            a[i]=[x/a[i][i]for x in a[i]]
            for j in range(n):
                if i!=j and a[j][i]:
                    a[j]=[x-a[j][i]*y for x,y in zip(a[j],a[i],strict=True)]
        return [[Q(round(Q(v)*10**70),10**70)for v in r[n:]]for r in a]
def defect(R,A):
    return max(sum(abs(int(i==j)-y)for j,y in enumerate(r))for i,r in enumerate(mm(R,A)))
def inertia(M,err):
    # Einschliessungen der führenden Hauptminoren durch ganzzahlige Intervallprodukte.
    s=10**16
    it=[[(floor((a-err)*s),ceil((a+err)*s)) for a in r]for r in M]
    sig=[1]
    det=[]
    for k in range(1,len(it)+1):
        lo=hi=0
        for p in permutations(range(k)):
            a=b=(-1)**sum(p[j]>p[i]for i in range(k)for j in range(i))
            for i,j in enumerate(p):
                l,h=it[i][j]
                v=(a*l,b*l,a*h,b*h)
                a,b=min(v),max(v)
            lo+=a;hi+=b
        assert hi<0 or lo>0
        sig.append(1 if lo>0 else -1)
        det.append([str(lo),str(hi),str(s**k)])
    nminus=sum(i!=j for i,j in zip(sig,sig[1:]))
    return [len(it)-nminus,nminus,0],det

class Case:
    def __init__(self,n):
        self.n=n
        self.x,self.c,self.mid,self.j=row(n)
        self.F=[4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1)]
        self.B=[8,9,10,n-1,n+8,n+9,n+10]
        self.U=[3,7,*Z,*self.F,*[n+i for i in self.F]]
        self.tau=[self.x[i]-P[i]/K for i in Z]
        self.w=self.x[2*n-1]
        load=[Q(0)]*(2*n)
        for (i,j),c in self.c.items():
            for k in (i,j,n+j):load[k]+=4*abs(c)
        self.L=max(load)
        assert self.L<2048
    def action(self,x,der=True):
        n=self.n
        val=-Q(19,2)*sum(x[n:])
        g=[Q(0)]*n+[-Q(19,2)]*n
        H=[[Q(0)]*(2*n)for i in g] if der else None
        for (i,j),c in self.c.items():
            if not c:continue
            d=x[j]-x[i];a=c*x[n+j];f=a*d
            val-=f*d/2
            g[i]+=f;g[j]-=f;g[n+j]-=c*d*d/2
            if der:
                H[i][i]-=a;H[j][j]-=a;H[i][j]+=a;H[j][i]+=a
                H[i][n+j]+=c*d;H[n+j][i]+=c*d
                H[j][n+j]-=c*d;H[n+j][j]-=c*d
        assert sum(g[:n])==0
        for i,b in [(3,Q(19,6)),(7,Q(7))]:
            val-=K*(x[i]-b)**2/2
            g[i]-=K*(x[i]-b)
            if der:H[i][i]-=K
        z=[x[i]-t for i,t in zip(Z,self.tau,strict=True)]
        u=sum(z)/5
        val-=K*(u*u+sum((d-u)**2 for d in z))/2
        for i,d in zip(Z,z,strict=True):
            g[i]-=K*(d-u)
            if der:
                for j in Z:H[i][j]-=K*(int(i==j)-Q(1,5))
        return val,g,H
    def controls(self,x):
        z=[x[i]-t for i,t in zip(Z,self.tau,strict=True)]
        return [K*(u-sum(z)/5) for u in z]
    def check_gradient(self,val,g,H):
        n=self.n;x=self.x
        # Exakte zentrale Differenz aller Gradienten. Die Gewichtsgleichung ist linear
        # im Gewicht, jedes reine Zeitpolynom höchstens quadratisch.
        for k in range(2*n):
            y=x.copy();y[k]+=1
            ap,gp,_=self.action(y,False)
            y[k]-=2
            am,gm,_=self.action(y,False)
            assert (ap-am)/2==g[k] and ap+am-2*val==H[k][k]
            assert all((p-m)/2==a for p,m,a in zip(gp,gm,H[k],strict=True))
        assert tp(H)==H and self.controls(x)==[P[i] for i in Z]
        assert norm([g[i]for i in self.U]+[g[i]-self.j[i] for i in range(3)])<Q(1,10**63)
    def schur(self,H,elastic):
        U=self.U if elastic else [i for i in self.U if i not in Z]
        B=self.B
        A=take(H,U,U);C=take(H,U,B);D=take(H,B,B)
        R=Rproposal(A)
        q=defect(R,A);N=op(R)
        assert q<Q(1,10**58)
        # Für die echte Lösung im alten Würfel. Jede Teilmatrix ändert sich um höchstens eps.
        eps=self.L*rad
        a=q+N*eps
        assert a<Q(1,10**16)
        X=[[-v for v in r] for r in mm(R,C)]
        err=(a*op(X)+N*eps)/(1-a)
        G=[[d+s for d,s in zip(rd,rs,strict=True)]for rd,rs in zip(D,mm(tp(C),X),strict=True)]
        e=eps*(1+op(X))+(op(tp(C))+eps)*err
        assert e<Q(1,10**9) and err<Q(1,10**11)
        assert max(abs(G[i][j]-G[j][i]) for i in range(7)for j in range(7))<=2*e
        sig,dets=inertia(G,e)
        assert sig==([4,3,0]if self.n==25 else [3,4,0])
        def lab(i):return ('t'+str(i) if i<self.n else 'w'+str(i-self.n))
        u21=X[U.index(21)]
        if not elastic:
            # F16, F19 und F21 bilden bei festem Z ein geschlossenes Dreieck.
            pivots=[]
            for r,j in enumerate((16,19,21)):
                i=self.n+j
                assert all(H[i][k]==0 for k in U+B if k not in (16,19,21)[:r+1])
                assert all(k not in U+B or k in (16,19,21)[:r] for (k,y),c in self.c.items()if y==j and c)
                assert abs(H[i][j])>eps
                pivots.append(box(H[i][j],eps))
            assert norm(u21)<=err
        else:
            pivots=None
            assert (u21[3]+err<0 if self.n==25 else u21[3]-err>0)
        out={'internal_dimension':len(U),'internal':[lab(i)for i in U],
             'preconditioner_norm_upper':ceil(N),'residual_R_upper':'1e-58','hessian_lipschitz':str(self.L),
             'neumann_q_upper':box(a,0,29)[1], 'response_error_upper':box(err,0,26)[1],
             'schur_error_upper':box(e,0,23)[1], 'inertia_plus_minus_zero':sig,
             'leading_determinants_num_lo_hi_den':dets,'fixed_pivots':pivots,
             'schur':[[box(v,e)for v in r]for r in G],
             'dx_db':[[box(v,err)for v in r]for r in X],
             'dt21_db':[box(v,err) for v in u21]}
        return out,(A,C,R,q,N,X,err)
    def move(self,tools):
        A,C,R,q,N,X,err=tools
        s=Q(1,10**7);U=self.U;T=self.n-1
        v=tp(X)[3];x=self.x
        assert norm(v)<Q(1,2000)
        assert s*norm(v)>=rad
        # Parametrisierte Lösung um die Gerade z(s)=z0+s v, Endzeit t_T+s.
        # Alle übrigen Randdaten auf den rationalen Mittelpunkten.
        def path(h):
            y=x.copy();y[T]+=h
            for i,z in zip(U,v,strict=True):y[i]+=h*z
            return y
        def correct(y):return mv(R,self.gradU(y))
        steps=[correct(path(h))for h in (-s,Q(0),s)]
        m0=norm(steps[1])
        m1=norm([(p-a)/2 for a,p in zip(steps[0],steps[2])])
        m2=norm([(a+p)/2-b for a,b,p in zip(*steps)])
        # Das innere Hesse-Feld hängt nicht direkt von der Zielzeit T ab.
        assert T not in U and 2*self.n-1 not in U and not any(i==T for i,j in self.c)
        tube=Q(1,10**15)
        qline=q+N*self.L*(s*norm(v)+tube)
        assert qline<Q(1,100) and m0+m1+m2+qline*tube<tube,(float(qline),float(m0+m1+m2))
        assert max(norm(self.controls(path(h))) for h in (-s,s))+2*K*tube<Q(1,10**7)
        assert min(x[j]-x[i]for i,j in self.c)>4*s and min(min(x[i],1-x[i])for i in U if i>=self.n)>2*(s*norm(v)+tube)
        # Bei h=0 deckt dieselbe Kontraktion die #527-Lösung mit leicht anderen Randwerten ab.
        # Dabei gilt ||Δg_U|| ≤ max ||H_UB|| rad und R ist invertierbar.
        assert m0+N*(op(C)+self.L*rad)*rad+qline*tube<tube
        D=10**75
        assert op(self.action(self.x)[2])+self.L < 10**10
        sol=[]
        for h in (-s,s):
            y=path(h)
            for _ in range(6):
                dz=correct(y)
                for i,a in zip(U,dz,strict=True):y[i]=Q(round((y[i]-a)*D),D)
            radius=Q(1,10**46)
            assert (op(self.action(self.x)[2])+2*s*self.L)*radius <= Q(1,10**32)
            residual=norm(correct(y))
            assert residual+qline*radius<radius
            assert max(abs(y[i]-path(h)[i])for i in U)+radius<tube
            sol.append(dict(step=str(h),time_21=box(y[21],radius,46),tip=box(y[T]),
                       scaled_residual_upper=box(residual,0,62)[1],p=[box(a,2*K*radius,24)for a in self.controls(y)],
                       initial_J=[box(self.action(y,False)[1][i],Q(1,10**32),25)for i in range(3)]))
        left,right=sol
        lo=(Q(right['time_21'][0])-Q(left['time_21'][1]))/(2*s)
        hi=(Q(right['time_21'][1])-Q(left['time_21'][0]))/(2*s)
        exact=v[U.index(21)]
        assert max(abs(lo-exact),abs(hi-exact))+err<Q(1,10**12)
        return dict(half_width=str(s),tube=str(tube),tube_q_upper=box(qline,0,12)[1],
             tube_residual_upper=box(m0+m1+m2,0,28)[1],solutions=sol,
             central_slope=box((hi+lo)/2,(hi-lo)/2,20))
    def gradU(self,y):
        g=self.action(y,False)[1]
        return [g[i]for i in self.U]
    def study(self):
        n=self.n;val,g,H=self.action(self.x)
        self.check_gradient(val,g,H)
        b=self.B
        L=op(H)+self.L*rad
        ge=L*rad
        ve=rad*(sum(map(abs,g))+2*n*ge)
        pi=[g[i]for i in b]
        assert min(abs(v)-ge for v in pi[4:])>200
        assert sum(pi[:4])-4*ge>Q(21,100)
        rigid,_=self.schur(H,False)
        elastic,tools=self.schur(H,True)
        move=self.move(tools)
        return dict(N=n,ports=['t8','t9','t10','tT','w8','w9','w10'],T=n-1,
            state_box_radius=str(rad),max_gradient_error=box(ge,0,26)[1],
            b=[box(self.x[i],rad,28)for i in b],action=box(val,ve),
            boundary_gradient=[box(a,ge)for a in pi],sum_time=box(sum(pi[:4]),4*ge),
            elastic=elastic,clamped=rigid,nonlinear_control=move)
def run():
    return [Case(n).study() for n in (25,26)]
if __name__=='__main__':
    for r in run():
        print(r['N'],r['boundary_gradient'],r['sum_time'])
        print(r['elastic']['dt21_db'][3],r['elastic']['inertia_plus_minus_zero'],r['nonlinear_control'])

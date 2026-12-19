# SPDX-License-Identifier: Apache-2.0
"""Direkter Paarvergleich, Kontrolle der Transferboxen, Ausgabeschranken."""
from fractions import Fraction as Q
import json
import zweige as z
from transfer import decimal
K,E,R=z.K,z.eps,z.R
def limits(a,b):
    return [decimal(a,False,16),decimal(b,True,16)]
def audit(cases,centers):
    assert len(cases)==len(centers)==31
    assert len([a for a in cases if a['valid']])==30
    assert max(a['q'] for a in cases)<Q('2.01e-48')
    assert max(a['e'] for a in cases)<Q('5.01e-79')
    groups={}; result=[]
    for a in cases:
        key=a['id']; n=a['N'];s=a['s'];T=n-1
        t=list(map(Q,centers[key])); w=t[n:2*n]; p=t[2*n:]
        poly,b,eq,free,c=z.system(n,s,a['edge'])
        val,g,M,L=z.kw.ableiten(poly,t)
        assert {i:a for (i,j),a in c.items() if j==4}=={0:-8,1:16,2:-9,3:1}
        assert M[n+4][n+4]==0 and M[n+4][4]==16-9*t[2]+t[3]>Q("0.08")
        err_val=sum(map(abs,g))*R+sum(sum(map(abs,row)) for row in M)*R**2/2+sum(L)*R**3/6
        err_J=sum(map(abs,M[T]))*R+L[T]*R**2/2
        assert err_val<Q('1e-52') and err_J<Q('1e-52')
        if not a['valid']:
            assert a['id']=='26_8.45_4_+1' and t[n+6]+R<-Q('0.00146')
            continue
        assert a['min_w']-R>Q('9.50e-8') and a['max_abs_pi']+R<Q('4.65e-10')
        m=(t[17]+t[20])/2;D=t[18]-m; x=t[20]-t[17];P=p[2]-p[1]
        A=E*w[18]*D
        B=K+sum((c[17,j]+c[20,j])*w[j]/2 for i,j in c if i==17)
        assert g[20]-g[17]==s*A-(B-K)*x-P
        assert g[2*n+2]-g[2*n+1]==P/K-x
        assert Q('1.046')*z.H*(B+68*R)<E*(w[18]-R)*(D-2*R)
        assert E*(w[18]+R)*(D+2*R)<Q('1.061')*z.H*(B-68*R)
        if s:
            assert Q('1.99e-14')<abs(P)-2*R<abs(P)+2*R<Q('2.017e-14')
            # Gleiche nominelle Werte, exakt identische Funktion und erste Ableitung.
            u,v=t[18]-t[17],t[18]-t[20]
            r=u**2+v**2; y=max(u,v)**2
            cc=1-E*y/r
            assert 1-E<cc<1 and cc*r==c[17,18]*u*u+c[20,18]*v*v
            for i,d in ((17,u),(20,v)):
                derivative=-E*(2*d*int(d==max(u,v))*r-y*2*d)/r**2
                assert cc*2*d+derivative*r==2*d*c[i,18]
        groups.setdefault((n,a['edge'][3],a['mode']),{})[s]=(val,err_val,g[T],err_J,a)
    for n in (25,26):
        ps=sorted(a['P'] for a in cases if a['mode']==4 and a['N']==n and a['s']==1 and a['valid'])
        assert all(u+4*R<v for u,v in zip(ps,ps[1:]))
    assert len(groups)==10
    for (n,te,mode),br in groups.items():
        assert set(br)=={-1,0,1}
        assert br[-1][:4]==br[1][:4]
        assert br[-1][-1]['edge']==br[0][-1]['edge']==br[1][-1]['edge']
        if mode!=7:continue
        v,e,j,r,a=br[1];u,d,k,l,o=br[0]
        assert Q('1.05e-36')<v-u-d-e<=v-u+d+e<Q('1.39e-36')
        assert Q('5.80e-42')<j-k-l-r<=j-k+l+r<Q('1.11e-41')
        result.append(dict(N=n,t_Ende=te,Delta_I=limits(v-u-d-e,v-u+d+e),Delta_JT=limits(j-k-l-r,j-k+l+r)))
    return result

def archive():
    """Eigene Zertifizierung der 44 S4-Kontrollen im vollständigen S1-Polynom."""
    orig={(a['n'],Q(a['d'])):a for a in z.rows}
    counts={}; max_e=max_q=Q(0)
    for a in json.loads((z.SRC/'Zentren.json').read_bytes()):
        n=a['N'];d=Q(a['d']);lam=Q(a['lambda_fixed'])
        assert lam in (Q('0.993'),Q('0.99999'))
        ref=orig[n,d];P=E*d
        x=list(map(Q,a['t_w']))+[Q(0),-P/2,P/2,Q(0)]
        assert x[17]==x[20]==z.tau[1]
        x[17]-=P/(2*K);x[20]+=P/(2*K)
        assert all(x[i]==Q(ref['center'][i],10**72) for i in (17,20))
        assert x[:3]==[0,1,2+Q(32,2**21)]
        assert all(x[n+j]==Q(z.model[str(n)]['fixed'][str(n+j)]) for j in (0,1,2,3,7))
        assert x[2*n-1]==Q(1,2**20) and all(x[n+j]==0 for j in z.kw.Z)
        _,_,eq,_,c=z.system(n,1,[x[i] for i in (8,9,10,n-1)])
        c[17,18]=1-E*(1+lam)/2;c[20,18]=1-E*(1-lam)/2
        poly=z.kw.wirkung(n,c,z.tau,2049,K)
        free=[j for j in range(3,n) if j not in (9,10)]+[n+j for j in range(4,n-1) if j not in (*z.kw.Z,7,16)]
        assert len(free)==len(eq)
        _,e,eta,lip=z.certify(n,x,eq,free,poly,False)
        radius=Q('1e-45')
        q=eta+radius*lip
        assert q<1 and e+q*radius<radius
        assert min(x[j]-x[i] for i,j in c)>2*radius and all(radius<x[n+j]<1-radius for j in range(n) if j not in z.kw.Z)
        counts[str(lam)]=counts.get(str(lam),0)+1
        max_e=max(e,max_e);max_q=max(q,max_q)
    assert sorted(counts.values())==[22,22]
    return dict(Anzahlen=counts,R='1e-45',e_max=decimal(max_e,True),q_max=decimal(max_q,True))

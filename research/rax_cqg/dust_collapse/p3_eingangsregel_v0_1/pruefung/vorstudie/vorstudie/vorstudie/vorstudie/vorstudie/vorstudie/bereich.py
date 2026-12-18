# SPDX-License-Identifier: Apache-2.0
"""Korrelierte Auswertung bis zum bereits veröffentlichten Zustand bei 10."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from historie import *
import spalten
from nachfolger import schritt,G,S
from intervall import span
EP=I(-B//10**6,B//10**6)
def sym(a):return I(-a,a)
class Aff:
    # Drei normierte Lastvariablen. Der konstante Intervallteil trägt auch den Rest.
    def __init__(self,c,s=()):
        self.c=num(c)
        self.s=list(s)+[ZERO]*(3-len(s));assert len(self.s)==3
    def r(self):return sum(x.norm()for x in self.s)
    def hull(self):return self.c+sym(self.r())
    def __add__(self,z):
        if not isinstance(z,Aff):z=Aff(z)
        return Aff(self.c+z.c,[a+b for a,b in zip(self.s,z.s)])
    __radd__=__add__
    def __neg__(self):return Aff(-self.c,[-x for x in self.s])
    def __sub__(self,z):return self+-z
    def __rsub__(self,z):return -self+z
    def __mul__(self,z):
        if not isinstance(z,Aff):z=Aff(z)
        return Aff(self.c*z.c+sym(self.r())*sym(z.r()),[x*z.c+y*self.c for x,y in zip(self.s,z.s)])
    __rmul__=__mul__
    def __truediv__(self,z):return self*(ONE/z)
def schnitt(x,y):
    w=x.meet(y)
    assert w is not None
    return w
def alt(tag,mode,src,doc,table):
    k,h=read(src['start']['k']),read(src['start']['H'])
    s=a.init(int(tag[:2]),src)
    r=doc['Reihe']
    p={n:read(b)for n,b in doc['Endimpuls'].items()}
    t=[read(src['start']['zeit']['7'])]+[read(x['x'][0])for x in r]
    u=read(r[-1]['x'][2])
    if mode=='Eingang':return p,t,u,None
    l=[Aff(0,[num(int(i==j))/10**6 for i in range(3)])for j in range(3)]
    if mode in ['Quelle','Bilanz']:
        _,cert,X,W=spalten.einschluss(src,mode)
        assert cert==doc['Beweis']
        def old(i,j):
            z=cert['schritte'][i]
            return Aff(X[3*i+j]+sym(z['quadratisch'][j]+z['radius'][j]),W[3*i+j])
    else:
        def old(i,j):
            row=table[mode[:-1]][i];t=0 if j==0 else 1
            v=Aff(read(row['null'][t]))+sum(l[m]*read(y[t]) for m,y in enumerate(row['linear']))
            if mode.endswith('2'):
                ab=list(itertools.combinations_with_replacement(range(i+1),2))
                v+=sum(l[m]*l[n]*read(y[t])for (m,n),y in zip(ab,row['paar'],strict=True))
            return v
    u0=Aff(read(s['u']));q=[(lab,Aff(read(v)),d)for lab,v,d in s['active']]
    fixed={}
    def push(n,y):fixed[n]=fixed.get(n,Aff(0))+y
    times=[Aff(t[0])]
    for i in range(3):
        b=str(7+i);label=str(8+i)
        x=old(i,0);y=old(i,2)
        times.append(x)
        t[i+1]=schnitt(t[i+1],x.hull())
        u0t=next(z for lab,z,d in q if not d)
        R=[(lab,z,(num(a.degree(d))+(G if d==0 else ZERO)))for lab,z,d in q]
        D=S*(19+sum(c*(x-z)*(x-z)for lab,z,c in R))/2
        w=S*(1+y-D/k)
        pp=k*(y+1-x+u0t)
        rest=-l[i]
        for lab,z,c in R:
            f=-c*w*(x-z)+(pp if lab==b else 0)
            push('t'+lab,f);rest-=f
        push('t'+label,rest);push('t*',l[i])
        mu=h*(y-u0)
        push('u'+b,mu);push('u'+label,pp+D-mu);push('u*',-pp-D)
        q=[(lab,z,d+1)for lab,z,d in q if d<3]+[(label,x,0)]
        u0=y
    assert set(fixed)==set(p)
    for n,z in fixed.items():p[n]=schnitt(p[n],z.hull())
    c=[-8,16,-9];z=[times[3]-x for x in times[:3]]
    mom=tuple(sum(cc*(xx if k==1 else xx*xx)for cc,xx in zip(c,z,strict=True)).hull()for k in [1,2])
    return p,t,schnitt(u,u0.hull()),mom
def folge(p,t,u,k,h,g=G,last=ZERO,mom=None):
    v,f=schritt(t,u,k,h,g,last,momente=mom)
    x,y=p['u10'],p['u*'];mu=v['mu']
    j={'t'+str(i):r for i,r in enumerate(f,7)}
    j.update({'t*':last,'u10':mu,'u*':-mu})
    post=add(p,j)
    M=mu*(x-y+mu)
    T=total(w*(p['t'+str(i)]+w/2)for i,w in enumerate(f,7))+last*(p['t*']+last/2)
    W=M+T;C=v['C']
    v.update(alt=x,neu=x+mu,gegen=y,M=M,Zeit=T,W=W,Netto=-W-C/16,Rest=energy(post),vorher=energy(p))
    return v,j,post
def faelle():
    sources=load(a.OLD/'daten/Eingaben.json');ta=load(V/'daten/Koeffizienten.json')
    for tag,group in load(ROOT/'daten/Lastbereich.json').items():
        z=sources[tag];src={n:z[n]for n in ['start','endkraft']}
        k,h=map(read,[z['start']['k'],z['start']['H']])
        for mode,doc in group.items():
            p,t,u,mom=alt(tag,mode,src,doc,ta[tag])
            v,j,post=folge(p,t,u,k,h,mom=mom)
            yield tag,mode,v,j,post,p,t,u,k,h,mom,doc
if __name__=='__main__':
    cases0=list(faelle())
    for mode in ['Bilanz','Bilanz1','Bilanz2','alle']:
        print(mode,[(k,span(v[k]for tag,m,v,*_ in cases0 if mode in [m,'alle']))for k in ['W','M','Zeit','Netto','mu']])

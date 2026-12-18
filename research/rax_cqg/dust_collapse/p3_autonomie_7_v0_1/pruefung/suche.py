# SPDX-License-Identifier: Apache-2.0
"""Optionale Kandidatensuche mit NumPy und SciPy. Die Nachweise verwenden keine Optimierer.
Aufruf: python3 -B suche.py X6_Anfangsreaktionen neuer_Ordner
Die LP-Suche beruht auf der angepassten Methode aus Autonomie 6.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
sys.path.insert(0,str(Path(__file__).resolve().parent))
outfile=Path(sys.argv[2])
from modell import *
from collections import defaultdict
from scipy.optimize import linprog
import numpy as np
def dual(w16,g,k,n,d,ab=(1,0),z=(2048,2048),th=1e-8,lim=5000,mm=20000):
 tbox={i:((l+h)/(2*SCALE),(h-l)/(2*SCALE))for i,(l,h)in enumerate(boxes(g,k,n,list(z)))}
 nv=n+2
 B=np.eye(nv); u=np.zeros(nv); m=B[n];v16=B[n+1]
 yy=B[:n].copy()
 yy[[0,1,2,8,9,10,n-1,20]]=0
 yy[[3,7]]/=2**21
 form=[]
 C=defaultdict(lambda:u.copy())
 W=sum(z)/2;width=(z[1]-z[0])/2
 wt={**dict(enumerate([1/8]*4)),7:float(w7),n-1:2**-20}
 past,c,o=graph(n)
 for j in range(1,n):
  if j in Z:continue
  D=defaultdict(lambda:u.copy())
  for i,v in c[j].items():
   part=float(v)*(yy[i]-yy[j])
   D[j]+=part;D[i]-=part
  if j==18:
   D[18]+=m;D[17]-=m
  D['a']-=float(o[20].get(j,0))*m
  if j in [8,9,10,n-1]:
   form.append(('s'+str(j),D[j],[],0))
  if j in wt:
   for i,x in D.items():
    C[i]+=x*wt[j]
  else:
   cent=v16.copy() if w16 is not None and j==16 else u.copy();dif=[]
   for i,x in D.items():
    if i=='a':mid=rad=.1/2**21
    else: mid,rad=tbox[i]
    cent+=x*mid
    if rad and x.any():dif.append(rad*x)
   form.append(('w'+str(j),cent,dif,{16:ab[0],19:ab[1]}.get(j,0)))
 for i in (3,7):C[i]-=yy[i]*2**21
 C['0']+=yy[3]*(2**21*19/6+W-2048)+yy[7]*2**21*7-m*d-v16*(w16 or 0)
 C['W']+=yy[3]
 for i in Z:C['p',i]-=yy[i]
 for i in range(n):
  mid,rad=tbox[i]
  C['0']+=C[i]*mid;C[i]*=rad
 C['W']*=width
 C['0']+=C['a']*.1/2**21;C['a']*=.1/2**21
 for i in Z:C['p',i]*=1e-7
 form.append(('C',C.pop('0'),[v for v in C.values() if v.any()],0))
 cons=[];bnd=[];idx=[]
 lims=[(-lim,lim)]*n+[(-mm,mm),((-10,10) if w16 is not None else (0,0))]+[(None,None)]
 def add(z,v,a):
  idx.append(z);cons.append(np.r_[-v,float(z=='C')]);bnd.append(0 if z=='C' else a-th)
 for z,mid,v,a in form:add(z,mid,a)
 for step in range(50):
  res=linprog(np.r_[u,-1.],A_ub=np.array(cons),b_ub=bnd,bounds=lims,options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  if not res.success: return None
  y=res.x[:-1];delta=res.x[-1]
  extra=0
  for z,mid,v,a in form:
   coeff=mid-sum((np.sign(y@r)*r for r in v),u)
   if (coeff@y+a<((delta if z=='C' else th)-3e-9)):
    add(z,coeff,a);extra+=1
  if not extra:break
 return delta, yy@y, m@y,v16@y

from grenzen import test
from concurrent.futures import ProcessPoolExecutor
from zeugen import check,S72


def optimise(n,d,t8=8.5,t9=9.2,t10=10.8,tt=None,g='H',k=32,W=2048,debug=False,bound=(7.15,8.7,10,30),goal=None,wo=None):
 T=n-1
 p={15:0,17:-d*5e-12,20:d*5e-12,22:0}
 src,c,o=graph(n)

 t={0:0,1:1,2:2+k/S,3:19/6+(W-2048-4)/S,7:7.0,8:t8,9:t9,10:t10,T:0.0}
 w={0:.125,1:.125,2:.125,3:.125,7:float(w7),T:2**-20,**{j:0.0 for j in Z}}
 t.update({j:float(Q(z))for j,z in zip(Z,target[g][str(k)])})
 F=[16,18,19,21,4,5,6,11,12,13,14,*range(23,T)]
 for i in F:
  a=float(sum(c[i].values()));b=sum(float(v)*t[j]for j,v in c[i].items());h=19+sum(float(v)*t[j]**2 for j,v in c[i].items())
  v=[u.real for u in np.roots([a,-2*b,h])if u.imag==0 and u.real>max(t[j]for j in src[i])]
  t[i]=sorted(v)[n-25 if i==21 else 0]
 J=[i for i in range(3,n)if i not in (3,7,8,9,10,T)]
 free=[j for j in range(n)if j not in w]
 l=len(free)
 def rows(U):
  v=w|dict(zip(free,U))
  t[T]=U[l]
  b=np.zeros(n)
  for j in range(n):
   for i,h in c[j].items():
    b[i]+=float(h)*(t[j]-t[i])*v[j]
    b[j]-=float(h)*(t[j]-t[i])*v[j]
  for i in Z:b[i]-=p[i]
  b[20]=v[18]*(t[18]-t[17])-d/S*sum(float(h)*v[j]for j,h in o[20].items())-d
  return b
 m=rows(np.zeros(l+1)); B=np.array([rows(u)-m for u in np.eye(l+1)]).T
 # T since scale 2^-20, use direct coefficient
 B[:,-1]=0
 for i,h in c[T].items():
  if i!=20:B[i,-1]=float(h)*w[T]

 B=np.column_stack((B,np.zeros((n,4))))
 for j in [8,9,10]:
  for i,h in c[j].items():
   if i!=20:B[i,l+j-7]=float(h)
 A=[];L=[]
 for j in free:
  a=np.zeros(l+5)
  a[free.index(j)]=-1
  a[-1]=.00001 if j in [23,24] else 1
  A.append(a);L.append(0)
 for j in [8,9,10]:
  for e,bv in enumerate(bound[j-8:j-6]):
   a=np.zeros(l+5)
   a[free.index(j)]=bv-t[j]
   a[l+j-7]=-1
   A.append(a*(-1)**e);L.append(0)
 obj=np.zeros(l+5)
 obj[-1]=-1
 if goal is not None:obj[free.index(goal[0])]=goal[1]*1
 mrhs=-m[J];mp=B[J]
 if wo is not None:
  a=np.zeros(l+5);a[free.index(16)]=1
  mp=np.vstack([mp,a]);mrhs=np.r_[mrhs,wo]
 res=linprog(obj,A_ub=A,b_ub=L,A_eq=mp,b_eq=mrhs,bounds=[(0,.999)]*l+[(6.6,10000)]+[(None,None)]*3+[(0,1)],options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
 if not res.success:return None
 U=res.x; ts=U[l];wt=w|dict(zip(free,U))
 t[T]=ts
 for j in [8,9,10]:t[j]+=U[l+j-7]/wt[j]
 return U[-1],wt[16],wt[19],t[8],t[9],t[10],ts,wt,t,B@U+m

plan=json.loads(Path(__file__).with_name("Plan.json").read_bytes())
def solve(key):
 n,i,x=key
 d=Q(i,plan['d_Nenner'])
 r=dict(n=n,g='H',k=32,W=plan['W'],K=plan['K'],d=str(d),x=str(x))
 olist=[]
 for order in [(8.5,12,25),(10,16,35),(12,21,45),(9,11,24),(15,25,40),(8.8,10,24),(13,23,60),(11,18,55),(20,35,100)]:
  z=optimise(n,float(d),bound=(7.005,*order),wo=float(x),W=r['W'])
  if z and z[5]-z[4]>.05 and z[4]-z[3]>.05:olist.append(z)
 o=max(olist,key=lambda z:z[0])
 w,t=o[7:9]
 r['center']=[round(Q(str(float(u[j])))*S72) for u in (t,w)for j in range(n)]
 for j in [9,10]:r['center'][j]=round(Q(r['center'][j],10**64))*10**64
 p,lam,e,dt,sl=check(r,True)
 print(n,i,x,float(p[n+19]),float(lam),float(dt),float(sl),flush=True)
 return r

if __name__=='__main__':
 outfile.mkdir()
 V=[]
 for z in [(0,4096),(2048,2049)]:
  for n in [25,26]:
   for sign in [1,-1]:
    for target_event in [16,19]:
     if target_event==16:
      r,y,m,_=dual(None,'H',32,n,.002099 if sign==1 else .001901,ab=(sign,0),z=z,th=1e-7)
      a,b=sign,0
     else:
      r,y,m,a=dual(.048,'H',32,n,.001981,ab=(0,sign),z=z,th=1e-8)
      b=sign
     obj=dict(n=n,W=list(z),t=boxes('H',32,n,list(z)),y=[round(v*SCALE) for v in y],a=round(a*SCALE),b=round(b*SCALE),m=round(m*SCALE))
     obj['L'],f,s=test(obj)
     print(z,n,sign,target_event,a,b,m,r,float(f))
     V.append(obj)
 (outfile/'Streifen.json').write_text(json.dumps(V,separators=(',',':'))+'\n')
 keys=[(n,i,plan['bei_19_festes_w16']if i in plan['pruefe_19']else ('0.036' if i==1901 else '0.063'))for n in [25,26]for i in plan['pruefe_16']+plan['pruefe_19']]
 with ProcessPoolExecutor(max_workers=3) as pool:out=list(pool.map(solve,keys))
 (outfile/'Zeugen.json').write_text(json.dumps(out,separators=(',',':'))+'\n')

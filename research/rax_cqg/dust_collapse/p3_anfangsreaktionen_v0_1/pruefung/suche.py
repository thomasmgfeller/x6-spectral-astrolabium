# SPDX-License-Identifier: Apache-2.0
"""Optionale Suche nach Multiplikatoren. Die Zertifizierung benötigt weder SciPy noch NumPy."""
from modell import *
from collections import defaultdict
from scipy.optimize import linprog
import numpy as np
from concurrent.futures import ProcessPoolExecutor
def dual(g='H',k=32,W=2048,width=2048,boxes=None,threshold=1e-5,verbose=False,proj=None,limit=400,**opts):
 # Search only. Never replaces the exact proof.
 nvar=52
 B=np.eye(nvar)
 u=B[0]*0
 m=(B[51])
 names={}
 form=[]
 C=defaultdict(lambda:u.copy())
 pp=[1/8]*4
 for n,sgn in [(25,1),(26,-1)]:
  yy=(B[:25].copy() if n==25 else B[25:51].copy())
  yy[:3]=sgn*B[:3]
  for j in [8,9,10,n-1,20]:yy[j]=u
  for j in [3,7]:yy[j]/=2**21
  names[n]=yy
  beta=m*sgn
  # affine expressions in t, alpha=d/K in [0,.2/2^21], p and W
  tbox=boxes[n]
  past,c,o=graph(n)
  wt={**dict(enumerate(pp)),7:float(Q(model[str(n)]['fixed'][str(n+7)])),n-1:2**-20}
  for j in range(1,n):
   if j in Z:continue
   D=defaultdict(lambda:u.copy())
   for i,v in c[j].items():
    part=float(v)*(yy[i]-yy[j])
    D[j]+=part;D[i]-=part
   if j==18:
    D[18]+=beta;D[17]-=beta
   D['a']-=float(o[20].get(j,0))*beta
   if j in [8,9,10,n-1]:
    form.append((str(n)+'s'+str(j),D[j],[]))
   if j in wt:
    for i,x in D.items():
     if i=='a': C['a']+=x*wt[j]
     else:C[n,i]+=x*wt[j]
   else:
    cent=u.copy();dif=[]
    for i,x in D.items():
     if i=='a':mid=rad=.1/2**21
     else: mid,rad=tbox[i]
     cent+=x*mid
     if rad and x.any():dif.append(rad*x)
    form.append((str(n)+'w'+str(j),cent,dif))
  for i in (3,7):C[n,i]-=yy[i]*2**21
  C['0']+=yy[3]*(2**21*19/6+W-2048)+yy[7]*2**21*7
  C['W']+=yy[3]
  for i in Z:C['p',i]-=yy[i]
  for i in range(n):
   mid,rad=tbox[i]
   C['0']+=C[n,i]*mid;C[n,i]*=rad
 C['W']*=width
 C['0']+=C['a']*.1/2**21;C['a']*=.1/2**21
 for i in Z:C['p',i]*=1e-7
 form.append(('C',C.pop('0'),[v for v in C.values() if v.any()]))
 cons=[];bnd=[];idx=[]
 lims=[(-1,1)]*3+[(-limit,limit)]*(nvar-3)+[(-10,10)]
 if proj: lims[:3]=[(e,e)for e in proj]
 def add(z,v):
  idx.append(z);cons.append(np.r_[-v,float(z=='C')]);bnd.append(0 if z=='C' else -threshold)
 for z,mid,v in form:add(z,mid)
 for step in range(45):
  res=linprog(np.r_[u,-1.],A_ub=np.array(cons),b_ub=bnd,bounds=lims,options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
  if not res.success:
   if verbose:print(res.message)
   return None
  y=res.x[:-1];delta=res.x[-1]
  extra=0
  for z,mid,v in form:
   coeff=mid-sum((np.sign(y@r)*r for r in v),u)
   if (coeff@y<((delta if z=='C' else threshold)-3e-9)):
    add(z,coeff);extra+=1
  if not extra:break
 if verbose:
  print('k',k,'res',delta,'a',m@y,'iters',step)
  for n,yy in names.items():print(n,yy@y)
  print('actual',[(z,round(float(mid@y-sum(abs(r@y)for r in v)),10))for z,mid,v in form if mid@y-sum(abs(r@y)for r in v)<1e-5 or z=='C'])
  print('const losses',[(str(z),float(abs(y@r)))for z,r in C.items() if abs(y@r)>1e-8])
 return delta,{n:(yy@y).tolist()for n,yy in names.items()},m@y

def proposal(g,k,a,b,threshold=1e-5,limit=400,verbose=False):
    box={n:boxes(g,k,n,[a,b]) for n in [25,26]}
    q={n:{i:((l+h)/(2*SCALE),(h-l)/(2*SCALE))for i,(l,h)in enumerate(v)} for n,v in box.items()}
    z=dual(g,k,W=(a+b)/2,width=(b-a)/2,boxes=q,threshold=threshold,limit=limit,verbose=verbose)
    if z is None:return None
    margin,ys,m=z
    row=dict(g=g,k=k,W=[a,b],m=round(float(m)*SCALE))
    for n,v in ys.items():
        row['y'+str(n)]=[round(i*SCALE)for i in v]
        row['t'+str(n)]=box[n]
    return margin,row

def cell(g,k,a,b):
    for threshold,limit in [(1e-5,400),(2e-6,480),(4e-6,600),(1e-6,350)]:
        z=proposal(g,k,a,b,threshold,limit)
        if z and z[0]>0.000123 and z[1]['y25'][0]==SCALE:
            return [z]
    if b-a<=16:raise RuntimeError((g,k,a,b,None if z is None else (z[0],z[1]['y25'][:3])))
    mid=(a+b)//2
    return cell(g,k,a,mid)+cell(g,k,mid,b)

def block(task):
    g,k=task
    step=256 if g=='H' else 128
    results=[]
    for a in range(0,4096,step):
        results+=cell(g,k,a,a+step)
    print(g,k,len(results),min(x[0]for x in results),flush=True)
    return [x[1] for x in results]
if __name__=='__main__':
    import sys
    with ProcessPoolExecutor(max_workers=4)as pool:
        items=[r for section in pool.map(block,list(grid()))for r in section]
    if Path(sys.argv[1]).exists():
        raise FileExistsError('Bitte einen neuen Dateinamen für die Vorschläge wählen.')
    (Path(sys.argv[1])).write_text(json.dumps(items,ensure_ascii=False,separators=(',',':'))+'\n')

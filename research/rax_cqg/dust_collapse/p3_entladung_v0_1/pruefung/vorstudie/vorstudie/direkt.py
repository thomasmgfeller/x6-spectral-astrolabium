# SPDX-License-Identifier: Apache-2.0
"""Gemischte freie Gleichungen für t, v, U und alle Federn. Kein Einsatz der Ziellösungen."""
import sys,os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lauf import *
def solve(state,cmd,factor):
    k,H,u0=map(un,[state['k'],state['H'],state['u']])
    K=H*factor
    rows=[(un(t),degree(d)+(gM if d==0 else ZERO))for _,t,d in state['active']]
    old,=[un(t)for _,t,d in state['active']if d==0]
    m=len(rows)+5
    def gradient(q):
        t,v,u=q[:3]
        A=[ZERO]*m;J=[[ZERO]*m for _ in range(m)]
        A[0]=num(cmd['L'])
        A[1]=-19*S/2+k*(u-v)
        A[2]=-k*(u-v)-un(cmd['last'])
        J[1][1]=J[2][2]=-k;J[1][2]=J[2][1]=k
        def add(j,r,dr,z,d):
            D=K+r
            b=K*r/D;bp=dr*K*K/(D*D);bpp=-2*dr*dr*K*K/(D*D*D)
            d[j]=-1
            w=z-q[j]
            A[j]+=K*q[j];J[j][j]+=K
            A[1]-=bp*w*w/2;J[1][1]-=bpp*w*w/2
            for a,h in d.items():
                A[a]-=b*w*h
                J[a][1]-=bp*w*h;J[1][a]-=bp*w*h
                for l,y in d.items():J[a][l]-=b*h*y
        for j,(p,c) in enumerate(rows,3):
            add(j,c*S*(1+v),c*S,t-p,{0:1})
        add(m-2,k,ZERO,t-old-1-u,{0:1,2:-1})
        add(m-1,-H,ZERO,u-u0,{2:1})
        return A,J
    x=kf.trial(gradient,[old+1]+[ZERO]*(m-1))
    y,cert=kf.certify(gradient,x,B//10**4)
    assert max(z.width()for z in y)<B//10**28
    return y,cert
def one(task):
    tag,m=task
    loads,_=inputlist()
    d={'':init(int(tag[:2]),m)}
    out={}
    for n in (1,2,3):
        for seq in itertools.product(loads,repeat=n):
            token=''.join(seq)
            state=d[token[:-1]]
            msg=dict(L=loads[seq[-1]],id=str(7+n),last=m['endkraft']if n==3 else [0,0])
            pair=[solve(state,msg,f)for f in [2,4]]
            # Erst nach beiden Rechnungen die reduzierte Einzelgleichung aufrufen.
            row,nextstate=step(state,msg)
            d[token]=nextstate
            ref=[un(s)for s in row['x']]
            disp=[un(row['s'][a])for a,t,r in state['active']]+[un(row['s'][s])for s in ('e','U')]
            for factor,(ans,c) in zip([1,2],pair):
                assert all(x.meet(y) and (x-y).norm()<B//10**26 for x,y in zip(ref,ans[:3],strict=True))
                assert all((factor*x).meet(y)for x,y in zip(ans[3:],disp,strict=True))
                assert all((kf.point(x)-y).norm()<c['aussen']for x,y in zip(ans,ref+[s/factor for s in disp],strict=True))
            out[token]=[c for ans,c in pair]
    return out
def main(jobs):
    src=read(OLD/'daten/Eingaben.json')
    tasks=[(tag,dict(start=z['start'],endkraft=z['endkraft']))for tag,z in sorted(src.items())]
    with ProcessPoolExecutor(max_workers=jobs)as pool:
        data=dict(zip(sorted(src),pool.map(one,tasks),strict=True))
    allc=[c for v in data.values()for s in v.values()for c in s]
    assert len(allc)==624
    print('PASS 624 gemeinsame Feder-Feld-Lösungen · Radius und Defekt geprüft',flush=True)
    return data
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    save('Direkt.json',main(int(sys.argv[1])),'--generate'in sys.argv)

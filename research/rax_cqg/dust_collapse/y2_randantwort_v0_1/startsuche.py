"""Optional: propose centres using SciPy and NumPy. Does not change the archived centres."""
import argparse
import json
import numpy as np
from scipy.optimize import root
from rand import HERE,FREE,K,assemble,edges,eval_system,fields,offset,read,reference

def candidates():
    saved={}
    seeds=read('inputs/Startwerte.json')
    plans=[('heavy','fixed','heavy',0),('light','fixed','light',0),
           ('heavy','cal','heavy',0),('heavy','drive','heavy',1/8),
           ('light','transfer','light',0),('heavy','fixed_light_uhren','light',0),
           ('light','fixed_heavy_uhren','heavy',0),('heavy','fixed_viertel','heavy',0)]
    for side,kind,clock_side,drive in plans:
        clocks=tuple(FREE)+(() if kind.startswith('fixed') else (2,))
        y=[float(v.mid()) for v in fields(clock_side)[0]]
        w=[float(v.mid()) for v in fields(side)[1]]
        if kind=='fixed_viertel':
            for j in (7,8,9,10): w[j]/=4
        coeff={ab:float(k) for ab,k in edges.items()}
        goal=float(offset().mid())+drive
        def system(z,u):
            a,b=assemble(y,w,z,clocks)
            f,jac=eval_system(a,b,clocks,coeff,0.,float(K),u)
            return np.array(f),np.array(jac)
        initial=[float(v) for v in seeds[side]['Y']]+([y[2]] if 2 in clocks else [])+[float(v) for v in seeds[side]['w']]
        if kind=='transfer':
            xl,gl=reference('light')
            start=float((xl-gl/K).mid())
            t=0.;step=.02
            while t<1:
                next_t=min(1,t+step)
                u=start+(goal-start)*next_t
                attempt=root(system,initial,args=(u,),jac=True,tol=1e-11)
                error=np.max(np.abs(system(attempt.x,u)[0]))
                if not np.isfinite(error) or error>1e-9:
                    step/=2
                    if step<2e-7: raise ValueError('Fortsetzung stockt')
                    continue
                initial=attempt.x;t=next_t;step=min(.08,step*1.45)
            centre=initial
        else:
            sol=root(system,initial,args=(goal,),jac=True,tol=1e-11)
            centre=sol.x
        assert np.max(np.abs(system(centre,goal)[0]))<1e-9
        saved[side+'_'+kind]=[format(v,'.17g') for v in centre]
    return saved
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('ausgabedatei')
    path=parser.parse_args().ausgabedatei
    with open(path,'x') as output:output.write(json.dumps(candidates(),indent=2)+'\n')

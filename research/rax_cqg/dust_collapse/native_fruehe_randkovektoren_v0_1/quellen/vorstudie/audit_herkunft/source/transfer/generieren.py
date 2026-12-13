"""Use the archived field equations with prescribed smaller terminal weights."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
import mpmath as mp


def generate(native_dir):
    sys.path.insert(0,str(native_dir))
    import importlib.util
    spec=importlib.util.spec_from_file_location('native_staubpruefung',native_dir/'pruefen.py')
    mod=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=mod
    spec.loader.exec_module(mod)
    pair,ref=mod.archived('N22.json'),mod.archived('N23.json')
    def real(v):
        q=Q(v)
        return mp.mpf(q.numerator)/q.denominator
    out={}
    with mp.workdps(65):
        for label,prep,file in [('N25',mod.Preparation((23,),24),'startpunkte.json'),('N26',mod.Preparation((23,24),25),'startpunkte_gabel.json')]:
            order,edges=mod.build_order(pair,ref,prep)
            seeds=json.loads((native_dir/file).read_bytes())
            nc=len(prep.clocks);size=nc+len(prep.weights)
            ci={p:i for i,p in enumerate(prep.clocks)}
            wi={p:nc+i for i,p in enumerate(prep.weights)}
            edge=[(a,b,real(k)) for (a,b),k in sorted(edges.items())]
            for side in ('heavy','light'):
                z=mp.matrix([real(i) for i in seeds[side+'_21']])
                baseY,baseW=mod.fields(pair,side,21,[mod.I(0)]*size,prep)
                def residual(current,endweight):
                    y=[real(v.mid()) for v in baseY];w=[real(v.mid()) for v in baseW]
                    for i,j in ci.items():y[i]=current[j]
                    for i,j in wi.items():w[i]=current[j]
                    w[prep.terminal]=endweight
                    rows=mp.matrix([19]*len(wi)+[0]*nc);jac=mp.matrix(size)
                    for a,b,k in edge:
                        delta=y[b]-y[a]
                        if b in wi:
                            row=wi[b]-nc
                            rows[row]+=k*delta**2
                            for v,d in ((a,-1),(b,1)):
                                if v in ci:jac[row,ci[v]]+=2*d*k*delta
                        for i,sign in ((a,1),(b,-1)):
                            if i not in ci:continue
                            row=len(wi)+ci[i]
                            rows[row]+=sign*k*w[b]*delta
                            for v,d in ((a,-1),(b,1)):
                                if v in ci:jac[row,ci[v]]+=sign*d*k*w[b]
                            if b in wi:jac[row,wi[b]]+=sign*k*delta
                    return rows,jac

                def refine(start,weight):
                    value=start.copy()
                    for step in range(25):
                        f,jac=residual(value,real(weight))
                        if max(map(abs,f))<mp.mpf('1e-45'):
                            return value
                        value+=mp.lu_solve(jac,-f)
                    raise ArithmeticError('Newton iteration did not converge')

                for power in (22,23):
                    old_w=Q(1,2**(power-1));new_w=old_w/2
                    for part in range(1,5):
                        z=refine(z,old_w+(new_w-old_w)*part/4)
                    centre=[str(Q(mp.nstr(v,40))) for v in z]
                    cert=mod.certify(pair,side,power,centre,edges,order,prep)
                    radii=[Q(1,10**7)]*nc+[Q(1,10**10)]*len(wi)
                    enclosed=[mod.I(v)+mod.I(-r,r) for v,r in zip(centre,radii,strict=True)]
                    y,w=mod.fields(pair,side,power,enclosed,prep)
                    assert all((y[b]-y[a]).l>0 for a,b in order)
                    assert all(w[i].l>0 for i in set(range(len(w)))-set(mod.ZERO))
                    out[f'{label}_{side}_{power}']=dict(quelle=dict(side=side,order=sorted(order),
                        coeff=[[a,b,str(k)] for (a,b),k in sorted(edges.items())],
                        y=[v.data() for v in y],w=[v.data() for v in w]),
                        zentrum=centre,zertifikat=cert)
    sys.path.pop(0)
    return out

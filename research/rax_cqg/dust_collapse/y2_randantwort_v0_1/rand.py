"""Prepared order and residuals. All coupling constants are exact."""
import json
from fractions import Fraction as Q
from pathlib import Path
from original.brueche import I
from original.modell import DEVICE, FREE, POS, ZERO, make
HERE=Path(__file__).resolve().parent
def read(name):
    return json.loads((HERE/name).read_text())
pair=read('inputs/N22.json')
archive=read('inputs/N23.json')
rel,edges=make(pair,archive['Vergangenheit_22'],archive['Zukunft_22'])
edges[22,21]+=100
edges[22,7]-=Q(89,8)
K=Q(1,8)

def fields(side):
    return tuple([I(*ab) for ab in pair[side][key]]+[I()] for key in ('clock_box','weight_box'))

def current(y,w,coeff,site,zero):
    return sum((k*w[b]*(y[b]-y[a]) for (a,b),k in coeff.items() if a==site),zero)-sum(
        (k*w[b]*(y[b]-y[a]) for (a,b),k in coeff.items() if b==site),zero)

def reference(side):
    rec=archive['Randpraeparationen'][side]['Zwei_Links_Nennpunkt']
    y=[I(*a) for a in rec['rohe_Uhren']]
    w=[I(*a) for a in rec['Gewichte']]
    return y[2]-y[0],current(y,w,edges,2,I())

def offset():
    x,g=reference('heavy')
    return x-g/K

def assemble(y,w,z,clocks):
    y,w=list(y),list(w)
    for i,v in zip(clocks,z[:len(clocks)],strict=True):
        y[i]=v
    for i,v in zip(POS,z[len(clocks):],strict=True):
        w[i]=v
    return y,w

def eval_system(y,w,clocks,coeff,zero,k,external):
    indices={i:n for n,i in enumerate(clocks)}
    positive={i:j for j,i in enumerate(POS)}
    n=len(POS)+len(clocks)
    f=[zero+19 for _ in POS]+[zero for _ in clocks]
    jac=[[zero for _ in range(n)] for _ in range(n)]
    for (a,b),c in coeff.items():
        dt=y[b]-y[a]
        if b in positive:
            i=positive[b]
            f[i]+=c*dt*dt
            if a in indices:
                jac[i][indices[a]]-=2*c*dt
            if b in indices:
                jac[i][indices[b]]+=2*c*dt
        for site,sign in ((a,1),(b,-1)):
            if site not in indices:
                continue
            i=len(POS)+indices[site]
            f[i]+=sign*c*w[b]*dt
            if a in indices:
                jac[i][indices[a]]-=sign*c*w[b]
            if b in indices:
                jac[i][indices[b]]+=sign*c*w[b]
            if b in positive:
                jac[i][len(clocks)+positive[b]]+=sign*c*dt
    if 2 in indices:
        i=len(POS)+indices[2]
        f[i]+=k*(external-(y[2]-y[0]))
        jac[i][indices[2]]-=k
    return f,jac

def fourth_origin():
    return next(o for o in read('inputs/N27.json')['Schwere_Faelle'] if 18 in o['U'])

def extended_graph(origin,ids):
    a,b=23,24
    g=rel|{(i,a) for i in origin['P']}|{(a,j) for j in origin['U']}|{(i,b) for i in origin['Q']}|{(a,b)}
    for j,n in zip((25,26,27),ids,strict=True):
        g.update((i,j) for i in set(origin['Alte_Ideale'][n])|{a,b})
    return g|{(25,26),(26,27),(25,27)}

def layer(graph,a,b):
    depth=sum((a,v) in graph and (v,b) in graph for v in range(28))
    return Q((1,-9,16,-8,0)[min(4,depth)])-Q((a,b) in DEVICE,10**11)

def square(z):
    return I(0 if z.l<=0<=z.h else min(z.l**2,z.h**2),z.mag()**2)

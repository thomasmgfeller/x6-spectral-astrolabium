# SPDX-License-Identifier: Apache-2.0
"""Empfindlichkeit, separate Differenzuhr und Unsicherheit der Federkonstanten."""
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root/'leser')]
from varianten import Versuch,inputs,UNIT,RAD,Q,norm,op,WEIGHTS,ceil,floor,score,after,BASIS,A,B,C,name,raw,ROOT,Pool,csvstring
from raster import L0
import zeiten as z

def no_material(*args):
    raise AssertionError('Feldgleichung gesperrt')
z.calc=z.bracket=no_material
def uncertain(y,e):
    t,d,W=z.parse(y)
    eps=10**(72-e)
    pair=[j*z.I(z.B-eps,z.B+eps)for j in y['feder']]
    solutions=[];outcomes={}
    for n in (25,26):
        for sa,u in z.roots(n,t,21):
            early={**t,21:u}
            v=z.roots(n,early,23)
            assert len(v)==1
            sol,reason,stats=z.evaluate(n,{**early,23:v[0][1]},d,W,pair)
            outcomes[str(n)+sa+v[0][0]]=dict(status=reason,**stats)
            solutions+=sol
    assert len(solutions)==1
    w={str(j):solutions[0][0][i].pack()for i,j in enumerate(WEIGHTS)}
    return dict(kappa=None,gewichte=w,anzahl=1,zweige=outcomes)
def control(q,x,pair,alpha,beta):
    # Direkter Abgleich mit dem rationalen Originalgradienten samt Federbeiträgen.
    g,M,_=q.q.eq(x,q.p,q.W)
    for i in (0,1):
        g[i]=x[i+1]-q.x[i+1]-g[i]/pair[i]
        M[i]=[Q(i==j)-v/pair[i]for j,v in enumerate(M[i])]
    from path import defect,mv
    R=[[Q(0)]*len(q.R)for _ in q.R]
    for j,r in enumerate(q.R):
        for i,v in r:R[j][i]=Q(v,10**84)
    assert defect(R,M)<=alpha and norm(mv(R,g))<=beta
def calc(args):
    k,W=args;q=Versuch(k,W)
    delta=q.err+q.rb*(q.q.L*q.r+10**6*q.e)
    v=q.rt+q.rb
    assert delta<Q('1e-40') and max(abs(g)for g in q.G[:2])<4*10**84
    sens_error=(v*delta*4+v*(q.M+q.q.L*q.r)*q.r)/((1-delta)*L0)
    assert sens_error<Q('1e-49')
    c1,c2=q.sens[16]
    assert c1<0<c2
    eps=Q('1e-49')
    bounds=[floor((abs(c1)-eps)*10**9/(c2+eps)),ceil((abs(c1)+eps)*10**9/(c2-eps))]
    lin=[];data=[]
    for pair in (BASIS,A,B,C):
        x,alpha,beta=q.state(pair)
        if k in ('a390b141f8aa25','8e39626ea0a6f8','V25-','C26+'):control(q,x,pair,alpha,beta)
        w=[x[q.n+j]for j in WEIGHTS]
        rem=max(abs(w[i]-q.x[q.n+j]-sum(t*L0/p for t,p in zip(q.sens[j],pair)))
                for i,j in enumerate(WEIGHTS))+q.r+RAD+sum(eps*L0/p for p in pair)
        lin.append(ceil(rem*UNIT))
        if pair==C:continue
        variants=[('Diff48',46,48,0)]
        if pair in (BASIS,B):variants.append(('Diff47',46,47,0))
        if pair==B and W==2042:variants+=[('Tol'+str(e),46,0,e)for e in (30,28,26,25)]
        for method,d,delta_clock,cal in variants:
            y=q.packet(x,pair,d,delta_clock)
            result=uncertain(y,cal)if cal else z.read(y)
            widths,dist=score(w,result)
            interval=after(y,result)
            assert interval.a<=q.kap-q.kr<=q.kap+q.kr<=interval.b
            data.append((method,name(pair),max(widths),max(dist),ceil(interval.width()*UNIT)))
    return [W,k,q.n,round(c1*UNIT),round(c2*UNIT),*bounds,*lin],data
def run(jobs):
    tasks=[(k,w)for w in (2042,2054)for k in sorted(inputs())]
    with Pool(jobs)as pool:records=pool.map(calc,tasks,chunksize=2)
    slopes=[];extra={}
    for row,data in records:
        slopes.append(row)
        for m,p,u,e,kw in data:extra.setdefault((row[0],p,m),[]).append((u,e,kw))
    out=[]
    for (w,p,m),v in sorted(extra.items()):
        assert len(v)==63
        out.append([w,p,m,*map(max,zip(*v)),sum(kw<=10**33 for u,e,kw in v)])
    return {'daten/Empfindlichkeit.csv':csvstring(['W','Fall','N','c1','c2','r_unten_1e9','r_oben_1e9','Rest_Basis','Rest_A','Rest_B','Rest_C'],slopes),
           'daten/Zusatz.csv':csvstring(['W','Paar','Test','U','E','Kappa','Ziel'],out)}
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    for f,t in run(int(sys.argv[1])).items():
        path=ROOT/f
        if '--generate'in sys.argv:path.write_text(t)
        assert path.read_bytes()==t.encode(),f
    print('PASS Empfindlichkeiten, 32 rationale Gegenrechnungen, separate Differenzuhr und Federunsicherheit')

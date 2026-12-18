# SPDX-License-Identifier: Apache-2.0
"""A6. Getrennte Schranken für die Auswertung aus dem strikten Vergangenheitsbereich."""
import sys,json,csv,io
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as Q
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve() if __name__=='__main__' and len(sys.argv)>1 else BASE/'X6_Anfangsreaktionen'))
from modell import graph,Z,boxes,w7,S,grid,SCALE,R,Amax,target
T=10**18
def low(x):return x.numerator*T//x.denominator
def inner(row,n):
    g,k=row['g'],row['k']
    sig=1 if n==25 else -1
    a=Q(63,2500)if g=='H'else Q(23,625)
    m=Q(0)if g=='H' else Q(-191,100)
    assert type(row['m'])is int and row['m']==m*T and row['W']==[0,4096]
    src,c,out=graph(n)
    assert src[21]=={0,1,2,15,16,17,19,20,22}
    assert all(c[i]==graph(51-n)[1][i] and src[i]==graph(51-n)[0][i] for i in src[21])
    assert row[f't{n}']==boxes(g,k,n,[0,4096])
    times=row[f't{n}'];values=row[f'y{n}']
    assert len(values)==len(times)==n and all(type(v)is int for v in values)
    assert all(type(z)is int for x in times for z in x)
    bounds={i:(Q(l,T),Q(h,T))for i,(l,h) in enumerate(times)}
    bounds.update({'alpha':(Q(0),Amax),'W':(Q(0),Q(4096))})
    bounds.update({('p',i):(-R,R)for i in Z})
    y=[Q(v,T)for v in values]
    B=(8,9,10,n-1)
    assert all(y[i]==0 for i in (*B,0,1,2))
    assert all(set(out[i]).issubset(B) for i in B)
    assert all(bounds[i][0]==bounds[i][1]for i in B)
    assert sum(abs(u) for u in out[20].values())<=67
    fixed={0:Q(1,8),1:Q(1,8),2:Q(1,8),3:Q(1,8),7:w7,n-1:Q(1,2**20)}
    fixedpart=defaultdict(Q)
    const=y[3]*(S*Q(19,6)-2048)+y[7]*S*7
    fixedpart[3]-=y[3]*S
    fixedpart['W']+=y[3]
    fixedpart[7]-=y[7]*S
    for i in Z:fixedpart['p',i]-=y[i]
    def minimum(E):
        return sum(min(v*l,v*h)for u,v in E.items() for l,h in [bounds[u]])
    slopes=[];free=[]
    for j in range(n):
        if j in Z:continue
        d=defaultdict(Q)
        for i,v in c[j].items():
            term=v*(y[i]-y[j])
            d[j]+=term
            d[i]-=term
        if j==18:
            d[18]+=sig*m
            d[17]-=sig*m
        d['alpha']-=sig*m*c[j].get(20,0)
        if j in B:slopes.append(d[j])
        if j in fixed:
            for i,v in d.items():fixedpart[i]+=v*fixed[j]
        else:
            l=sig*({16:a,19:-1}.get(j,0))
            free.append(l+minimum(d))
    C=const+minimum(fixedpart)
    assert len(slopes)==4 and len(free)==n-10
    assert min(slopes)>0 and min(free)>0,(g,k,n,min(slopes),min(free))
    return C,min(free),min(slopes)
def calculate():
    rows=json.loads((BASE/'Praefix.json').read_bytes())
    assert [(r['g'],r['k'])for r in rows]==list(grid())
    result=[]
    for row in rows:
        g,k=row['g'],row['k']
        assert type(k)is int
        a=Q(63,2500)if g=='H'else Q(23,625)
        lo,d1,s1=inner(row,25)
        neg,d2,s2=inner(row,26)
        L,U=low(lo),-low(neg)
        assert L>U and low((lo+neg)/(1+a))>1227*10**10
        tau=Q(target[g][str(k)][1])
        assert tau==(Q(39,8) if g=='H' else Q(40654161,8388608))
        assert (tau-5*R/S>Q('4.86') if g=='H' else tau+5*R/S<Q('4.86'))
        h,margin=((-5476,299) if g=='H' else (-9059,192))
        assert L-h*10**12>margin*10**10 and h*10**12-U>margin*10**10
        result.append([g,k,int(a*T),row['m'],L,U,L-U,(L+U)//2,low((lo+neg)/(1+a)),low(min(d1,d2)),low(min(s1,s2))])
    return result
def csv_bytes(result):
    stream=io.StringIO()
    w=csv.writer(stream,lineterminator='\n')
    w.writerow('Reihe k a m L25 U26 L25_minus_U26 Mitte Gewichtsabstand_min Spalten_min Steigungen_min'.split())
    w.writerows(result)
    return stream.getvalue().encode()
if __name__=='__main__':
    if not __debug__:raise SystemExit('Prüfbedingungen aktivieren')
    result=calculate()
    for s in 'HG':
        r=[x for x in result if x[0]==s]
        print('min',s,min(r,key=lambda v:v[6]),min(z[4]for z in r),max(z[5]for z in r))
    print('Minima',*[min(x[i]for x in result)for i in [6,8,9,10]])
    print('Anker',result[63])
    assert (BASE/'Schwellen.csv').read_bytes()==csv_bytes(result)

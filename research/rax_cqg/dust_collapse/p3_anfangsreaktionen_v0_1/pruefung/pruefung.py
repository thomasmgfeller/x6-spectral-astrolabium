# SPDX-License-Identifier: Apache-2.0
"""Rationale Auswertung. Keine Optimierung und keine Gleitkommawerte im Nachweis."""
from collections import defaultdict
from modell import Q,I,BASE,graph,boxes,Z,S,SCALE,Amax,R,w7,grid
import json,io,csv
T=10**18
def low(x): return x.numerator*T//x.denominator
def check(row):
    g,k=row['g'],row['k']
    assert type(k) is int and type(row['m']) is int
    assert row['m']>0 and row['y25'][1]>0>row['y25'][2]
    a,b=row['W']
    assert type(a) is int and type(b) is int and 0<=a<b<=4096
    assert row['y25'][0]==SCALE and all(row['y25'][i]==-row['y26'][i]for i in range(3))
    alpha=I(0,Amax)
    coeff=defaultdict(Q)
    limits={'W':I(a,b),'alpha':alpha,**{('p',i):I(-R,R)for i in Z}}
    independent=Q(0)
    constant=Q(0)
    columns=[];slopes=[]
    for n,sign in [(25,1),(26,-1)]:
        _,c,_=graph(n)
        z=row[f't{n}'];y=row[f'y{n}']
        assert len(y)==len(z)==n and all(type(i) is int for i in y)
        assert all(type(i) is int for ends in z for i in ends)
        assert z==boxes(g,k,n,[a,b])
        t=[I(Q(l,SCALE),Q(h,SCALE)) for l,h in z]
        limits.update({(n,i):v for i,v in enumerate(t)})
        y=[Q(h,SCALE)for h in y]
        m=sign*Q(row['m'],SCALE)
        out=(8,9,10,n-1)
        assert all(y[j]==0 and t[j].l==t[j].h for j in out)
        assert all(y[j]==0 for j in c if any(i in out for i in c[j]))
        fixed={0:Q(1,8),1:Q(1,8),2:Q(1,8),3:Q(1,8),7:w7,n-1:Q(1,2**20)}
        localalpha=Q(0)
        for j,inc in c.items():
            if j in Z:continue
            # D_j = sum_i c_ij*(y_i-y_j)*(t_j-t_i), plus difference identity
            d={i:v*(y[j]-y[i]) for i,v in inc.items()}
            d[j]=-sum(d.values(),Q(0))
            if j==18:
                d[j]+=m
                d[17]-=m
            slope=-m*inc.get(20,0)
            if j in out:slopes.append(d[j])
            if j in fixed:
                for i,r in d.items():
                    coeff[n,i]+=fixed[j]*r
                localalpha+=fixed[j]*slope
            else:
                v=sum((r*t[i]for i,r in d.items()),I(0))+slope*alpha
                columns.append(v.l)
        coeff['alpha']+=localalpha
        constant+=y[3]*(S*Q(19,6)-2048)+y[7]*S*7
        coeff['W']+=y[3]
        coeff[n,3]-=y[3]*S
        coeff[n,7]-=y[7]*S
        for i in Z:coeff['p',i]-=y[i]
        independent+=min(0,localalpha*Amax)-R*sum(abs(y[i])for i in Z)
    # Constraints are tested on full real boxes. Repeated variables stay correlated.
    assert len(slopes)==8 and len(columns)==31
    assert min(slopes)>0 and min(columns)>0
    constant+=sum((v*limits[key]).l for key,v in coeff.items())
    # Conservative additional check with p and d/K independent in both orders.
    weaker=constant+independent-min(0,coeff['alpha']*Amax)+R*sum(abs(coeff['p',i])for i in Z)
    assert constant>=weaker>0
    norm=sum(abs(Q(i,SCALE))for i in row['y25'][:3])
    mabs=abs(Q(row['m'],SCALE))
    assert mabs>0 and constant/norm>Q('0.00018962')
    assert weaker/mabs>Q('1.7679e-6')
    return [g,k,a,b,*row['y25'][:3],low(constant),low(constant/norm),low(min(columns)),
            low(min(slopes)),low(weaker/norm),low(weaker/mabs),low(mabs)]

def calculate(src):
    data=json.loads(src.read_bytes())
    assert len(data)==1408
    results=[check(r) for r in data]
    assert [v[:4]for v in results]==[[g,k,l,l+step] for g,k in grid() for step in [256 if g=='H' else 128] for l in range(0,4096,step)]
    cols='Reihe k W_links W_rechts y0 y1 y2 C_min Norm_min D_min Steigung_min Norm_bei_gleichem_d_getrennte_K_p d_Differenz_min Betrag_m'.split()
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow(cols);w.writerows(results)
    def stats(rows):
        return dict(Zellen=len(rows),**{cols[i]:min(q[i]for q in rows)for i in range(7,13)},
                    Norm_Zelle=min(rows,key=lambda x:x[8])[:4],C_Zelle=min(rows,key=lambda x:x[7])[:4])
    report={'Nenner':T,'gesamt':stats(results),'H':stats([z for z in results if z[0]=='H']),
            'G':stats([z for z in results if z[0]=='G']),
            'Beispiel_H32':dict(zip(cols,next(z for z in results if z[:3]==['H',32,2048]),strict=True))}
    return {'Grenzen.csv':out.getvalue().encode(),'Bilanz.json':(json.dumps(report,indent=2,ensure_ascii=False)+'\n').encode()}
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Ohne Optimierung starten')
    data=calculate(BASE/'Zertifikate.json')
    for path,content in data.items():assert (BASE/path).read_bytes()==content
    print('PASS | 76 Zeilen mit 1408 lückenlosen reellen W-Intervallen, 43648 freie Spalten und 11264 Ausgangssteigungen.')
    print('PASS | Untergrenze der Maximumsnorm in 10^-18',json.loads(data['Bilanz.json'])['gesamt']['Norm_min'])

# SPDX-License-Identifier: Apache-2.0
"""Getrennter Abgleich der Einschliessungen mit den Referenzgeschichten."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cells import *
from caltest import eichung
from collections import Counter
from itertools import product

def axes(n):
    # Prüft ALLE Spalten des Gradienten des quadratischen Restes
    # gegen die direkt erneut aufgestellte Modellmatrix in rationaler Arithmetik.
    q=Model(n);p=list(map(Q,[100,4,1,2,3]));x=list(map(Q,q.seed()))
    X=[x[:],x[:],x[:]];obs=[Q(0)]*9
    g,L=system(q,p,X,obs)
    m=len(q.idx);r=len(g)
    terms=polynomial(n)
    for index in range(r):
        Y=[v[:] for v in X];z=zparam(p)
        if index<3*m:
            t,j=divmod(index,m)
            for a in range(3):
                if t==0 or a==t:Y[a][q.idx[j]]+=1
        else:z[index-3*m]+=1
        f,A=system(q,unparam(z),Y,obs)
        v=[a[index]+b for a,b in zip(L,g)]
        T=[u[:] for u in L]
        for (a,b),col in terms.items():
            if index==a==b:
                for i,c in col.items():v[i]+=c
            if index==a:
                for i,c in col.items():T[i][b]+=c
            if index==b:
                for i,c in col.items():T[i][a]+=c
        assert v==f and T==A
    return r

def prepare():
    cases={}
    for f in ('Referenz','Kollision','Zusatzreferenz'):
        for k,r in read(f).items():cases[k]=(r,[k],Q('1e-70'))
    assert len(cases)==31
    for k,r in json.loads((ROOT/'pair'/'witness.json').read_text()).items():
        cases[k]=(r,[k[:3],'R'+k,k],Q('1e-70'))
    for k,r in json.loads((ROOT/'fixed.json').read_text()).items():
        s=dict(n=r['n'],params=r['p'],X=[r['X'][3]]+r['X'][:3],group='Fix')
        cases[k]=(s,['N'+k[1:3],'M'+k[1:3],k],Q(r['radius']))
    assert len(cases)==39
    return cases
def vector(q,p,X):
    return [x[i]-(X[0][i] if j else 0)for j,x in enumerate(X)for i in q.idx]+zparam(p)
def ratios(a,b):
    assert b[0]>0
    return [min(i/j for i in a for j in b),max(i/j for i in a for j in b)]
def prove_data():
    charts=json.loads((ROOT/'boxen.json').read_text())
    items=json.loads((ROOT/'intervalle.json').read_text())
    assert items==aggregate(charts)
    assert len(charts)==66 and len(items)==47
    assert len(set((r['key'],r['n'])for r in charts))==66
    totals=Counter();ref={};tests=readings()
    for row in charts:
        n=row['n'];q=Model(n)
        x=[list(map(Q,z))for z in row['X']]
        # Die starre Sonde respektiert die Ordnung schon im Suchgebiet.
        assert min(x[0][j]-x[0][i] for i,j in eichung.netz(n)[1])>Q('0.70')+Q('2e-5')
        row['vector']=vector(q,list(map(Q,row['p'])),x)
        if 'skipped' in row:totals['material']+=len(items)
        else:
            for v in row['cases'].values():totals[v.get('out','kept')]+=1
    assert sum(totals.values())==66*47
    for key,(r,labels,rad) in prepare().items():
        n=r['n']; q=Model(n); p=list(map(Q,r['params']))
        X=[list(map(Q,x)) for x in r['X'][1:]]
        d=X[2][n+9]-X[2][n+8]
        s='+' if d>0 else '-'
        assert abs(d)>2*rad
        eps=rad if r['group']=='Fix' else Q(0)
        v=vector(q,p,X)
        delta=[rad]*len(q.idx)+[2*rad]*(2*len(q.idx))+[eps]*5
        regions=[t for t in charts if t['n']==n and all(abs(a-b)+e<=Q(u,U)
            for a,b,e,u in zip(t['vector'],v,delta,radius(q),strict=True))]
        assert regions and all('skipped' not in t for t in regions)
        assert any(t['key']==labels[0] for t in regions)
        par=[[a-eps,a+eps] for a in zparam(p)]
        original=[par[0],ratios(par[1],par[0])]+[ratios(u,par[1]) for u in par[2:]]
        P=controls(X[0])+controls(X[1]);w=X[0][n+4]
        possible9={i for i in range(round(w*10**9)-2,round(w*10**9)+3)
                   if abs(w-Q(i,10**9))<=ERR+rad+Q('5e-10')}
        assert possible9=={round(tests[k][0][8]*10**9)for k in labels if tests[k][1]==9}
        assert Q('0.00681')<w-rad<w+rad<Q('.012')
        for k in labels:
            y,wd,pd=tests[k]
            # Kraftmessung nur mit Rundungsfehler. Bei w4 zusätzlich die Sonde.
            assert all(abs(a-b)+2*K*rad<Q(1,2*10**(pd if i in (3,7)else 13))
                       for i,(a,b)in enumerate(zip(P,y[:8])))
            assert abs(w-y[8])+rad+(ERR if wd==10 or len(labels)==1 else 0)<Q(1,2*10**wd)+(ERR if k[0]=='R' else 0)
            result=items[k]
            assert result['n']==[n] and result['decision']==('?' if k in ('N25','N26','M25','M26') else s)
            for region in regions:
                a=region['cases'][k]
                assert Q(a['D'][0],U)<=d-2*rad<d+2*rad<=Q(a['D'][1],U)
                for (lo,hi),(i,j) in zip(original,a['theta'],strict=True):
                    assert Q(i,U)<=lo<=hi<=Q(j,U)
        ref[key]=dict(n=n,group=r['group'],sign=s,labels=labels,boxes=len(regions),
                 D_approx=format(dec(d),'.18E'),last=items[labels[-1]]['decision'])
    assert len(ref)==39 and all(v['last']==v['sign']for v in ref.values())
    archive=[items[i]['D'] for i in ref if len(i)==14]
    assert len(archive)==31 and min(min(map(abs,t)) for t in archive)>Q('1.2405e-10')*U
    assert max(b-a for a,b in archive)<2*Q('2.548e-11')*U
    from reader import answer
    def get(k):
        v,wd,pd=tests[k]
        return answer(v[:8],v[8],wd,pd)
    paths=Counter()
    for k,v in ref.items():
        if len(k)==14:
            assert get(k)==v['sign'];paths['stage1']+=1
        elif k.startswith('N'):
            assert get('R'+k)==v['sign'] and get(k[:3])=='W4'
            assert get(k)==v['sign'];paths['stage2']+=1
        else:
            assert get('N'+k[1:3])=='W4' and get('M'+k[1:3])=='P22'
            assert get(k)==v['sign'];paths['stage3']+=1
    assert answer(['0']*8,'0',9,13)=='OPEN'
    return dict(totals=dict(totals),references=ref,ideal_paths=dict(paths))
def run(pool):
    out=prove_data()
    out['directions']=pool.map(axes,[25,26])
    return raw(out)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Optimierung deaktivieren.')
    from multiprocessing import Pool
    with Pool(2)as pool:data=run(pool)
    if '--generate' in sys.argv:(ROOT/'audit.json').write_bytes(data.encode())
    else:assert data.encode()==(ROOT/'audit.json').read_bytes()
    print('PASS: 39 Referenzen | 47 Meldungen | 66 Boxen | 262 Koordinatenrichtungen')

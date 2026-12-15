# SPDX-License-Identifier: Apache-2.0
from inverse import *
from erzeugen import raw
from ablauf import sha
from lesen import fit
import sys,shutil,subprocess,tempfile
def extra(keydata):
    key,obs=keydata
    forces=obs['forces']
    base=fit(('13',key,forces))[2]
    n=base['selected']
    if n is None:return key,dict(base=base)
    q=Model(n)
    init=list(map(D,base['rows'][0]['params']))
    outputs={'base':base}
    for d,weight in obs['w4'].items():
        p=init[:]
        X=[q.solve(p,w)[0] for w in WPAIR]
        use=[0,1,3,7,8]
        data=list(map(D,forces))+[D(weight)]
        for it in range(16):
            u=[];T=[];R=[];E=[]
            for w,x in zip(WPAIR,X):
                g,A,B=q.eq(x,p,w)
                h=q.padded(solve(A,[[a]+b for a,b in zip(g,B)]))
                H=trans(h);u.append(H[0]);T.append([row[1:] for row in h])
                R+=trans(list(map(force_der,H[1:])))
                E.extend(a-b for a,b in zip(controls(x),force_der(H[0])))
            E.append(X[0][n+4]-u[0][n+4]);R.append(T[0][n+4])
            dp=[z[0] for z in solve([R[i] for i in use],[[E[i]-data[i]] for i in use])]
            dx=[[a+b for a,b in zip(z,mv(L,dp))] for L,z in zip(T,u)]
            if max(norm(dp),norm(dx[0]),norm(dx[1]))<D('1e-65'):break
            p=[a+b for a,b in zip(p,dp)]
            X=[[a-b for a,b in zip(x,v)] for x,v in zip(X,dx)]
        else:raise ValueError('Newton')
        y,_=q.solve(p,2051,X[1])
        rem=[a-b for a,b in zip(controls(X[0])+controls(X[1])+[X[0][n+4]],data)]
        assert norm([rem[i]for i in use])<D('1e-54')
        ok=all(norm(controls(x))<D('1e-7') and all(x[i]<x[j] for i,j in q.E)
             and all(0<x[n+j]<1 for j in range(n) if j not in Z) for x in X+[y])
        outputs[d]=dict(params=list(map(str,p)),D=str(y[n+9]-y[n+8]),it=it,
          valid=ok,err=str(norm(rem)),residual=list(map(str,rem)))
    return key,outputs
def generate(out,plan):
    r=json.loads((out/'Referenz.json').read_text())
    r.update(json.loads((out/'Kollision.json').read_text()))
    tests={}
    for n in plan['N']:
        q=Model(n)
        for m in plan['m']:
            k=D(plan['k_start'])
            for i in range(6):
                x,p=q.solve([k,m],cal=True)
                T=q.deriv(x,p,2048,True)[1]
                k-=(x[n+9]-x[n+8])/(T[q.idx.index(n+9)][0]-T[q.idx.index(n+8)][0])
            assert abs(x[n+9]-x[n+8])<D('1e-50')
            for v in plan['offset_signs']:
                x,p=q.solve([(k+v*D('.00015')).quantize(D('1e-50')),m],cal=True)
                p[2:]=[(a+b*D('1e-9')).quantize(D('1e-50')) for a,b in zip(p[2:],(7,11*v,-19))]
                X=[q.solve(p,w)[0]for w in (2048,2042,2054,2051)]
                key=hashlib.sha256(raw([n,list(map(str,p))]).encode()).hexdigest()[:14]
                tests[key]=dict(n=n,group="Neu",params=list(map(str,p)),X=[list(map(str,x)) for x in X],
                    D=str(X[3][n+9]-X[3][n+8]))
    r.update(tests);V={}
    (out/'Zusatzreferenz.json').write_text(raw(tests))
    for i,t in r.items():
        X=[list(map(D,x)) for x in t['X']]
        P=controls(X[1])+controls(X[2])
        V[i]=dict(forces=[str(round(u,13))for u in P],w4={str(d):str(round(X[1][t['n']+4],d)) for d in plan['w4_digits']})
    (out/'Zusatzmessung.json').write_text(raw(V))
    return r
def run(out,workers):
    plan=json.loads((HERE/'Zusatzplan.json').read_text())
    ids={k:sha(HERE/k) for k in ['Zusatzplan.json','zusatz.py','inverse.py','modell.py','lesen.py']}
    (out/'Zusatz_SHA256.json').write_text(raw(ids))
    r=generate(out,plan)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp);(tmp/'quellen').mkdir()
        for path in ['modell.py','inverse.py','lesen.py','quellen/Zertifikat.lean','zusatz.py','ablauf.py','erzeugen.py','grenze.py']:
            shutil.copyfile(HERE/path,tmp/path)
        shutil.copyfile(out/'Zusatzmessung.json',tmp/'Zusatzmessung.json')
        subprocess.run([sys.executable,'-B','-S','zusatz.py','--reader',str(workers)],cwd=tmp,check=True)
        shutil.copyfile(tmp/'Zusatzprognose.json',out/'Zusatzprognose.json')
    f=json.loads((out/'Zusatzprognose.json').read_text())
    summary={}
    for k in ('base','9','8'):
        values={}
        for key,l in r.items():
            z=f[key];n=z['base']['selected']
            g=z['base']['rows'][0] if k=='base' else z[k]
            ok=n==l['n'] and g['valid']
            for group in (l['group'],'Alle'):
                a=values.setdefault(group,dict(cases=0,N=0,both=0,valid=0,control='0',error='0',k='0',m='0'))
                a['cases']+=1;a['N']+=n==l['n'];a['valid']+=g['valid']
                a['both']+=ok and D(g['D'])*D(l['D'])>0
                a['control']=str(max(D(a['control']),D(g['err'])))
                a['error']=str(max(D(a['error']),abs(D(g['D'])-D(l['D']))))
                for j,p in enumerate(('k','m')):a[p]=str(max(D(a[p]),abs(D(g['params'][j])-D(l['params'][j]))))
        summary[k]=values
    (out/'Zusatzvergleich.json').write_text(raw(summary))
if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--reader':
        from multiprocessing import Pool
        with Pool(int(sys.argv[2])) as pool:data=dict(pool.map(extra,json.loads((HERE/'Zusatzmessung.json').read_text()).items()))
        (HERE/'Zusatzprognose.json').write_text(raw(data))
    else:run(HERE/'daten',3)

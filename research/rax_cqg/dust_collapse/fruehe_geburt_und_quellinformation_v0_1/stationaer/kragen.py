"""Exact feasibility of progressively restricting old sources to the archived collar."""
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def solve(A,b):
    echelon,pivots=DomainMatrix.from_Matrix(A.row_join(b)).rref()
    if A.cols in pivots:
        return None
    echelon=echelon.to_Matrix()
    x=sp.zeros(A.cols,1)
    for i,j in enumerate(pivots):
        x[j]=echelon[i,-1]
    assert A*x==b
    return x


def conditions(data,allowed,mass):
    n,full,L,rel,a,b,c=data
    reachable={1}|{v for u,v in rel if u==1}
    allowed=set(allowed)&reachable
    active={i for i in range(n) if a[i] or b[i]}
    rows=[];rhs=[];names=[]
    def add(label,row,value):
        rows.append(row);rhs.append(value);names.append(label)
    I=sp.eye(n)
    for i in sorted(set(range(n))-reachable):
        add('Feld_'+str(i),I.row(i),0)
    for i in sorted(set(range(n))-allowed):
        add('Quelle_'+str(i),L.row(i)+mass*I.row(i),0)
    for i in sorted({6,11,13}|(active-allowed)):
        add('Sollwert_'+str(i),I.row(i),1)
    add('Empfaenger',sp.Matrix([[a[i] if a[i]==b[i] else 0 for i in range(n)]]),15+mass)
    A=sp.Matrix.vstack(*rows);v=sp.Matrix(rhs)
    return A,v,names,allowed


def feasible(data,allowed,mass,certificate):
    n,full,L,rel,a,b,c=data
    I=sp.eye(n)
    A,v,names,allowed=conditions(data,allowed,mass)
    x=solve(A,v)
    if x is None:
        out={'erreichbar':False}
        if certificate:
            dual=solve(A.row_join(v).T,sp.Matrix([0]*n+[1]))
            assert dual is not None and (dual.T*A).is_zero_matrix and (dual.T*v)[0]==1
            out['widerspruch']={key:str(y) for key,y in zip(names,dual) if y}
        return out
    oldsource=(L+mass*I)*x
    both=[]
    for k in (11,13):
        allsource=(full[k]+mass*sp.eye(n+1))*sp.Matrix.vstack(x,sp.ones(1,1))
        assert allsource[n]==0
        load=allsource[:n,0]-oldsource
        assert all((load[i]==oldsource[i]==0) for i in range(n) if i not in allowed)
        both.append(load)
    assert both[0]==both[1]
    out={'erreichbar':True}
    if certificate:
        out['feld']={str(i):str(w) for i,w in enumerate(x) if w}
        out['vorbereitungsquelle']={str(i):str(w) for i,w in enumerate(oldsource) if w}
        out['zusatzlast']={str(i):str(w) for i,w in enumerate(both[0]) if w}
    return out


def collar_cases(data,rows,masses):
    n,_,_,rel,_,_,c=data
    reachable={1}|{v for u,v in rel if u==1}
    out={}
    for kind in ('archivkragen','minimaler_rand'):
        free=set(rows[11]['profildaten'][kind]['freie_orte'])
        assert free==set(rows[13]['profildaten'][kind]['freie_orte'])
        allowed=(set(range(n))-free)|{c}
        trial={str(t):feasible(data,allowed,t,True) for t in masses}
        singles={}
        for i in sorted(reachable-allowed):
            singles[str(i)]=feasible(data,allowed|{i},0,False)['erreichbar']
        out[kind]=dict(zulaessig=sorted(allowed&reachable),massen=trial,ein_zusatzort_masselos=singles)
    return out


def readout(data,site,mode):
    n,_,_,rel,_,_,c=data
    if isinstance(mode,dict):
        return mode[n+1,site]
    past={a for a,b in rel if b==site}
    if mode=='fest':
        return 0
    if mode=='anzahl':
        return len(past)
    def role(i):
        return 'c' if i==c else 'b' if i==c-1 else str(i)
    vertices=past|{site}
    return (tuple(sorted(map(role,vertices))),tuple(sorted((role(a),role(b)) for a,b in rel if a in vertices and b in vertices)))


def common_command(geos,mask,mass,certificate=False,mode='fest'):
    datasets=[pair[0] for key,pair in sorted(geos.items())]
    equations=[conditions(d,mask,mass) for d in datasets]
    A=sp.diag(*[e[0] for e in equations])
    b=sp.Matrix.vstack(*[e[1] for e in equations])
    names=[str(data[0]+1)+'/'+key for data,eq in zip(datasets,equations) for key in eq[2]]
    starts=[0,datasets[0][0],datasets[0][0]+datasets[1][0]]
    rows=[];rhs=[]
    for i in sorted(mask):
        representatives={}
        for k,data in enumerate(datasets):
            obs=readout(data,i,mode)
            if obs not in representatives:
                representatives[obs]=k
                continue
            ref=representatives[obs]
            n,_,L,_,weights,_,_=data
            m,_,L0,_,weights0,_,_=datasets[ref]
            j=sp.zeros(1,A.cols)
            j[0,starts[ref]:starts[ref]+m]=L0.row(i)+mass*sp.eye(m).row(i)
            j[0,starts[k]:starts[k]+n]=-(L.row(i)+mass*sp.eye(n).row(i))
            rows.append(j);rhs.append(0);names.append(f'gleich_Quelle_{ref}_{k}_{i}')
            f=sp.zeros(1,A.cols)
            f[0,starts[ref]+i]=weights0[i];f[0,starts[k]+i]=-weights[i]
            rows.append(f);rhs.append(weights0[i]-weights[i]);names.append(f'gleich_Last_{ref}_{k}_{i}')
    if rows:
        A=sp.Matrix.vstack(A,*rows)
        b=sp.Matrix.vstack(b,sp.Matrix(rhs))
    x=solve(A,b)
    if x is None:
        out={'erreichbar':False}
        if certificate:
            z=solve(A.row_join(b).T,sp.Matrix([0]*A.cols+[1]))
            assert z is not None and (z.T*A).is_zero_matrix and (z.T*b)[0]==1
            out['widerspruch']={q:str(v) for q,v in zip(names,z) if v}
        return out
    out={'erreichbar':True}
    field={};commands=[]
    sparse=lambda vec:{str(i):str(val) for i,val in enumerate(vec) if val}
    for data,start in zip(datasets,starts):
        n,full,L,rel,a,b,c=data
        phi=x[start:start+n,0]
        initial=(L+mass*sp.eye(n))*phi
        for branch in (11,13):
            y=sp.Matrix.vstack(phi,sp.ones(1,1))
            total=(full[branch]+mass*sp.eye(n+1))*y
            delta=total[:n,0]-initial
            assert total[n]==0
            assert all(initial[i]==delta[i]==0 for i in range(n) if i not in mask)
            commands.append((sparse(initial),sparse(delta)))
        field[str(n+1)]=sparse(phi)
    assert all(commands[k]==commands[k+1] for k in (0,2,4))
    for i in sorted(mask):
        seen={}
        for k,data in enumerate(datasets):
            obs=readout(data,i,mode)
            val=tuple(row.get(str(i),'0') for row in commands[2*k])
            assert obs not in seen or seen[obs]==val
            seen[obs]=val
    if certificate:
        out.update(felder=field,befehle={str(d[0]+1):dict(vorbereitungsquelle=commands[2*k][0],zusatzlast=commands[2*k][1]) for k,d in enumerate(datasets)})
    return out


def material_tests(geos,states,masses):
    mask=set(range(23))
    for state in states.values():
        positive={i for i,(lo,hi) in enumerate(state['w']) if sp.Rational(lo)>0}
        mask &= positive
    for data,rows in geos.values():
        n,_,_,rel,_,_,_=data
        mask &= {1}|{j for i,j in rel if i==1}
    by_geo={str(n):{str(t):feasible(data,mask,t,True) for t in masses} for n,(data,rows) in geos.items()}
    commands={str(t):common_command(geos,mask,t,True) for t in masses}
    out=dict(maske=sorted(mask),einzel=by_geo,gemeinsame_befehle=commands)
    for mode in ('anzahl','markierte_ordnung'):
        out[mode]={str(t):common_command(geos,mask,t,True,mode) for t in masses}
    out['lokale_klassen']={}
    for mode in ('anzahl','markierte_ordnung'):
        out['lokale_klassen'][mode]={}
        for i in sorted(mask):
            groups={}
            for n,(data,_) in sorted(geos.items()):
                groups.setdefault(readout(data,i,mode),[]).append(n)
            out['lokale_klassen'][mode][str(i)]=list(groups.values())
    if commands['0']['erreichbar']:
        reduced=mask.copy()
        path=[]
        for i in sorted(mask,reverse=True):
            ok=common_command(geos,reduced-{i},0)['erreichbar']
            if ok:
                reduced.remove(i)
            path.append(dict(ort=i,entfernbar=ok))
        out['reduktion_masselos']=dict(schritte=path,maske=sorted(reduced),
            befehl=common_command(geos,reduced,0,True),
            entfernung_je_ort={str(i):common_command(geos,reduced-{i},0,True) for i in sorted(reduced)},
            uebertrag={str(t):common_command(geos,reduced,t,True) for t in masses if t!=0})
    return out

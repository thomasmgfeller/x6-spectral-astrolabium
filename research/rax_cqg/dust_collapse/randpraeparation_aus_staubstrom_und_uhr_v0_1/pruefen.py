"""Test two dust-clock preparations against the archived finite scalar action."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from itertools import combinations
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import sympy as sp
from kragen import collar_cases,material_tests
from stromablesung import tests as current_reader_tests,transfer

ROOT = Path(__file__).resolve().parent
PLAN = json.loads((ROOT/'Pruefplan.json').read_bytes())
PARAM = list(map(Q, PLAN['massenparameter']))
GAIN = Q(PLAN['normierung_g'])
EPS = Q(1,2**26)


def dump(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n'


def unpack_zip(payload):
    return ZipFile(BytesIO(payload))


def read_sources(tmp):
    archive = next((ROOT/'quellen').glob('*.zip'))
    assert sha256(archive.read_bytes()).hexdigest() == PLAN['vorlauf_sha256']
    with ZipFile(archive) as z:
        for line in z.read('SHA256SUMS').decode().splitlines():
            h,name=line.split(maxsplit=1)
            assert sha256(z.read(name)).hexdigest() == h
        with unpack_zip(z.read('quellen/CST_DUST_Materiewirkung_Vorzeichen_Pruefpaket.zip')) as matter:
            structure=json.loads(matter.read('Ergebnisse.json'))
            with unpack_zip(matter.read('quellen/CST_DUST_Gemeinsamer_Skalarwirkungsansatz_v0_1_Pruefpaket.zip')) as kg:
                contract=json.loads(kg.read('minimal_scalar_action_v0_1/action_contract.json'))
                assert contract['parameters']['direct_dust_scalar_coupling']==0
                assert contract['field_content']['Phi'] != contract['field_content']['T']
            with unpack_zip(matter.read('quellen/CST_DUST_Signalfeld_Pruefpaket.zip')) as signal:
                with unpack_zip(signal.read('quellen/CST_DUST_Pulsversuch_Pruefpaket.zip')) as pulse:
                    with unpack_zip(pulse.read('quellen/CST_DUST_Uhrenversuch_Pruefpaket.zip')) as clock:
                        with unpack_zip(clock.read('basis/CST_DUST_Seitensignal_an_Ereignis_21_Pruefpaket.zip')) as side:
                            side.extractall(tmp)
    sys.path.insert(0,str(tmp))
    from basislauf import sources
    states=sources()
    sys.path.pop(0)
    return structure, states


def interval(values):
    return tuple(map(Q, values))


def fmt(box):
    return [str(box[0]),str(box[1])]


def dust_input(state):
    T=list(map(interval,state['y'][:3]))
    w=list(map(interval,state['w'][:3]))
    k={(i,j):Q(v) for i,j,v in state['coeff']}
    assert k[0,1] == k[1,2] == 1
    assert all(T[i][1]<T[i+1][0] for i in (0,1)) and min(w[i][0] for i in (1,2))>0
    def read(a,b,c,p,s):
        first=p*(b-a)
        second=s*(c-b)
        return first, first/(first+second)
    lo=read(T[0][1],T[1][0],T[2][1],w[1][0],w[2][1])
    hi=read(T[0][0],T[1][1],T[2][0],w[1][1],w[2][0])
    # The partial derivatives have fixed signs. Also enumerate all box corners.
    from itertools import product
    corners=[read(*row) for row in product(*T,w[1],w[2])]
    assert lo==tuple(map(min,zip(*corners))) and hi==tuple(map(max,zip(*corners)))
    a,b,c=[sum(v)/2 for v in T]
    p,s=[sum(v)/2 for v in w[1:]]
    x,h=read(a,b,c,p,s)
    assert read(a+3,b+3,c+3,p,s)==(x,h)
    assert read(2*a,2*b,2*c,3*p,3*s)==(6*x,h)
    assert read(a,b,c,2*p,s)[1]>h
    # Clock derivatives of h at the midpoint. The preparation adds -g*phi_c times these to the gradient.
    total=p*(b-a)+s*(c-b)
    h0=-p*s*(c-b)/total**2
    h2=-s*p*(b-a)/total**2
    h1=-h0-h2
    ta,tb,tc=sp.symbols('T0 T1 T2')
    symbolic=p*(tb-ta)/(p*(tb-ta)+s*(tc-tb))
    assert tuple(symbolic.diff(i).subs({ta:a,tb:b,tc:c}) for i in (ta,tb,tc))==(h0,h1,h2)
    assert h0<0<h1 and h2<0
    return dict(j01=(lo[0],hi[0]),h=(lo[1],hi[1]),alt=(1-hi[1],1-lo[1]),
                dT=tuple(map(str,(h0,h1,h2))),raw=[[str(v) for v in z] for z in T+w[1:]])


def weights(rel,n):
    k={}
    for i,j in rel:
        size=sum((i,m) in rel and (m,j) in rel for m in range(n))
        k[i,j]=(1,-9,16,-8)[size] if size<4 else 0
    return k


def laplace(k,n):
    a=sp.zeros(n)
    for (i,j),v in k.items():
        a[i,i]+=v
        a[j,j]+=v
        a[i,j]-=v
        a[j,i]-=v
    return a


def units(n,*positions):
    x=sp.zeros(n,1)
    for j in positions:
        x[j]=1
    return x


def subset_solution(A,y):
    if not A.cols:
        return [] if y==sp.zeros(y.rows,1) else None
    out=sp.linsolve((A,y))
    if not out:
        return None
    vec=next(iter(out))
    subs={s:0 for v in vec for s in v.free_symbols}
    return [v.subs(subs) for v in vec]


def old_design(data):
    n,_,old,rel,k1,k2,c=data
    F={1}|{j for i,j in rel if i==1}
    F.discard(n)
    outside=sorted(set(range(n))-F)
    shared=[i for i in range(n) if k1[i] or k2[i]]
    cand=sorted(i for i in F if i not in shared)
    base=units(n,6,11,13)+15*units(n,c)
    # On the outside rows the mass term is zero. Parameter t enters only through c.
    assert old.extract(outside,[c])==sp.zeros(len(outside),1)
    target=-(old*base).extract(outside,[0])
    for count in range(len(outside)+1):
        for places in combinations(cand,count):
            ans=subset_solution(old.extract(outside,places),target)
            if ans is not None:
                return dict(zip(places,ans))
    raise ArithmeticError('No prefix-causal compensation in the declared ansatz')


def geometry(records,n):
    rows={rec['zusatz']:rec for rec in records if rec['N']==n}
    oldn=n-1
    c=oldn-1
    rels={x:set(map(tuple,v['ordnung'])) for x,v in rows.items()}
    prefixes=[{(i,j) for i,j in rels[x] if j!=oldn} for x in (11,13)]
    assert prefixes[0]==prefixes[1]
    prefix=prefixes[0]
    for x in (11,13):
        assert sha256(json.dumps(sorted(rels[x]),separators=(',',':')).encode()).hexdigest()==rows[x]['id']
    full={x:laplace(weights(rels[x],n),n) for x in (11,13)}
    Lold=laplace(weights(prefix,oldn),oldn)
    k1,k2=[[-a[i,oldn] for i in range(oldn)] for a in (full[11],full[13])]
    assert sum(k1)==7 and sum(k2)==32
    assert {i for i,x in enumerate(k1) if k1[i]!=k2[i]}=={6,11,13}
    assert [(k1[i],k2[i]) for i in (6,11,13,c,22)]==[(-9,16),(1,0),(0,1),(1,1),(-8,-8)]
    for i in (0,1,2):
        assert (i,c) in prefix and (i,oldn) in rels[11] and (i,oldn) in rels[13]
    assert (1,22) in prefix and (2,22) not in prefix and (22,2) not in prefix
    assert (1,2) in prefix and (0,1) in prefix
    return (oldn,full,Lold,prefix,k1,k2,c),rows


def port_response(A,free,c,p):
    # Exact linear system with clamped complement. For a singular matrix record uniqueness separately.
    R=A.extract(free,free)
    src=units(len(free),free.index(c))
    try:
        from sympy.polys.matrices import DomainMatrix
        dm=DomainMatrix.from_Matrix(R).to_field()
        u=dm.lu_solve(DomainMatrix.from_Matrix(src).convert_to(dm.domain)).to_Matrix()
    except (ValueError,ZeroDivisionError,sp.matrices.exceptions.NonInvertibleMatrixError):
        solution=sp.linsolve((R,src))
        if not solution:
            return None,'inkonsistent'
        v=next(iter(solution))
        u=sp.Matrix(v)
        if any(u[free.index(i)].free_symbols for i in p):
            return None,'mehrdeutig'
    assert R*u==src
    return [Q(u[free.index(i)]) for i in p],'eindeutig'


def winner(z):
    return 11 if abs(z[0])>abs(z[1]) else 13 if abs(z[1])>abs(z[0]) else 0


def geometry_test(data,rows,extra):
    n,full,Lold,prefix,k1,k2,c=data
    inside1={1}|{j for i,j in prefix if i==1}
    inside2={2}|{j for i,j in prefix if i==2}
    outside=sorted(set(range(n))-inside1)
    support={i for i in range(n) if k1[i] or k2[i]}
    assert support<=inside1 and support-inside2=={22}
    t=sp.symbols('t',nonnegative=True)
    oldphi=units(n,6,11,13)+(15+t)*units(n,c)
    for j,val in extra.items():
        oldphi[j]+=val
    base=(Lold+t*sp.eye(n))*oldphi
    assert all(oldphi[i]==base[i]==0 for i in outside)
    U=sp.Matrix.vstack(oldphi,sp.Matrix([1]))
    diff={}
    for x,k in ((11,k1),(13,k2)):
        delta=(full[x]+t*sp.eye(n+1))*U-sp.Matrix.vstack(base,sp.zeros(1,1))
        assert delta[n].expand()==0
        diff[x]=[sp.expand(v) for v in delta[:n]]
        assert all(diff[x][i]==0 for i in outside)
        assert all(diff[x][i]==(k[i]*(oldphi[i]-1)).expand() for i in range(n))
    assert diff[11]==diff[13] and diff[11][11]==diff[11][13]==0 and diff[11][22]==8
    assert any(x!=0 for x in base)
    common=[i for i in range(n) if k1[i]==k2[i] and k1[i]]
    assert sum(k1[i] for i in common)==15
    # Equal common loads force equal receiver fields (row c); rows 11/13 and 6
    # then set three fields equal. The remaining equation fixes the common weighted sum.
    aa,bb=sp.Matrix(k1),sp.Matrix(k2)
    K1=sp.diag(*k1)-aa*aa.T/(7+t)
    K2=sp.diag(*k2)-bb*bb.T/(32+t)
    for mass in PARAM:
        assert (K1-K2).subs(t,mass).rank()==3
    tests={}
    unique={}
    for mass in PARAM:
        allowed=sorted(inside1)
        unique[str(mass)]={}
        for name,mat,cols in [("alt",Lold,allowed),("11",full[11],allowed+[n]),("13",full[13],allowed+[n])]:
            from sympy.polys.matrices import DomainMatrix
            A=(mat+mass*sp.eye(mat.rows)).extract(range(mat.rows),cols)
            unique[str(mass)][name]=len(cols)-DomainMatrix.from_Matrix(A).rank()
        cases={}
        for x,k,s in [(11,k1,7),(13,k2,32)]:
            # At birth c is a terminal in the common prefix.
            assert Lold[c,c]==20
            phi=units(n,c)/(20+mass)
            rvalue=sum(i*j for i,j in zip(k,phi))/(s+mass)
            y=sp.Matrix.vstack(phi,sp.Matrix([rvalue]))
            residual=(full[x]+mass*sp.eye(n+1))*y-sp.Matrix.vstack((Lold+mass*sp.eye(n))*phi,sp.zeros(1,1))
            assert residual[n]==0
            forces=tuple(Q(residual[i]) for i in [11,13])
            assert forces[(0 if x==11 else 1)]==-Q(1)/((20+mass)*(s+mass))
            assert forces[(1 if x==11 else 0)]==0
            release={}
            profiles={'vier_orte':sorted([11,13,c,n])}
            profiles.update({name:rows[x]['profildaten'][name]['freie_orte'] for name in ['archivkragen','minimaler_rand']})
            for name,free in profiles.items():
                vals,status=port_response(full[x]+mass*sp.eye(n+1),free,c,[11,13])
                release[name]=dict(status=status,antwort=list(map(str,vals)) if vals else None,
                                   auslese=winner(vals) if vals is not None else None)
            cases[str(x)]=dict(last_je_quelle=list(map(str,forces)),freie_orte=release)
        tests[str(mass)]=cases
    on=lambda vec:{str(i):str(sp.expand(v)) for i,v in enumerate(vec) if sp.expand(v)!=0}
    return dict(altorte=n,c=c,ausserhalb_zukunft_1=outside,aktive_orte_ausserhalb_zukunft_2=[22],
                gemeinsame_lastmatrix_rangdifferenz=3,freie_nullrichtungen=unique,profil_pro_U=on(oldphi),
                vorbereitungsquelle_pro_U=on(base),zusatzlast_pro_U=on(diff[11]),tests=tests)


def coverage(raw,geos,order):
    table=[]
    for case in sorted(order['pruefungen'],key=lambda k:(k['name'],k['extra'])):
        name,x,n=case['name'],case['extra'],case['N']
        inputs=raw[name]
        jlo,jhi=[GAIN*v for v in inputs['h']]
        for mass in PARAM:
            control=geos[str(n)]['tests'][str(mass)][str(x)]
            v=list(map(Q,control['last_je_quelle']))
            width=(abs(v[0])-abs(v[1])) if x==11 else (abs(v[1])-abs(v[0]))
            assert width>0 and winner(v)==winner([-a for a in v])==x
            assert winner([0*a for a in v])==0
            free={}
            for nm,entry in control['freie_orte'].items():
                z=entry['antwort']
                if z is None:
                    free[nm]=dict(richtig=False,garantiert=False)
                else:
                    a,b=map(Q,z)
                    gap=abs(a)-abs(b) if x==11 else abs(b)-abs(a)
                    free[nm]=dict(richtig=entry['auslese']==x,garantiert=gap*jlo>2*EPS)
            table.append(dict(name=name,anschluss=x,N=n,t=str(mass),
                 aktive_last_abs=fmt((jlo*width,jhi*width)),paar_richtig=True,
                 paar_garantiert=jlo*width>2*EPS,freie_orte=free))
    return table


def run():
    assert sha256((ROOT/'Pruefplan.json').read_bytes()).hexdigest()==(ROOT/'PLAN.sha256').read_text().split()[0]
    assert sha256((ROOT/"Kragenplan.json").read_bytes()).hexdigest()==(ROOT/"KRAGENPLAN.sha256").read_text().split()[0]
    assert sha256((ROOT/"Materieplan.json").read_bytes()).hexdigest()==(ROOT/"MATERIEPLAN.sha256").read_text().split()[0]
    assert sha256((ROOT/"Ortsplan.json").read_bytes()).hexdigest()==(ROOT/"ORTSPLAN.sha256").read_text().split()[0]
    assert sha256((ROOT/"Stromleseplan.json").read_bytes()).hexdigest()==(ROOT/"STROMLESEPLAN.sha256").read_text().split()[0]
    assert sha256((ROOT/"Transferplan.json").read_bytes()).hexdigest()==(ROOT/"TRANSFERPLAN.sha256").read_text().split()[0]
    with TemporaryDirectory() as td:
        order,states=read_sources(Path(td))
    raw={k:dust_input(s) for k,s in states.items()}
    all_geometry={n:geometry(order['ordnungen'],n) for n in [26,28,29]}
    extra=old_design(all_geometry[26][0])
    geos={str(n):geometry_test(data,rows,extra) for n,(data,rows) in all_geometry.items()}
    # Cross-check that the preparation records really reproduce the old part of both archived orders.
    for row in order['pruefungen']:
        n=row['N']
        prefix=all_geometry[n][0][3]
        state=states[row['name']]
        orig_size=len(state['y'])
        assert {(a,b) for a,b in prefix if max(a,b)<orig_size}==set(map(tuple,state['order']))
    collars={str(n):collar_cases(data,rows,PARAM) for n,(data,rows) in all_geometry.items()}
    material=material_tests(all_geometry,states,PARAM)
    eps=list(map(Q,json.loads((ROOT/"Stromleseplan.json").read_bytes())["aufloesungen"]))
    readers=current_reader_tests(all_geometry,states,material,eps,PARAM)
    held=transfer(all_geometry,states,material,PARAM,Q(1,1024),{k:8*GAIN*sum(s["j01"])/2 for k,s in raw.items()})
    raw_table=coverage(raw,geos,order)
    assert len(raw_table)==140
    counts={}; cond={}
    for t in PARAM:
        subset=[v for v in raw_table if v['t']==str(t)]
        cond[str(t)]=sum(v['paar_garantiert'] for v in subset)
        for name in subset[0]['freie_orte']:
            local=[v['freie_orte'][name] for v in subset]
            counts.setdefault(name,{})[str(t)]={'richtig':sum(i['richtig'] for i in local),'fehlerfest':sum(i['garantiert'] for i in local)}
    raw_out={k:{a:fmt(v) if a in ('j01','h','alt') else v for a,v in state.items()} for k,state in raw.items()}
    return dict(fruehe_daten=raw_out,kompensation={str(i):str(v) for i,v in extra.items()},
               ordnungen=geos,kragentest=collars,materietest=material,lokaler_stromleser=readers,transfer=held,proben=raw_table,garantierte_kraftpaare=cond,freie_betragsauslese=counts,
               P3='HOLD',pilotradien='8 × NOT_RUN',pruefpunkte='60 × NOT_RUN')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Python ohne -O starten.')
    pa=argparse.ArgumentParser(description=__doc__)
    pa.add_argument('--erzeugen',action='store_true')
    opt=pa.parse_args()
    out=dump(run())
    target=ROOT/'Randregister.json'
    if opt.erzeugen:
        target.write_text(out,encoding='utf-8')
    elif target.read_bytes()!=out.encode():
        raise SystemExit('Das berechnete Register weicht vom Archiv ab.')
    print('PASS – zehn Präparationen, sechs Endordnungen, sieben Parameter. Randregister vollständig berechnet.')

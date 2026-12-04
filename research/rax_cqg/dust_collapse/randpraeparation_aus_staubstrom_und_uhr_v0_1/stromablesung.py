"""Conservative local discrimination using certified old clock/weight boxes only."""
from fractions import Fraction as Q
from itertools import combinations,product
from kragen import common_command,solve


def enclosure(num,den):
    assert den[0]>0
    values=[x/y for x,y in product(num,den)]
    return min(values),max(values)


def clockdiff(T,a,b):
    return T[b][0]-T[a][1],T[b][1]-T[a][0]


def features(st,i):
    old=set(map(tuple,st['order']))
    coeff={(a,b):Q(v) for a,b,v in st['coeff']}
    V={i}|{a for a,b in old if b==i}
    assert {0,1}<=V
    T=[tuple(map(Q,b)) for b in st['y']]
    w=[tuple(map(Q,b)) for b in st['w']]
    ref=clockdiff(T,0,1)
    z={}
    for b in sorted(V):
        z['T'+str(b)]=enclosure(clockdiff(T,0,b),ref) if b>1 else (Q(b),Q(b))
        z['w'+str(b)]=enclosure(w[b],w[1]) if b!=1 else (Q(1),Q(1))
    for a,b in sorted(old):
        if {a,b}<=V:
            dt=(Q(1),Q(1)) if (a,b)==(0,1) else enclosure(clockdiff(T,a,b),ref)
            edge=[coeff.get((a,b),0)*v*u for v,u in product(dt,z['w'+str(b)])]
            z[f'j{a}_{b}']=min(edge),max(edge)
    return z


def distance(a,b):
    assert a.keys()==b.keys()
    return max((max(Q(0),a[k][0]-b[k][1],b[k][0]-a[k][1]),k) for k in a)


def tests(geos,states,material,epsilons,masses):
    labels={name:len(st['y'])+3 for name,st in states.items()}
    groups=sorted(geos)
    tests_by_site={}
    for i in material['maske']:
        observations={name:features(v,i) for name,v in states.items()}
        tests_by_site[i]={}
        for n,m in combinations(groups,2):
            edges=[(*distance(obs1,obs2),name,other)
                   for name,obs1 in observations.items() if labels[name]==n
                   for other,obs2 in observations.items() if labels[other]==m]
            d,k,n1,n2=min(edges)
            tests_by_site[i][n,m]=(d,k,n1,n2)
    mask=set(material['maske'])
    partitions={};evaluations={};spec={}
    for e in epsilons:
        reader={}
        for i,by_type in tests_by_site.items():
            eq={n:{n} for n in groups}
            for (n,m),(d,*_) in by_type.items():
                if d<=2*e:
                    merged=eq[n]|eq[m]
                    for z in merged:
                        eq[z]=merged
            for n in groups:
                reader[n,i]=min(eq[n])
        key=tuple(reader[n,i] for i in sorted(mask) for n in groups)
        if key not in partitions:
            number=str(len(partitions)+1)
            partitions[key]=number
            same=all(len({reader[n,i] for n in groups})==1 for i in mask)
            outcomes=material['gemeinsame_befehle'] if same else {
                str(t):common_command(geos,mask,t,True,reader) for t in masses}
            evaluations[number]=dict(klassen={str(i):[reader[n,i] for n in groups] for i in sorted(mask)},
                                     steuerung=outcomes)
        spec[str(e)]=partitions[key]
    detail={str(i):{f'{a}/{b}':dict(schlechtester_abstand=str(d),beispielmerkmal=k,paar=[n,m])
                    for (a,b),(d,k,n,m) in s.items()} for i,s in tests_by_site.items()}
    return dict(aufloesung=spec,partitionen=evaluations,merkmalsvergleich=detail)


def transfer(geos,states,material,masses,error,source_amplitudes):
    import sympy as sp
    mask=material['maske']
    labels={name:len(st['y'])+3 for name,st in states.items()}
    seen={i:{k:features(st,i) for k,st in states.items()} for i in mask}
    out={}
    # Returns a command from local numerical observations and calibration data only.
    def read(example,templates):
        def metric(box):
            return max(max(Q(0),a-example[k],example[k]-b) for k,(a,b) in box.items())
        return min((metric(box),j,cmd) for j,(box,cmd) in enumerate(templates))[2]
    for training in ('20','21'):
        train={k for k in states if k.startswith('N23_') or k.endswith('_'+training)}
        held=sorted(set(states)-train)
        assert len(train)==6 and len(held)==4
        fit=tests(geos,{k:v for k,v in states.items() if k in train},material,[error],masses)
        table=fit['partitionen'][fit['aufloesung'][str(error)]]['steuerung']
        trials={}
        for name in held:
            n=labels[name]
            d=geos[n][0]
            per_mass={}
            for mass in masses:
                model=table[str(mass)]
                if not model['erreichbar']:
                    per_mass[str(mass)]={'status':'keine_Eichung'};continue
                cmds=model['befehle']
                def cmd(geo,i):
                    return tuple(Q(cmds[str(geo)][tag].get(str(i),'0')) for tag in ('vorbereitungsquelle','zusatzlast'))
                wrong=[];uncertain=[];gaps={};selected={}
                for i in mask:
                    obs=seen[i][name];centre={k:(lo+hi)/2 for k,(lo,hi) in obs.items()}
                    want=cmd(n,i)
                    templates=[(seen[i][k],cmd(labels[k],i)) for k in sorted(train)]
                    selected[i]=read(centre,templates)
                    if selected[i]!=want:
                        wrong.append(i)
                    upper=[];lower=[]
                    for box,val in templates:
                        if val==want:
                            upper.append(max(max(Q(0),box[k][0]-a+error,b+error-box[k][1]) for k,(a,b) in obs.items()))
                        else:
                            lower.append(max(Q(0),distance(obs,box)[0]-error))
                    if lower:
                        margin=min(lower)-min(upper)
                        gaps[str(i)]=str(margin)
                        if margin<=0:
                            uncertain.append(i)
                # Use the commands selected from the raw local box centres and check the witness on each complete order.
                if not wrong:
                    old,full,L,_,_,_,c=d
                    phi=sp.Matrix([Q(model['felder'][str(n)].get(str(j),'0')) for j in range(old)])
                    initial=sp.Matrix([selected.get(i,(0,0))[0] for i in range(old)])
                    add=sp.Matrix([selected.get(i,(0,0))[1] for i in range(old)])
                    amp=source_amplitudes[name]
                    for sign in (1,-1,0):
                        U=sign*amp
                        assert (L+mass*sp.eye(old))*(U*phi)==U*initial
                        for x in (11,13):
                            assert (full[x]+mass*sp.eye(old+1))*(U*sp.Matrix.vstack(phi,sp.ones(1,1)))==U*sp.Matrix.vstack(initial+add,sp.zeros(1,1))
                # Allow a different feasible witness with the very same target: comparing command vectors alone would miss one.
                old,full,L,rel,k11,k13,c=d
                future=sorted({1}|{j for i,j in rel if i==1})
                init=sp.Matrix([selected.get(i,(0,0))[0] for i in range(old)])
                add=sp.Matrix([selected.get(i,(0,0))[1] for i in range(old)])
                core=L+mass*sp.eye(old)
                free=solve(core.extract(range(old),future),init)
                phys={}
                if free is None:
                    phys={'status':'Vorbereitung_unvereinbar','beide':False}
                else:
                    q=sp.zeros(old,1)
                    for i,v in zip(future,free): q[i]=v
                    assert core*q==init
                    checks=[]
                    for branch,k in [(11,k11),(13,k13)]:
                        u=sum(v*f for v,f in zip(k,q))/(mass+sum(k))
                        rhs=(full[branch]+mass*sp.eye(old+1))*sp.Matrix.vstack(q,sp.Matrix([u]))
                        needed=rhs[:old,0]-init
                        assert rhs[old]==0
                        checks.append(u==1 and needed==add)
                        phys[str(branch)]=dict(empfang=str(u),last_passt=needed==add)
                    phys.update(status='Vorbereitung_moeglich',beide=all(checks))
                assert wrong or phys['beide']
                assert set(wrong)<=set(uncertain)
                per_mass[str(mass)]=dict(status='geprueft',nominal_falsche_orte=wrong,ohne_garantie=uncertain,
                    nominale_feldgleichung=phys,garantierte_mindestabstaende=gaps)
            trials[name]=per_mass
        out[training]=dict(eichung=sorted(train),tests=trials)
    return out

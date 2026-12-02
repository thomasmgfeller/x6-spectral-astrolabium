"""Release the terminal condition at b and test one strictly later terminal event."""
from system_n25 import I,F,A,B,COLLAR,inputs,extended,kernel,first_times,intersection,sqrt_box
from zeugnisse import density_combination

C=25


def old_ideals(graph):
    past={i:{j for j,k in graph if k==i} for i in range(23)}
    ideals=[frozenset()]
    for j in sorted(past,key=lambda k:len(past[k])):
        ideals += [p|{j} for p in ideals if past[j]<=p]
    assert len(ideals)==len(set(ideals))==434
    return ideals


def first_clock(side,case,n22,n23,edges):
    row=n23['Randpraeparationen'][side]['Zwei_Links_Parameterrechteck']
    delta=F(1,1024)
    y=[I(F(lo)-delta,F(hi)+delta) for lo,hi in row['rohe_Uhren']]
    for i in COLLAR:
        y[i]=intersection(y[i],I(*n22[side]['clock_box'][i]))
    # This step uses D_a and old order only. No endpoint condition at b.
    outer=first_times(y,edges,case['P'])
    assert len(outer)==1
    refined=first_times(y,edges,case['P'],outer[0].mid())
    assert len(refined)==1
    t=intersection(outer[0],refined[0])
    assert t is not None
    return y+[t]


def stationary_time(pairs,y):
    K=sum((k for i,k in pairs),I()); M=sum((k*y[i] for i,k in pairs),I())
    return K,M


def downstream():
    g,n22,n23,cases=inputs()
    ideals=old_ideals(g);out={}
    for side,items in cases.items():
        rows=[]
        for case in items:
            graph=extended(g,case)
            edges=kernel(graph,F(1,10**7))
            y=first_clock(side,case,n22,n23,edges)
            K,M=stationary_time([(i,k) for (i,j),k in edges.items() if j==B],y)
            assert K.l==K.h==(6 if side=='heavy' else 10)
            s0=M/K
            factors={B:1} if side=='heavy' else {B:1,19:-4,21:-F(9,5)}
            defect=density_combination(y+[s0],edges,factors)
            allowed=[r for r in ideals if set(case['Q'])<=r]
            record=dict(U=case['U'],K=str(K.l),Defekt=defect.data(),Alte_Ideale=len(allowed))
            if side=='light':
                assert defect.l>F(3793,100000)
                record.update(Urteil='ALLE_REIN_ZUKUENFTIGEN_FORTSETZUNGEN_AUSGESCHLOSSEN')
            else:
                assert defect.h<0
                jump=sqrt_box(-defect/K)
                flux=K*jump
                record.update(Abstand_Uhr_b_vom_Stationaerwert=jump.data(),Betrag_Ausgangsstrom_pro_Gewicht=flux.data())
                # c is the only direct successor: strictly positive flux permits the + root only.
                s=s0+jump
                values=y+[s]
                checks=[]
                for r in allowed:
                    past=set(r)|{A,B}
                    newgraph=graph|{(i,C) for i in past}
                    new=kernel(newgraph,F(1,10**7))
                    assert all(new[k].data()==v.data() for k,v in edges.items())
                    assert new[B,C].l==new[B,C].h==1
                    terms=[(i,k) for (i,j),k in new.items() if j==C]
                    kc,mc=stationary_time(terms,values)
                    if kc.l==kc.h==0:
                        reason='Erstes_Moment' if (mc.l>0 or mc.h<0) else 'OFFEN'
                        bounds=mc
                    else:
                        t=mc/kc
                        if t.h<=max(values[i].l for i in past):
                            reason,bounds='Uhrordnung',t
                        else:
                            bounds=density_combination(values+[t],new,{C:1},terminal=C)
                            reason='Dichte' if bounds.l>0 or bounds.h<0 else 'OFFEN'
                    checks.append(dict(R=sorted(r),Zeuge=reason,Intervall=bounds.data()))
                record['Ein_Nachfolger']=checks
            rows.append(record)
        out[side]=rows
    return out

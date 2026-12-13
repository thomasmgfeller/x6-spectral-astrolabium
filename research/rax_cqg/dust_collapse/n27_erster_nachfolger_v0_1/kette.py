"""Linear necessary conditions on the mixed three-event chain, with exact dual witnesses."""
from itertools import product
from dichteprobe import probe
from system_n25 import A, B, F, I

def constant(row, y):
    # All clocks are measured relative to b. The b-b difference is identically zero.
    other = [(i,k) for i,k in row.items() if i<B]
    origin = y[B].mid()
    return (sum(k for i,k in other)*(y[B]-origin)
            - sum((k*(y[i]-origin) for i,k in other), I()))

def inequalities(ideals, rows, y):
    # Rows are represented as coefficient vector . (a,x,v) >= lower bound.
    # a=e-b, x=c-e, v=d-c. Weak inequalities enclose strict causal order.
    result = [((1,0,0),0), ((0,1,0),0), ((0,0,1),0)]
    for ideal,coeff in zip(ideals,[(1,0,0),(1,1,0),(1,1,1)],strict=True):
        lower = max(y[i].l-y[B].h for i in set(ideal)|{A})
        result.append((coeff,lower))
    c,d = rows
    h = constant(c,y)
    k = sum(v for i,v in c.items() if i<=B)
    result.extend([((k,k+1,0),-h.h), ((-k,-k-F(8,9),0),h.l)])
    h = constant(d,y)
    k = sum(v for i,v in d.items() if i<=B)
    v = (k,k-9,k-8)
    result.extend([(v,-h.h),(tuple(-a for a in v),h.l)])
    return [(tuple(map(F,v)),F(b)) for v,b in result]

def eliminate(rows):
    n=len(rows)
    current=[(a,b,tuple(F(i==j) for i in range(n))) for j,(a,b) in enumerate(rows)]
    for _ in range(3):
        pos=[r for r in current if r[0][0]>0]
        neg=[r for r in current if r[0][0]<0]
        candidates=[(a[1:],b,w) for a,b,w in current if a[0]==0]
        for (a,b,w),(p,q,t) in product(pos,neg):
            left,right=-p[0],a[0]
            candidates.append((tuple(left*i+right*j for i,j in zip(a[1:],p[1:])),left*b+right*q,
                               tuple(left*i+right*j for i,j in zip(w,t))))
        tight={}
        for a,b,w in candidates:
            scale=next((abs(i) for i in a if i),None)
            if scale is None:
                if b>0:
                    assert all(i>=0 for i in w)
                    assert all(sum(t*row[0][j] for t,row in zip(w,rows))==0 for j in range(3))
                    assert sum(t*row[1] for t,row in zip(w,rows))==b
                    return dict(Multiplikatoren=[str(t) for t in w], Widerspruch=str(b))
                continue
            key=tuple(t/scale for t in a)
            if key not in tight or b/scale>tight[key][1]:
                tight[key]=(key,b/scale,tuple(t/scale for t in w))
        current=list(tight.values())
        if not current:
            break
    return None

def chain_test(graph, ideals, y, row_builder):
    e,c,d=25,26,27
    candidates=[]
    c_cache={}
    for ie,ic,id_ in product(range(len(ideals)),repeat=3):
        re,rc,rd=(ideals[i] for i in (ie,ic,id_))
        if not re<=rc<=rd:
            continue
        rel = graph | {(i,j) for j,r in ((e,re),(c,rc),(d,rd)) for i in set(r)|{A,B}}
        rel |= {(e,c),(e,d),(c,d)}
        if (ie,ic) not in c_cache:
            c_cache[ie,ic]=row_builder(rel,c)
        c_row=c_cache[ie,ic]
        d_row=row_builder(rel,d)
        assert (c_row[B],c_row[e],d_row[B],d_row[e],d_row[c])==(-9,1,16,-9,1)
        constraints=inequalities((re,rc,rd),(c_row,d_row),y)
        proof=eliminate(constraints)
        item=dict(Ideale=[ie,ic,id_],Status_Uhrtest="OFFEN" if proof is None else "AUSGESCHLOSSEN")
        if proof is not None:
            item["Uhrzeuge"]=proof
        elif (A,18) not in graph:
            item["Dichteprobe"]=probe(constraints,c_row,d_row,y)
        if (A,18) in graph:
            item["Gesamtstatus"]="AUSGESCHLOSSEN"
            item["Grund"]="Alte_Dichte_18"
        elif proof is not None:
            item["Gesamtstatus"]="AUSGESCHLOSSEN"
            item["Grund"]="Lineare_Uhrpruefung"
        else:
            item["Gesamtstatus"]=item["Dichteprobe"]["Status"]
            item["Grund"]="Polynompruefung" if item["Gesamtstatus"]=="AUSGESCHLOSSEN" else "Kein_Zertifikat"
        candidates.append(item)
    assert len(candidates)==300
    return candidates

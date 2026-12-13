"""Projektionsmatrix und exakter Nachweis für die positive, austauschbare Archivklasse."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import json


def matrix(vier,*,mit_geometrie=False):
    # Die auf ihrem archivierten SHA geprüfte Trägerenumeration wird wiederverwendet.
    import sys
    sys.path.insert(0,str(vier))
    import extension as ex
    d,res,w,cat=ex.load_inputs()
    reps,codes,parents,targets=ex.marked_three(d,res,w)
    columns=ex.build_columns(reps,codes,cat)
    prior=json.loads((vier/'result.json').read_bytes())['witnesses']['0']['local_conditional_weights']
    pids=sorted(parents)
    ends=sorted(map(int,prior))
    basis={k:i for i,k in enumerate(pids)}
    local={k:i+len(pids) for i,k in enumerate(ends)}
    cols=[]
    for c in columns:
        col=Counter()
        for s in c:
            end,orbit=reps[s]
            for raw in orbit:
                n=6//len(orbit)
                col[basis[raw & ex.MASK]]+=n
                if raw & ex.MASK==1564:
                    col[local[end]]+=n
        assert sum(col.get(i,0) for i in range(len(basis)))==24
        cols.append(col)
    def rhs(a):
        tar={int(k):F(v) for k,v in prior.items()}
        tar[1790],tar[5374]=a/9,(1-a)/9
        return [24*parents[p] for p in pids]+[24*parents[1564]*tar[k] for k in ends]
    assert (len(cols),len(parents),len(ends))==(928,72,10)
    if mit_geometrie:return list(columns),cols,rhs,(columns,parents,reps,by_raw(reps))
    return list(columns),cols,rhs


def by_raw(reps):
    return {q:end for end,orbit in reps.values() for q in orbit}


def direkt(geo,weights,local_expected):
    columns,parents,reps,raw_end=geo
    marg=Counter();first=Counter();joint=Counter();terminal=Counter()
    for key,weight in weights.items():
        _,code=columns[key]
        edges=[divmod(i,7) for i in range(49) if code>>i&1]
        for rest in permutations(range(3,7)):
            ids=(0,1,2,*rest)
            es=[(ids[i],ids[j]) for i,j in edges]
            parent=sum(1<<(6*i+j) for i,j in es if i<5 and j<5)
            midd=sum(1<<(6*i+j) for i,j in es if i<6 and j<6)
            fin=sum(1<<(7*i+j) for i,j in es)
            share=weight/24
            marg[parent]+=share
            if parent==1564:
                first[midd]+=share
                joint[midd,fin]+=share
                terminal[fin]+=share
    assert marg==parents
    local=Counter()
    for midd,val in first.items():local[raw_end[midd]]+=val/marg[1564]
    assert all(local[k]==v for k,v in local_expected.items()) and sum(local.values())==1
    # Direkt auf N15 und über Disintegration an der N14-Schnittordnung.
    reconstructed=Counter()
    for (mid,fin),v in joint.items():reconstructed[fin]+=(first[mid]/marg[1564])*(v/first[mid])
    assert reconstructed=={fin:v/marg[1564] for fin,v in terminal.items()}
    return len(first),len(terminal)



def pruefe(vier,zertifikat):
    keys,cols,rhs,geo=matrix(vier,mit_geometrie=True)
    ans={}
    for a in (0,1):
        weights={tuple(map(int,k.split(','))):F(v) for k,v in zertifikat[str(a)].items()}
        assert all(w>0 for w in weights.values()) and set(weights)<=set(keys) and sum(weights.values())==1
        target=rhs(F(a));have=[F(0)]*len(target)
        for key,col in zip(keys,cols,strict=True):
            if key in weights:
                for i,n in col.items():have[i]+=n*weights[key]
        assert have==target
        prior=json.loads((vier/'result.json').read_bytes())['witnesses']['0']['local_conditional_weights']
        local={int(k):F(v) for k,v in prior.items()}
        local[1790],local[5374]=F(a,9),F(1-a,9)
        nm,nf=direkt(geo,weights,local)
        ans[str(a)]={'positive_Spalten':len(weights),'gepruefte_Gleichungen':len(target),
                     'markierte_N14_nach_1564':nm,'markierte_N15_nach_1564':nf}
    return ans

"""Exact subset enumeration using shared integer row-echelon prefixes."""
from functools import reduce
from itertools import combinations
from math import gcd, lcm


def primitive(row):
    c=reduce(gcd,row,0)
    return tuple(v//c for v in row) if c else tuple(row)


def as_integers(row):
    scalar=lcm(*(int(q.q) for q in row))
    return primitive([int(q*scalar) for q in row])


def insert(basis,row):
    # Last column is the inhomogeneous right hand side.
    for i,pivot in enumerate(basis):
        x=row[i]
        if not x:continue
        if pivot is None:
            basis[i]=row
            return True
        v=pivot[i]
        factor=gcd(v,x)
        row=primitive([a*(v//factor)-b*(x//factor) for a,b in zip(row,pivot,strict=True)])
    return row[-1]==0


def cover(rows,base):
    basis=base.copy()
    for row in rows:
        if not insert(basis,row):return None
    return basis


def feasible_sets(model,sites,number,only_sources=False):
    matrix={i:[as_integers(r) for ch in ((0,) if only_sources else (0,1)) for r in model.rows[i,ch]] for i in sites}
    always=[as_integers(r) for i in sites for r in model.rows[i,1]] if only_sources else []
    first=cover(always,[None]*model.cols)
    if first is None:return []
    solutions=[]
    def visit(index,remaining,opened,basis):
        if remaining==len(sites)-index:
            solutions.append(tuple(opened)+tuple(sites[index:]))
            return
        extended=cover(matrix[sites[index]],basis)
        if extended is not None:visit(index+1,remaining,opened,extended)
        if remaining:visit(index+1,remaining-1,opened+[sites[index]],basis)
    visit(0,number,[],first)
    return sorted(solutions)


def minimum(models,sites,masses,only_sources=False):
    tables={}
    for count in range(len(sites)+1):
        candidates=feasible_sets(models[masses[0]],sites,count,only_sources)
        passed={str(masses[0]):len(candidates)}
        if candidates:
            for t in masses[1:]:
                m=models[t]
                candidates=[s for s in candidates if m.possible(frozenset(s),frozenset() if only_sources else frozenset(s))]
                passed[str(t)]=len(candidates)
                if not candidates:break
        tables[str(count)]=passed
        if candidates:
            picked=frozenset(candidates[0])
            return dict(minimum=count,beispiel=sorted(picked),alle_minimalen=[list(s) for s in candidates],
                        kumulativ_nach_parameter=tables,
                        loesungen={str(t):models[t].evidence(picked, frozenset() if only_sources else picked) for t in masses})
    raise RuntimeError('Auch die volle Maske steuert den Zielwert nicht')

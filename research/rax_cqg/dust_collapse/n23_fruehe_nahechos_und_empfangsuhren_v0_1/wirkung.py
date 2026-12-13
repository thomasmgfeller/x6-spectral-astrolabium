"""Stationäre Zusatzzeilen bei vollständig festgehaltenen alten Lösungen."""
from fractions import Fraction as F
from lichtordnung import coeff, layers
from nahecho import down


def margin(q):
    assert q.l*q.h>0
    return min(abs(q.l),abs(q.h))


def terminal(old,y,g):
    """Jede mögliche Vergangenheit eines neuen maximalen Ereignisses, ohne Vorwahl der Uhr."""
    pred=[sum(1<<a for a,b in old if b==j) for j in range(23)]
    ideals=[0]
    for j in sorted(range(23),key=lambda i:pred[i].bit_count()):
        ideals += [m | (1<<j) for m in ideals if m & pred[j]==pred[j]]
    assert len(ideals)==len(set(ideals))==434
    nonzero_a=[];zero_a=[];empty=[]
    for m in ideals:
        edge={i:(1,-9,16,-8,0)[min(4,sum((m>>j)&1 for a,j in old if a==i))]
              for i in range(23) if (m>>i)&1}
        A=sum(edge.values())
        B=sum((k*y[i] for i,k in edge.items()),g.I())
        C=19+sum((k*g.square(y[i]) for i,k in edge.items()),g.I())
        if A:
            nonzero_a.append(margin(C-g.square(B)/A))
        elif m:
            zero_a.append(margin(B))
        else:
            assert C.l==C.h==19
            empty.append(m)
    assert (len(nonzero_a),len(zero_a),empty)==(418,15,[0])
    return {'Vergangenheiten':len(ideals),'A_ungleich_null':len(nonzero_a),
            'Betrag_von_C_minus_B2_durch_A_mindestens':str(down(min(nonzero_a))),
            'A_null_B_ungleich_null':len(zero_a),'B_Betrag_mindestens':str(down(min(zero_a))),
            'leere_Vergangenheit_D':19,'zulaessige_positive_Empfaenger':0}


def future_extension(old,rel,n):
    assert not any(i>=23 and j<23 for i,j in rel)
    original=layers(old,23)
    new=layers(rel,n)
    assert all(new[e]==v for e,v in original.items())
    return coeff(new)


def inserted_D(t,y,k,g):
    raw=y+[y[3]+u*(y[7]-y[3]) for u in t[23:]]
    values=[19+sum((v*g.square(raw[j]-raw[i]) for (i,b),v in k.items() if b==j),g.I())
            for j in range(23,len(t))]
    return [str(down(margin(q))) for q in values]


def forced_zero(k,n,free):
    """Vorzeichenreduktion für nichtnegative Gewichte bei beliebigen streng geordneten Uhren."""
    remaining=set(range(23,n));steps=[]
    while remaining:
        witnesses=[]
        for i in sorted(set(free)|(set(range(23,n))-remaining)):
            terms=[(j,k[i,j]) for j in sorted(remaining) if (i,j) in k]
            if terms and len({v>0 for j,v in terms})==1:
                witnesses.append((i,terms))
        if not witnesses:
            break
        steps.append(witnesses)
        remaining.difference_update(j for i,terms in witnesses for j,v in terms)
    return {'Schritte':steps,'unentschieden':sorted(remaining)}

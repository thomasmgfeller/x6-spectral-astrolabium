"""Exploratory dilution test and exhaustive sensitivity to all six code assignments."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
import sys
import sympy as sp
from ankopplung_pruefen import ROOT, CODES, SIZES, COEFF, Q, mixed, inputs, sizes, scalar_geometry, verify_manifest
import gzip
import json


def half_with_separate_intervals(p, rel, n):
    def coeff(j):
        return sum(v*comb(j,s) for s,v in enumerate(COEFF) if s<=j)

    def old_expectation(rel, n):
        return Q(n,2)-sum(Q(coeff(h),4*2**h) for h in sizes(rel,n).values())

    total = Q()
    # Enumerate all 64 prefix subsets. Condition on this subset and integrate
    # only over retained old interior elements, independently at probability 1/2.
    old_past = Counter(sum(b==j for a,b in rel) for j in range(n))
    for mask in range(64):
        subset = [a for a in range(6) if mask>>a & 1]
        induced = {(a,b) for a,b in p if a in subset and b in subset}
        total += len(subset) - sum(COEFF[h] for h in sizes(induced,6).values() if h<4)
        for a in subset:
            left = sum((a,b) in p for b in subset)
            for right,multiplicity in old_past.items():
                weight=sum(v*comb(right,s-left) for s,v in enumerate(COEFF) if 0<=s-left<=right)
                total -= multiplicity*Q(weight,2**(right+1))
    return total/64+old_expectation(rel,n)


def thin(reg,motifs,orders):
    x=sp.symbols("x")
    hists=reg['geometrie']['histogramme']
    maxh=max(int(i) for hist in hists.values() for i in hist)
    kernels=[sp.Poly(sum(COEFF[j]*comb(h,j)*x**j*(1-x)**(h-j) for j in range(min(3,h)+1)),x)
             for h in range(maxh+1)]
    polynomials={}
    half={}
    for k,n in product(CODES,SIZES):
        hist=hists[f"{k}/N{n}"]
        p=sp.Poly((n+6)*x,x)-sp.Poly(x*x,x)*sum(count*kernels[int(j)] for j,count in hist.items())
        assert p.eval(0)==0 and p.eval(1)==reg['geometrie']['B'][k-1][SIZES.index(n)]
        half[k,n]=p.eval(sp.Rational(1,2))
        assert half[k,n]==half_with_separate_intervals(motifs[k],orders[n],n)
        polynomials[k,n]=p
    effects=[dict(ideale=[k,l],ordnungen=[m,n],polynom=str(sp.factor(d.as_expr())),
                  bei_halb=str(d.eval(sp.Rational(1,2)))) for k,l,m,n,d in mixed(polynomials)]
    half_table = [[str(half[k,n]) for n in SIZES] for k in CODES]
    return dict(bei_halb=half_table,kontraste=effects,
                erwartungswerte={f"{k}/N{n}":list(map(int,p.all_coeffs()))
                                for (k,n),p in polynomials.items()})


def run():
    verify_manifest(ROOT,'ZUSATZPLAN.sha256')
    reg=json.loads(gzip.decompress((ROOT/'Pruefregister.json.gz').read_bytes()))
    with inputs() as (motifs,(geos,_,solver,sites,ts,_,old,_)):
        from steuerung import LocalControl
        from registerorte import FastControl
        from mindestzahl import minimum
        orders={n:{(a,b) for a,b in geos[n+3][0][3] if max(a,b)<n} for n in SIZES}
        result=dict(ausduennung=thin(reg,motifs,orders),zuordnungen={})
        print("Ausdünnung bei 1/2",result['ausduennung']['bei_halb'],flush=True)
        sites=sorted(sites)
        enlarged={(k,n):scalar_geometry(motifs[k],geos[n+3],old) for k,n in product(CODES,SIZES)}
        mask={key:sites for key in enlarged}
        for order in permutations(SIZES):
            keys=list(zip(CODES,order))
            if order==SIZES:
                row=reg['fest_zugeordnet']
            else:
                models={t:FastControl(LocalControl(enlarged,solver,keys,mask,t),sites) for t in ts}
                row={mode:minimum(models,sites,ts,only_sources=only)
                     for mode,only in [('nur_quelle',True),('quelle_und_last',False)]}
                row['nur_last']={str(t):models[t].evidence(frozenset(),frozenset(sites)) for t in ts}
            result['zuordnungen']['/'.join(map(str,order))]=row
            print(order,[(row[tag]['minimum'],len(row[tag]['alle_minimalen'])) for tag in ('quelle_und_last','nur_quelle')],flush=True)
    return result


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Python ohne -O starten.")
    if sys.argv[1:] not in ([],['--erzeugen']):
        raise SystemExit('Aufruf mit optionalem --erzeugen')
    if not sys.argv[1:]:
        verify_manifest(ROOT,'SHA256SUMS')
    payload=json.dumps(run(),sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
    path=ROOT/'Ergaenzungsregister.json.gz'
    if sys.argv[1:]:
        path.write_bytes(gzip.compress(payload,mtime=0))
    else:
        assert gzip.decompress(path.read_bytes())==payload
    print('Alle Ergänzungstests geprüft.',flush=True)

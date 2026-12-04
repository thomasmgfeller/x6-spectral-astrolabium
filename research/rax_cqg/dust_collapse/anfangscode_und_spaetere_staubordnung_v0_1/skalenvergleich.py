"""Isolate every change of continuation rankings on the full thinning interval."""
from itertools import combinations
from pathlib import Path
import gzip, json, sys
import sympy as sp
from ankopplung_pruefen import ROOT, CODES, SIZES, verify_manifest


def classify(signs,keys):
    winners=[]
    for k in CODES:
        candidates=set(SIZES)
        for (m,n) in combinations(SIZES,2):
            s=signs[keys.index((k,m,n))]
            if s>0:
                candidates.discard(m)
            elif s<0:
                candidates.discard(n)
        assert candidates
        winners.append(sorted(candidates))
    return winners


def run():
    verify_manifest(ROOT,'SKALENPLAN.sha256')
    d=json.loads(gzip.decompress((ROOT/'Ergaenzungsregister.json.gz').read_bytes()))['ausduennung']
    x=sp.Symbol('x')
    polynomials={(k,n):sp.Poly.from_list(d['erwartungswerte'][f'{k}/N{n}'],x) for k in CODES for n in SIZES}
    keys=[(k,m,n) for k in CODES for m,n in combinations(SIZES,2)]
    differences=[polynomials[k,m]-polynomials[k,n] for k,m,n in keys]
    roots=[(iv,indices) for iv,indices in sp.intervals([p.as_expr() for p in differences],
           inf=0,sup=1,eps=sp.Rational(1,10**12),strict=True) if iv not in [(0,0),(1,1)]]
    assert all(0<a<=b<1 for (a,b),_ in roots)
    assert all(r[0][1]<s[0][0] for r,s in zip(roots,roots[1:]))
    cells=[]
    for i in range(len(roots)+1):
        lo=roots[i-1][0][1] if i else 0
        hi=roots[i][0][0] if i<len(roots) else 1
        sample=(lo+hi)*sp.Rational(1,2)
        signs=[int(sp.sign(p.eval(sample))) for p in differences]
        assert all(signs)
        cells.append(dict(stichprobe=str(sample),vorzeichen=signs,minima=classify(signs,keys)))
    crossings=[]
    for i,((a,b),roots_here) in enumerate(roots):
        left,right=cells[i]['vorzeichen'],cells[i+1]['vorzeichen']
        assert all(right[j]==left[j]*(-1)**roots_here.get(j,0) for j in range(len(keys)))
        signs=[0 if j in roots_here else left[j] for j in range(len(keys))]
        crossings.append(dict(intervall=list(map(str,(a,b))),paare=[keys[j] for j in sorted(roots_here)],
                             minima=classify(signs,keys)))
    unique_bijections=[(what,i) for what,rows in [('Zelle',cells),('Grenze',crossings)] for i,row in enumerate(rows)
                       if all(len(s)==1 for s in row['minima']) and len({s[0] for s in row['minima']})==3]
    print('Übergänge',len(crossings),'eindeutige Bijektionen',unique_bijections)
    print('Minima in offenen Zellen', [r['minima'] for r in cells])
    return dict(differenzreihenfolge=keys,zellen=cells,uebergaenge=crossings,bijektive_bereiche=unique_bijections)


if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],['--erzeugen']):
        raise SystemExit("Ohne -O, optional --erzeugen.")
    if not sys.argv[1:]:
        verify_manifest(ROOT,'SHA256SUMS')
    result=run()
    path=ROOT/'Skalenregister.json'
    payload=(json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode()
    if sys.argv[1:]:
        path.write_bytes(payload)
    else:
        assert path.read_bytes()==payload

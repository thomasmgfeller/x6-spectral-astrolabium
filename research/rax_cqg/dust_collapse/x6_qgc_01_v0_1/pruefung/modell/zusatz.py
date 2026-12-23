"""Exact compatibility and resolution checks. No laboratory readings."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kern import *
from kompiler import gates, replay, mul, adj, err, eye, rows

def add(a,b): return mat(lambda i,j:a[i][j]+b[i][j])
def norm2(z):return z.r**2+z.i**2
def probe(A,p,i,j,phase):
    return float((A[i][i].r/p[i]+A[j][j].r/p[j])/2) + (
        complex(A[i][j])*phase).real/math.sqrt(p[i]*p[j])

def resolved(cases,stored=None):
    out=[];kk=[];worst=0
    for k,(a,g,d,p,A,B,r,s,blocks) in enumerate(cases):
        P=diag(p)
        assert B==mat(lambda i,j:sum((t[i][j] for t in blocks),ZERO))
        for t in blocks:
            assert len(gram_rows(t))==1 and len(gram_rows(add(A,t)))==2
        # A cannot be entirely matched to the unsuccessful remainder.
        assert (P[0][0]-B[0][0]-A[0][0]).r<0
        blocks=blocks+[sub(P,B)]
        V=[]; labels=[]
        for i,t in enumerate(blocks):
            v=rows(t);V+=v;labels+=[i]*len(v)
        e=[math.sqrt(x) for x in p]
        V=[[z/y for z,y in zip(row,e)] for row in V]
        m=len(V)
        assert m==(7 if (g,d)==(0,0) else 8)
        item={'case':[a,g,d],'labels_5_is_failure':labels,'network':gates(V)}
        out.append(item)
        if stored is not None:
            given=stored[k]
            assert given['case']==item['case'] and labels==given['labels_5_is_failure']
            item=given
        U=replay(item['network'])
        worst=max(worst,err(mul(adj(U),U),eye(m)))
        for i,x in enumerate(blocks):
            M=[row[:3] for j,row in zip(labels,U) if i==j]
            worst=max(worst,err(mul(adj(M),M),
                        mat(lambda l,h:complex(x[l][h])/math.sqrt(p[l]*p[h]))))
        # Non-commutation is a quantitative witness for every fixed 3-port readout.
        AB=mat(lambda i,j:sum((A[i][h]*B[h][j]/p[h] for h in I),ZERO))
        K=sum(norm2(AB[i][j]-AB[j][i].conj())/(2*p[i]*p[j]) for i in I for j in I)
        if not (g or d):
            assert not K and A==mat(lambda i,j:as_z(p[i]*p[j]))
        else:
            tr=sum(A[i][i].r/p[i] for i in I)
            assert 0<sum_all(A)<tr
            assert any((g0,d0)==(0,0) and p0==p for a0,g0,d0,p0,*_ in cases if a0==a)
            assert Q('0.05523')**2 < K < Q('0.08521')**2
            kk.append(math.sqrt(K))
        # Informationally complete probes, and the conjugation test.
        for X in [A,B]:
            for i,j in combinations(I,2):
                z=(probe(X,p,i,j,1)-1j*probe(X,p,i,j,1j)
                   -(1-1j)*float((X[i][i].r/p[i]+X[j][j].r/p[j])/2))
                assert abs(z-complex(X[i][j])/math.sqrt(p[i]*p[j]))<1.e-14
        if (a,g,d)==(1,0,1):
            yp,ym=probe(A,p,0,1,1j),probe(A,p,0,1,-1j)
            assert yp>.42714 and ym<.27677
    assert len(kk)==10 and worst<1e-11 and .05523/(2*(1+4*math.sqrt(2)))>.00414
    if stored is not None:
        assert len(stored)==len(out)
        print('PASS | 60 verschiedene Strahlenpaare, keine gemeinsame scharfe Portgruppierung mit Einzelauslese der Zahl.')
        print('PASS | getrennte Zahlauslese 7/8 Moden. Kommutatornorm von %.9f bis %.9f'% (min(kk),max(kk)))
        print('PASS | neun Testzustände. Komplexe Gegenprobe %.9f vs. %.9f'%(yp,ym))
    return out

if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne -O starten')
    cases=compute(True)
    if '--json' in sys.argv: print(json.dumps(resolved(cases),indent=2,allow_nan=False))
    else:resolved(cases,json.loads((ROOT/'Zahlnetze.json').read_text()))

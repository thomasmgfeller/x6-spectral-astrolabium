"""Ergänzende endliche Tests für die Fassung 1.2, rationale Arithmetik."""
from fractions import Fraction as Q
from itertools import combinations,product
import json,zipfile,io
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parent
def tc(edges):
    r=edges.copy()
    while True:
        a=r|{(i,k) for i,j in r for h,k in r if h==j}
        if a==r:return r
        r=a
def hasse(e):
    return e-{(i,k) for i,j in e for v,k in e if j==v}
def trim(e,p):
    return {(a,b) for a,b in e if a in p and b in p}
def long(e):
    A=tc(e)
    @lru_cache(None)
    def l(s,t):
        if s==t:return 0
        return max(l(s,u)+1 for u,v in e if v==t and ((s,u) in A or s==u))
    return {p:l(*p) for p in A}
def enum():
    summary=[]
    for n in range(1,6):
        N=list(range(n));edges=list(combinations(N,2))
        posets=cnt=loss=0
        for word in product((0,1),repeat=len(edges)):
            E={e for e,w in zip(edges,word) if w}
            if tc(E)!=E:continue
            posets+=1;h=hasse(E)
            for bits in range(1,2**n):
                p={i for i in N if bits&(1<<i)}
                R=trim(E,p);H=hasse(R);G=trim(h,p)
                assert G<=H<=R and tc(H)==R and (tc(G)==R)==(G==H)
                assert long(H)==long(R)
                cnt+=1;loss+=int(tc(G)!=R)
        summary.append([n,posets,cnt,loss])
    assert [r[1] for r in summary]==[1,2,7,40,357]
    return summary
def uhren(r):
    L=long(r)
    assert L==long(hasse(r))
    n=nv=nt=0
    for a,b in r:
        for x in {t for s,t in r if s==b}:
            ends=sorted(t for s,t in r if s==x)
            N=L[a,x]-L[a,b]
            D={v:L[a,v]-L[a,b] for v in ends}
            assert all(0<N<D[v] for v in ends)
            n+=len(ends)
            for v,w in combinations(ends,2):
                assert Q(N,D[w])==Q(D[v],D[w])*Q(N,D[v])
                nv+=1
            for v,w,t in combinations(ends,3):
                assert Q(D[v],D[w])*Q(D[w],D[t])==Q(D[v],D[t])
                nt+=1
    return [n,nv,nt]
def witness():
    E={(0,1),(1,2),(1,3),(2,4),(3,4),(2,5),(4,6),(5,6)}
    cmp=[]
    for extra in (set(),{(2,3)}):
        R=tc(E|extra);L=long(R)
        cmp.append(([sorted({i for i,j in R if j==t}|{t}) for t in [4,5,6]],Q(L[0,4]-L[0,1],L[0,5]-L[0,1])))
    assert cmp[0][0]==cmp[1][0] and [c[1] for c in cmp]==[1,Q(3,2)]
    L=long({(0,1),(1,2),(2,3),(0,4),(4,5),(5,6),(6,2)})
    assert Q(L[0,2]-L[0,1],L[1,3])==Q(3,2) and Q(L[0,2]-L[0,1],L[0,3]-L[0,1])==Q(3,4)
    return ['1','3/2']
def tests():
    report={'kleine_Ordnungen':enum(),'Siebenerbeispiel':witness()}
    with zipfile.ZipFile(root/'Vorarbeiten/X6_Kantenpruefung.zip') as z:
        def data(f):return json.loads(z.read('X6_Kantenpruefung/'+f+'.json'))
        cases=data('Daten')['cases']; bounds=data('Intervalle')
    counts={};graphs={}
    for c in cases.values():
        n=c['n'];E=set(map(tuple,c['order']))
        if n in graphs:
            assert graphs[n]==E
            continue
        graphs[n]=E
        E2=tc(hasse(E)-{(20,18)})
        assert E-E2=={(20,18)} and E2<E
        assert {i for i,j in E if j==20}=={0} and {j for i,j in E if i==18}=={7,8,9,10}
        assert {(0,17),(17,18),(20,22),(22,7)}<=E2
        p=set(range(n))-{15,17,20,22}
        assert trim(E,p)==trim(E2,p)
        counts[str(n)]=uhren(trim(E,p))
        def layer(B,x):
            a,b=x
            if x not in B:return 0
            k=len({v for i,v in B if i==a and (v,b) in B})
            return [1,-9,16,-8,0][min(k,4)]
        dc={x:(layer(E,x),layer(E2,x)) for x in E if layer(E,x)!=layer(E2,x)}
        assert dc=={(20,7):(16,-9),(20,8):(-8,16),(20,9):(0,-8),(20,18):(1,0)}
    report['Vierer_Paare_Tripel']=counts
    assert sum(r[0] for r in counts.values())==2553
    delta=Q(32351,10**6)
    assert len(bounds)==256 and delta**2/2==Q(5232936005,10**13)
    for record in bounds:
        lo,hi,lo2,hi2,ls,hs,d=map(Q,record[2:])
        assert lo<=0<=hi and lo2<=hi2<0 and ls<=hs<0
        assert d>delta and d*d/2>Q(5232936005,10**13)
        # Kontrolliere das ganze Differenzintervall auch unabhängig von der Lückenspalte.
        assert (lo-hi2)/2>Q(5232936005,10**13)
    report['Korollar_2_1']={'Anzahl':len(bounds),'untere_Schranke_strikt':str(delta**2/2)}
    return report
if __name__=='__main__':
    print(json.dumps(tests(),ensure_ascii=False,indent=2))

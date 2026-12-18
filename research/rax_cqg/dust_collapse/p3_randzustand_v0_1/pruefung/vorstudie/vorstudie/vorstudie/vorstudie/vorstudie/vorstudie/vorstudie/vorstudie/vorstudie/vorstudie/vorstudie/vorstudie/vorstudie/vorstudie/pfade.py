# SPDX-License-Identifier: Apache-2.0
"""Fenster und Stoffwege. Kantenregeln und Enden werden separat gezählt."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from station import A,B,Z,F,register,raw,read,SRC,ROOT
from functools import lru_cache
from itertools import combinations
L,U=F(15,32),F(17,32)
def rows(xs):return [tuple(map(F,p))for p in xs]
def where(y):
    within=set()
    for i,(x,z) in enumerate(y):
        assert x<=z
        if L<=x<=z<=U:within.add(i)
        else:assert z<L or x>U,(i,x,z)
    return within
def pos(w):
    assert all(0<l<=h or l==h==0 for l,h in w)
    return {i for i,(l,h)in enumerate(w)if l>0}
def hasse(E,V):
    return {(i,j)for i,j in E if i in V and j in V and not any((i,k)in E and (k,j)in E for k in V)}
def rules(n,E,P):
    assert all(0<=i<n and 0<=j<n and i!=j for i,j in E)
    assert all((i,k)in E for i,j in E for h,k in E if j==h)
    full=hasse(E,set(range(n)));causal={(i,j)for i,j in E if i in P and j in P}
    return {'streng':full&causal,'reduziert':hasse(E,P),'kausal':causal}
def paths(edges,target,side,hits):
    from collections import defaultdict
    nxt=defaultdict(list)
    for i,j in sorted(edges):
        if j not in A and i not in B|side:nxt[i].append(j)
    def dfs(path):
        i=path[-1]
        if i in target:
            if len(path)>2:yield path
            return
        for j in nxt[i]:yield from dfs(path+(j,))
    allpaths=[p for i in sorted(A)for p in dfs((i,))]
    through=[p for p in allpaths if hits.intersection(p)]
    # Unabhängige Rückwärtszählung, auch ohne die Fensterpunkte.
    def number(removed):
        @lru_cache(None)
        def count(j):
            if j in removed:return 0
            if j in A:return 1
            return sum(count(i)for i,k in edges if k==j and i not in B|side and (j not in target or i not in A))
        return sum(count(j)for j in target)
    assert number(set())==len(allpaths) and number(hits)==len(allpaths)-len(through)
    return allpaths,through
def profile(n,E,P,hits,side):
    assert A|B|side<=P and hits<=P-A-B-side
    ends={i for i in range(n)if not any(a==i for a,b in E)}
    destinations={i:sorted(t for t in ends if i==t or (i,t)in E)for i in hits}
    routings={}
    for name,edges in rules(n,E,P).items():
        r={}
        for tag,dest in [('Haupt',B),('Seite',side)]:
            if not dest:continue
            p,h=paths(edges,dest,side,hits)
            r[tag]=dict(wege=len(p),treffer=len(h),beispiel=h[0] if h else None,
                 je_ort={k:sum(k in path for path in p)for k in sorted(hits)})
        routings[name]=r
    return dict(positiv=sorted(hits),endorte=destinations,wege=routings)
def previous():
    profiles={}
    # N19 auf N15, zwei alte und zwei neue Plätze. Daten der gerundeten Vorwärtsrechnung.
    p=read(SRC/'N19.json');d=p['fixed_rounded'];c=p['case'];n15=read(SRC/'N15_Ordnung.json')
    assert c['h_before_r']and p['causal_link_z_r']and p['post_hoc_source']and p['operational_radius']is None
    E=set(map(tuple,n15['order']))
    assert set(n15['future'])==B and set(n15['past'])==A
    E|={(i,j)for i in (0,1,2)for j in (15,16)}|{(15,16),(17,18)}
    E|={(i,j)for j in B for i in (15,16,17,18)}
    E|={(i,17)for i in c['old_past_of_h']}|{(i,18)for i in c['old_past_of_r']}
    assert set(c['old_future_of_h_and_r'])==B and (16,18)in hasse(E,set(range(19)))
    w=rows([d['w'][str(i)]for i in range(19)])
    e=[F(1,6)+s*F(1,2**22)for s in (-1,1)]
    x=[]
    for i in range(19):
        v=[(F(t)-u+2)/(4-u)for u in e for t in d['Y'][str(i)]]
        x.append((min(v),max(v)))
    assert where(x)&pos(w)=={16,18}
    profiles['N19']=profile(19,E,pos(w),{16,18},set())
    n22=read(SRC/'N22.json');n23=read(SRC/'N23.json')
    rel=set(map(tuple,n22['relation']))
    plus=rel|{(i,22)for i in n23['Vergangenheit_22']}|{(22,j)for j in n23['Zukunft_22']}
    records={}
    for key in ('heavy','light'):
        pair=n22[key];w=pos(rows(pair['weight_box']));hits=where(rows(pair['normalized_clocks']))&w
        assert hits=={18,19}
        records['N22_'+key]=profile(22,rel,w,hits,set())
        for scope in ('Zwei_Links_Nennpunkt','Zwei_Links_Parameterrechteck'):
            data=n23['Randpraeparationen'][key][scope]
            w=pos(rows(data['Gewichte']));hits=where(rows(data['normierte_Uhren']))&w
            assert hits=={21}
            records['N23_'+key+'_'+scope]=profile(23,plus,w,hits,set())
    for k,r in records.items():assert profiles.setdefault(k[:3],r)==r
    assert profiles['N22']['wege']['reduziert']['Haupt']['treffer']==2
    assert profiles['N23']['wege']['kausal']['Haupt']['wege']==620
    assert set(profiles['N23']['endorte'][21])=={21}
    return profiles
def topology(n):
    reg=register();E=set(map(tuple,reg[f'N{n}_light_20']['final_state']['order']))
    for c in reg.values():
        if c['n']==n:assert set(map(tuple,c['final_state']['order']))==E
    modern=read(ROOT/'vorstudie/leser/struktur.json')
    assert set(modern['Z'])==Z
    R={(i,j)for i,j,q in modern[str(n)]}
    for k in range(n):R|={(i,j)for i,r in R for s,j in R if s==r==k}
    assert R==E
    return E,set(range(n))-Z
def run():
    profiles=previous()
    for n in (25,26):
        E,P=topology(n);side={n-1}
        for version,hits in [('Archiv',{21}),('Neu',{18,19})]:
            p=profile(n,E,P,hits,side);profiles[f'N{n}_{version}']=p
            w=p['wege']
            assert w['streng']['Haupt']['treffer']==w['streng']['Seite']['treffer']==0
            if version=='Archiv':
                assert all(q['Haupt']['treffer']==0 for q in w.values())
                assert w['reduziert']['Seite']['treffer']==n-24
            else:
                assert w['reduziert']['Haupt']['treffer']==2
                assert p['endorte']=={18:[10],19:[10,n-1]}
        direct=rules(n,E,P)['streng'];reduced=rules(n,E,P)['reduziert']
        assert (2,16)in reduced-direct and {v for v in range(n)if (2,v)in E and (v,16)in E}=={15}
        assert {i for i in P if (i,18)in reduced}=={16}
        assert {j for j in P if (18,j)in reduced}=={7}
        assert {j for j in P if (16,j)in reduced}=={18,19}
        assert {i for i in P if (i,16)in reduced}=={2}
        assert {i for i in P if (i,19)in reduced}=={16}
    return profiles
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    result=run();f=ROOT/'daten/Pfade.json'
    if '--generate'in sys.argv:f.write_bytes(raw(result))
    assert f.read_bytes()==raw(result)
    print('PASS N19, N22, N23, N25, N26 · Pfadlisten und unabhängige Rückwärtszählung')

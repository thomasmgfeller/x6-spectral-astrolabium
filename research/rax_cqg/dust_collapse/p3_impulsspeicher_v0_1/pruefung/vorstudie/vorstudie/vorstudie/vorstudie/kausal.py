# SPDX-License-Identifier: Apache-2.0
"""Exakte Prüfrechnung. Graph und externe Bilanzkontrolle bleiben ausserhalb des lokalen Schritts."""
from pathlib import Path
import sys,json,hashlib,random
from functools import lru_cache
from collections import Counter
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
sys.path.insert(0,str(ROOT))
from strom import *
def raw(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,default=str)+'\n').encode()
def seal(x):return hashlib.sha256(raw(x)).hexdigest()
def closure(nodes,H):
    E=set(H)
    for a in sorted(nodes):
        E.update({(i,j) for i,k in E for h,j in E if k==h==a})
    assert not any(i==j for i,j in E)
    return E
def hasse(nodes,E):
    return {(i,j)for i,j in E if not any((i,a)in E and (a,j)in E for a in nodes)}
@lru_cache(None)
def graph0(n):
    data=json.loads((V/'vorstudie/vorstudie/leser/struktur.json').read_bytes())
    nodes=set(range(n))
    E=closure(nodes,[(a,b)for a,b,c in data[str(n)]])
    H=hasse(nodes,E)
    assert len(E)=={25:190,26:205}[n]and len(H)=={25:40,26:45}[n]
    assert closure(nodes,H)==E and set(data['Z'])=={15,17,20,22}
    return nodes,H,E,set(data['Z'])
def past(E,i):return {a for a,b in E if b==i}|{i}
def restrict(E,s):return {(a,b)for a,b in E if a in s and b in s}
def pred(nodes,H):return {j:tuple(sorted(a for a,b in H if b==j))for j in nodes}
def step(j,Z,ps,R):
    result,taken=schritt(j in Z,[R[k]for k in ps[j]])
    return result,tuple((ps[j][i],u)for i,u in taken)
def process(nodes,H,Z,source=2,r=Q(1,2),leak=Q(0),reverse=False):
    ps=pred(nodes,H)
    if reverse:ps={k:v[::-1]for k,v in ps.items()}
    R={};used={};order=[]
    while len(R)<len(nodes):
        ready=[a for a in nodes-R.keys()if all(b in R for b in ps[a])]
        assert ready
        j=(max if reverse else min)(ready)
        R[j],spent=(start(r,leak),()) if j==source else step(j,Z,ps,R)
        order.append(j)
        for port in spent:
            if port in used:raise Konflikt('Doppelbezug an unvergleichbaren Empfängern')
            used[port]=j
    return R,used,order
def stock(R,used,S):
    return [p for i in S for j,p in enumerate(R[i].aus)if used.get((i,j))not in S]
def mass(ps):return [sum((p[j]for p in ps),Q(0))for j in (1,2)]
def verify_all(n,r,leak):
    nodes,H,E,Z=graph0(n)
    R,used,_=process(nodes,H,Z,r=r,leak=leak)
    ps=pred(nodes,H)
    full=(1<<n)-1
    need=[sum(1<<j for j in ps[i]) for i in range(n)]
    states={0:1};events=0;open_at=Counter()
    for depth in range(n+1):
        for mask in sorted(s for s in states if s.bit_count()==depth):
            S={i for i in nodes if mask>>i&1}
            assert mass(stock(R,used,S))==([M,A] if 2 in S else [0,0])
            if 16 in S:open_at[sum(a in S for a in [18,19])]+=1
            for j in sorted(nodes-S):
                if mask&need[j]!=need[j]:continue
                assert all(i in S for i in ps[j])
                if j==2:out,taken=start(r,leak),()
                else:out,taken=step(j,Z,ps,{i:R[i]for i in ps[j]})
                assert out==R[j] and set(taken)=={k for k,v in used.items() if v==j}
                nxt=mask|(1<<j);states[nxt]=states.get(nxt,0)+states[mask]
                events+=1
    assert len(states)=={25:470,26:506}[n]
    assert states[full]=={25:2139988236,26:11713528128}[n]
    assert {p.art for p in stock(R,used,nodes)}==({'Ziel','Lager'}if leak else {'Ziel'})
    assert R[7].anzeige==(A*r,A*(1-r)*(1-leak))
    assert R[10].aus[0].marke==A*(1-leak*(1-r))
    if leak:assert R[21].aus[0].marke==A*leak*(1-r)
    assert {i for i in nodes if R[i].anzeige}=={7}
    return dict(ideale=len(states),schritte=events,reihenfolgen=states[full],gabel=dict(open_at),
                lesung=R[7].anzeige,ende=R[10].aus[0].marke,seite=A-R[10].aus[0].marke)
def forbidden(R,i):
    try:lesen(R[i],'A')
    except Konflikt:return
    raise AssertionError('Ausbleiben darf keine Nullmeldung sein')
def test_edits(n):
    N,H,E,Z=graph0(n)
    def at(G,s):return {p for p in G if p[1]in past(G,s)}
    r=Q(3,4)
    R,U,_=process(N,H,Z,r=r)
    records=[]
    for removed in (18,19):
        H1=H-{(16,removed)}
        if removed==19:H1=H1|{(17,19)}
        E1=closure(N,H1)
        assert H1==hasse(N,E1) and at(E,16)==at(E1,16) and at(E,37-removed)==at(E1,37-removed)
        R1,u,_=process(N,H1,Z,r=r)
        assert R1[16]==R[16]and R1[37-removed]==R[37-removed]
        forbidden(R1,7)
        assert mass(stock(R1,u,N))==[M,A]and not R1[10].aus
        records.append(dict(fehlend=removed,offen=stock(R1,u,sorted(N))))
    # Beide Vorgänger der leeren Klasse ändern ihre lokalen Markierungen.
    # Zusätzlicher Konkurrent mit derselben Vergangenheit wie 19.
    for h,z in [(H|{(16,n)},Z),(H,Z-{17,20})]:
        try:process(N|{n} if (16,n)in h else N,h,z,r=r)
        except Konflikt as ex:
            assert 'Doppelbezug' in str(ex)
        else:raise AssertionError('Doppelbezug')
    # Zielwissen bei 19 würde verraten, ob der Zweig von 21 später zu 10 führt.
    G=closure(N,H|{(21,8)})
    assert all(at(E,j)==at(G,j) for j in (16,18,19,7,21))
    assert (21,10)not in E and (21,10)in G
    H1=hasse(N,G);S,V0,_=process(N,H1,Z,r=r)
    assert all(S[i]==R[i]for i in (16,18,19,7,21)) and S[10]==R[10]
    assert ({b for a,b in H if a==19 and (b,10)in E},
            {b for a,b in H1 if a==19 and (b,10)in G})==({7},{7,21})
    for j in (18,19):
        S,V0,_=process(N,H-{(j,7)},Z,r=r)
        forbidden(S,7);assert not S[10].aus and mass(stock(S,V0,N))==[M,A]
    # Die Leerkennzeichen bei 17 und 20 dürfen einzeln entfernt werden, ohne den Datensatz an 16 umzuschreiben.
    for j in (17,20):
        S,V0,_=process(N,H,Z-{j},r=r)
        assert S[16]==R[16] and S[7].anzeige==R[7].anzeige
    return records
def ausfaelle(n,r,b):
    N,H,E,Z=graph0(n)
    test=[]
    for a,j in [(16,18),(16,19),(18,7),(19,7)]:
        h=H-{(a,j)}
        if j==19:h=h|{(17,19)}
        assert hasse(N,closure(N,h))==h
        S,u,_=process(N,h,Z,r=r,leak=b)
        forbidden(S,7)
        assert not S[7].aus and not S[10].aus and mass(stock(S,u,N))==[M,A]
        if b and j!=19:
            assert S[21].aus and S[21].aus[0].art=='Lager'
            assert S[21].aus[0].marke==b*(1-r)*A
        else:assert not S[21].aus
        test.append([a,j])
    # Kombinierter Verlust. Der Seitenempfänger ist lokal nicht eindeutig.
    if b:
        try:process(N,H-{(14,7),(18,7)},Z,r=r,leak=b)
        except Konflikt as ex:assert 'Doppelbezug' in str(ex)
        else:raise AssertionError('Konflikt am Seitenort erwartet')
    return dict(einzeln=test,doppelausfall_verworfen=bool(b))
def prefix(n,r=Q(1,2),leak=Q(0)):
    N,H,E,Z=graph0(n)
    J=past(E,16)
    assert J=={0,1,2,15,16} and not J&{17,18,19,20,7}
    R,U,O=process(J,restrict(H,J),Z&J,r=r,leak=leak)
    return R
def experiment(n):
    N,H,E,Z=graph0(n)
    result={};edits=test_edits(n)
    for r in [Q(i,4)for i in range(5)]:
        for leak in [Q(0),Q(1,2)]:
            q=verify_all(n,r,leak)
            rec=prefix(n,r,leak)
            R,u,O=process(N,H,Z,r=r,leak=leak)
            assert rec=={i:R[i]for i in rec}
            assert process(N,H,Z,r=r,leak=leak,reverse=True)[:2]==(R,u)
            for trial in range(16):
                ids=sorted(N);random.Random(100*trial+n).shuffle(ids)
                p=lambda j:ids[j]
                t,h,o=process(N,{(p(a),p(b))for a,b in H},set(map(p,Z)),p(2),r,leak)
                assert all(t[p(i)]==R[i] for i in N)
                assert h=={(p(i),j):p(k)for (i,j),k in u.items()}
            before=seal(rec)
            h=[lesen(R[7],w)for w in ('aus','A','B')]
            assert h==[0,r,-(1-r)*(1-leak)] and seal({i:R[i]for i in rec})==before
            result[str(r)+'_'+str(leak)]=dict(**q,programm=[r,leak],h=h,sha16=before,ausfaelle=ausfaelle(n,r,leak))
    return dict(n=n,varianten=result,fehlversuche=edits)

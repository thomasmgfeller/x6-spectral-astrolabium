# SPDX-License-Identifier: Apache-2.0
"""Messungen ohne Gewichtskanal. Äussere Intervalle auf genau dem Gebiet von #542."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from path import ref,BASE
import cells as c
from cells import Q,Model,controls,CHK,upper,U,raw,ceil,dot,sub,num
import json
from functools import lru_cache
from collections import Counter
HERE=Path(__file__).resolve().parent
# Raster für t3-, P15-, P22- und P22+. Sonstige Kräfte immer auf 13 Stellen.
LEVELS={'a':(16,13,13),'b':(16,16,13),'c':(16,16,14),'d':(17,17,14),'p':(None,16,14),'q':(None,17,14)}
def signals(X):return controls(X[0])+controls(X[1])+[X[0][3]]
def generate():
    out={}
    for name,(row,_,rad) in ref().items():
        X=[list(map(Q,x)) for x in row['X'][1:]]
        val=signals(X)
        out[name]={}
        for label,(digits,f,b) in LEVELS.items():
            steps=[f,13,13,b,13,13,13,b]+([digits] if digits else [])
            a=[]
            for i,k in enumerate(steps):
                y=Q(round(val[i]*10**k),10**k)
                assert abs(y-val[i])+(2*c.K if i<8 else 1)*rad<Q(1,2*10**k),(name,i,label)
                a.append(num(y))
            out[name][label]=a
    for n in ('25','26'):
        assert out['V'+n+'-']==out['V'+n+'+']
    return out
@lru_cache(None)
def charts():return json.loads((BASE/'boxen.json').read_text())
@lru_cache(None)
def packets():return json.loads((HERE/'messungen.json').read_text())
def pack(name,typ):
    a=[]
    for label,(digits,f,b) in LEVELS.items():
        if (digits is None)!=(typ=='force'):continue
        val=list(map(Q,packets()[name][label]))
        a.append((label,[val[i] for i in (0,1,3,7,8 if digits else 5)],
                    [Q(1,2*10**k)for k in (f,13,b,b,digits or 13)],
                    [val[i]for i in CHK]))
    return a
def limit(q,G,M,nom,obs,typ):
    # Für mehrere Auflösungen einer Messung zunächst eine gemeinsame Hülle.
    # Später können die bereits bewiesenen Radien für Teilmengen verwendet werden.
    m=len(q.idx);r=3*m+5
    def affine(vals,eps):
        delta=sub(vals,nom)
        a=[dot(row,delta)for row in M[0]]
        b=[dot(list(map(abs,row)),eps)for row in M[0]]
        # Ganze, nach aussen gerundete Grenzen für Verschiebungen.
        scale=Q(U,5*c.V)
        return [((u-v)*scale).__floor__()for u,v in zip(a,b)],[ceil((u+v)*scale)for u,v in zip(a,b)]
    def inspect(t,s,z,ctrl,iterations,final):
        lo,hi=affine(s,z)
        comp=[ceil((a-b)*U) for a,b in zip(ctrl,G[1:])]
        for it in range(iterations):
            e=eval_cache(tuple(t)) if it<=3 and not final else c.images(M[:4],t)
            if any(max(l,-h)>u+v for l,h,u,v in zip(lo,hi,t,e)):
                return 'box'
            # Im ersten Durchgang die Kontrollkräfte unbenutzt lassen.
            if final:
                width=U//(2*10**13)
                for j,k in enumerate(comp,r+1):
                    if lo[j]-e[j]>k+width or hi[j]+e[j]<k-1-width:
                        return 'control'
            nxt=[min(v,max(-l,h)+er)for v,l,h,er in zip(t,lo,hi,e)]
            if nxt==t:break
            t=nxt
        if not final:return t
        return [(G[0]*U).__floor__()+lo[r]-e[r],ceil(G[0]*U)+hi[r]+e[r]]
    eval_cache=M[4]
    output={}
    for label,s,z,ctrl in obs:
        # Kanonische Vorhülle allein aus den fünf Werten dieser einen
        # Meldung. Niemals Information aus einer feineren Nachmessung.
        digits=(13,13,13,13,16 if typ=='clock' else 13)
        centre=tuple(Q(round(a*10**b),10**b) for a,b in zip(s,digits))
        bound=tuple(Q(1,10**b)for b in digits)
        assert all(abs(a-u)+b<=v for a,u,b,v in zip(s,centre,z,bound))
        cache=M[5]
        if centre not in cache:cache[centre]=inspect(c.radius(q),centre,bound,[],10,False)
        big=cache[centre]
        output[label]=big if isinstance(big,str) else inspect(big[:],s,z,ctrl,11,True)
    return output
def chart(task):
    index,typ=task
    row=charts()[index]
    if 'skipped' in row:return index,typ,None
    n=row['n'];q=Model(n);p=list(map(Q,row['p']));X=[list(map(Q,x))for x in row['X']]
    # Die letzten fünf Residuen beziehen sich genau auf den Quader-Mittelpunkt.
    g,L=c.system(q,p,X,signals(X))
    g[-5:]=[Q(0)]*5
    if typ=='clock':
        L[-1]=[Q(0)]*len(L);L[-1][0]=Q(1)
        last=8
    else:
        last=5
        L[-1]=[c.monitors(q)[3].get(i,Q(0))for i in range(len(L))]
    nom=[signals(X)[i] for i in (0,1,3,7,last)]
    M=c.linop(q,g,L)
    @lru_cache(maxsize=120)
    def calc(t):return c.images(M[:4],t)
    outs={};cache={}
    for name in packets():
        outs[name]=limit(q,c.io(q,X),(*M,calc,cache),nom,pack(name,typ),typ)
    return index,typ,outs
def combine(rows):
    groups={};judgments={};record={}
    for name,(case,_,rad)in ref().items():
        n=case['n'];x=list(map(Q,case['X'][3]));d=x[n+9]-x[n+8]
        group='Archiv' if len(name)==14 else name[0]
        result={}
        for level in LEVELS:
            typ='force' if level in 'pq' else 'clock'
            vals=[];removed=Counter()
            for index in range(66):
                elem=rows[typ][index]
                if elem is None:removed['material']+=1;continue
                v=elem[name][level]
                if isinstance(v,str):removed[v]+=1;continue
                vals.append((index,v))
            assert vals and sum(removed.values())+len(vals)==66
            low=min(v[0]for j,v in vals);high=max(v[1]for j,v in vals)
            assert Q(low,U)<=d-2*rad<d+2*rad<=Q(high,U)
            status='+'if low>0 else '-' if high<0 else '?'
            assert status=='?' or (status=='+')==(d>0)
            # Zulässige Meldungen dürfen keine Kennungsinformation benötigen.
            code=level+str(packets()[name][level])
            assert judgments.setdefault(code,(low,high))==(low,high)
            result[level]=dict(D=[low,high],decision=status,boxes=[i for i,v in vals],excluded=dict(removed))
            groups.setdefault(level,Counter())[group]+=int(status!='?')
        record[name]=dict(n=n,group=group,sign='+'if d>0 else '-',actual=num(d),levels=result)
    return dict(unit='1e-34',totals=groups,results=record)
def run(pool):
    out={k:[None]*66 for k in ['clock','force']}
    tasks=[(i,k)for i in range(66)for k in out]
    for i,k,v in pool.imap_unordered(chart,tasks):
        out[k][i]=v
    return combine(out)
if __name__=='__main__':
    from multiprocessing import Pool
    if not __debug__:raise SystemExit('Keine Optimierung.')
    if '--generate' in sys.argv:(HERE/'messungen.json').write_text(raw(generate()))
    assert packets()==generate()
    with Pool(5) as pool:res=run(pool)
    print(res['totals'])
    if '--generate' in sys.argv:(HERE/'intervalle.json').write_text(raw(res))
    else:assert (HERE/'intervalle.json').read_bytes()==raw(res).encode()

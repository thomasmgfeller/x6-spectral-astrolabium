# SPDX-License-Identifier: Apache-2.0
"""Predict by line graphs, compare with strict past sets. No metric input."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import runpy
if not __debug__:
    raise SystemExit('run without -O')
n=runpy.run_path(str(Path(__file__).resolve().parents[1]/'ref/n15/test.py'))

def boundary(G,S):
    return {frozenset((x,y)) for x in S for y in G[x] if y not in S}

def predict(G,S):
    rows=[]
    for t in range(6):
        rows.append((len(S),len(boundary(G,S))))
        if t<5:
            G=n['step'](G)
            S={v for v in G if S.intersection(v)}
    return rows

def observe(C,graphs,S):
    rows=[]
    prev=None
    out=[]
    for t,G in enumerate(graphs):
        inside={x for x in G if x in S or C[x]&S}
        E=boundary(G,inside)
        rows.append((len(inside),len(E)))
        if prev is not None:
            children={x for x in G if frozenset(C[x]&old.keys()) in prev}
            assert len(children)==len(prev) and children<=inside
            # Every new boundary edge has one inner and one outer endpoint.
            recipients=Counter(next(iter(e&inside)) for e in E)
            assert recipients.keys()<=children
            L=[recipients[x] for x in children]
            # Carrier mass in this layer reaching the next cut via equal splitting.
            out.append((sum(c==0 for c in L),sum(c>1 for c in L),
                        sum(recipients[x]<len(G[x]) for x in children)))
        prev,old=E,G
    return rows,out

def main():
    for strict in (False,True):
        stats=Counter()
        print('strict',int(strict),'m d | support:cut | no-exit:split:partial-or-total-loss')
        for m in n['sizes']:
            for d in range(m-3):
                G=n['seed'](m,d)
                S={x for x in G if (len(G[x])>2 if strict else len(G[x])!=2)}
                forecast=predict(G,S)
                C=n['history'](G)
                observed,out=observe(C,n['recover'](C),S)
                assert observed==forecast
                if d==0:
                    assert observed==[(0,0)]*6
                else:
                    # Post-run analytic check via empty path lengths.
                    for t,(_,k) in enumerate(observed):
                        tail=int(d>t) if strict else 2*int(d-1>t)
                        assert k==2*int(m-d-1>t)+tail
                    assert all(b==0 and c>0 for a,b,c in out[:4])
                    viable=all(k for s,k in observed)
                    paired=viable and all(a==b==0 for a,b,c in out)
                    # Only four carrier transitions, children of cuts 0..4.
                    assert paired==((m-d>=7) and ((d>=6) if strict else (d==1 or d>=7)))
                    closed=viable and all(c==0 for a,b,c in out[:4])
                    stats.update(dict(positive=viable,paired=paired,closed=closed,
                                      paired_closed=paired and closed,
                                      same_count=len(set(k for s,k in observed))==1))
                print(m,d,'|',*('%s:%s'%x for x in forecast),'|',*('%s:%s:%s'%x for x in out))
        print('summary',sorted(stats.items()))
    for sign in (-1,0,1):
        # R in units of the initial area radius of a scaled octahedron.
        R=[1+sign*F(max(t-2,0)**2,100) for t in range(6)]
        assert R[:3]==[1]*3 and min(R)>0
        assert 2*R[4]-R[3]-R[5]==-sign*F(1,50)
        print('metric',sign,'path',1-R[5],'inward',2*R[4]-R[3]-R[5])
    print('PASS N23 | combinatorial forecast | physical prediction open | P3 HOLD')
if __name__=='__main__':main()

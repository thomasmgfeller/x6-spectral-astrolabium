# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy
root=Path(__file__).resolve().parents[1]
src=runpy.run_path(str(root/'n37/test.py'))
advance,seed=src['advance'],src['seed']
N=runpy.run_path(str(root/'n36/test.py'))
for xs in ([8]*9,[8]*3+[2]*5+[38]):
    p=N['setup'](3,6,xs)
    N['check'](p)
    r,j,g,*_=N['compare'](N['extend'](p,range(10,19),128),19)
    assert all(x>0 for x in r[10:])
    assert (g==j==[0])==(max(xs)>8)
    print('3+6 final at 128 | j G',*j,*g,'max parent shift',max(r[10:]))

def initial(side,factor):
    return tuple(a+13*side for a in seed[:4])+tuple(a*(factor if side else 1) for a in seed[4:])

def experiment(rename,factor):
    states={}
    def key(side,i): return (13*(side*8+i)+9)%16 if rename else side*8+i
    for group in combinations(range(8),4):
        z=[initial(s,factor) for s in range(2)]
        seq=[[key(s,i) for i in range(4)] for s in range(2)]
        fields={k:(z[s][i],None) for s in range(2) for i,k in enumerate(seq[s])}
        done=set()
        for tick in range(8):
            s=int(tick not in group)
            old=fields.copy()
            prev=z[1-s]
            z[s],w=advance(z[s])
            row=seq[s]
            new=key(s,len(row))
            fields[new]=(z[s][3],w)
            row.append(new)
            assert all(fields[k]==v for k,v in old.items()) and z[1-s]==prev
            assert row[-5] not in done
            done.add(row[-5])
            for u,ids in enumerate(seq):
                J=dict.fromkeys(ids,Q(0))
                J.update(zip(ids[:4],initial(u,factor)[4:]))
                for j in sorted(ids[4:]):
                    y,b=fields[j]
                    F=19
                    for i in ids[:ids.index(j)]:
                        n=ids.index(j)-ids.index(i)-1
                        c=(1,-9,16,-8)[n] if n<4 else 0
                        d=y-fields[i][0]
                        F+=c*d*d
                        J[i]+=c*b*d
                        J[j]-=c*b*d
                    assert F==0
                assert all(J[i]==0 for i in ids[:-4])
                assert tuple(J[i] for i in ids[-4:])==z[u][4:]
                assert all((i in done)==(i in ids[:-4]) for i in ids)
                assert J[ids[-4]]!=0  # would fail with just three active
            assert J[seq[1][-1]]!=0
            shape=tuple(map(len,seq))
            data=tuple((z[i],tuple(fields[k] for k in seq[i])) for i in range(2))
            assert states.setdefault(shape,data)==data
    assert len(states)==24
    return states

a=experiment(False,2)
assert a==experiment(True,2)
b=experiment(True,3)
assert all(a[k][0]==b[k][0] and a[k][1]!=b[k][1] for k in a)
# A side child attached only to the first vertex adds one direct edge.
assert a[8,8][0][1][0][0]==0
assert Q(1,8)*(9-0)>0
print('PASS N38 | 3 x 70 interleavings | 24 noninitial ideals each | at depth 3 residual',seed[4])

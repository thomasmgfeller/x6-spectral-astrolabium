# SPDX-License-Identifier: Apache-2.0
"""Ganzzahlige Doppelzeilen aus 22-stelligen Zeitmessungen, ohne Zielgewichte."""
from fractions import Fraction as Q
from math import lcm
from uhren import solve,matrix
from vorstudie import original
def vec(x):return '!['+','.join(map(str,x))+']'
def sources(r):
    out=[]
    for n in (25,26):
        q=r.Case(n)
        D=10**22
        t=[Q(round(p*D),D)for p in q.x[:n]]
        A,b,idx=matrix(t,q.c)
        m=len(idx)
        k=lcm(*(z.denominator for row in A+[b] for z in row))
        A=[[int(z*k)for z in row]for row in A]
        b=[int(z*k)for z in b]
        At=[list(map(Q,row))for row in zip(*A)]
        i,j=idx.index(8),idx.index(9)
        u,v=[solve(At,[Q(int(s==h))for s in range(m)])[0]for h in (i,j)]
        den=lcm(*(z.denominator for z in u+v))
        u,v=[[int(z*den)for z in l]for l in (u,v)]
        x=sum(p*z for p,z in zip(u,b))
        y=sum(p*z for p,z in zip(v,b))
        lo=(x-y)*10**6//(x+y)
        assert x>0 and y>0
        out+=[f'-- N{n}, gemeinsame ganzzahlige Skalierung {k}.',
              f'def a{n} : Fin {m} → Fin {m} → ℤ := '+vec([vec(row)for row in A]),
              f'def b{n} : Fin {m} → ℤ := '+vec(b),
              f'def u{n} : Fin {m} → ℤ := '+vec(u),
              f'def v{n} : Fin {m} → ℤ := '+vec(v),
              f'def den{n} : ℤ := {den}',
              f'theorem dual{n} : Valid a{n} b{n} u{n} v{n} den{n} {i} {j} ({lo}) := by\n  unfold Valid\n  decide +kernel',
              f'''theorem contrast{n} (w : Fin {m} → ℝ) (hw : System a{n} b{n} w) :
    ({lo} : ℝ)/1000000 < (w {i}-w {j})/(w {i}+w {j}) ∧
    (w {i}-w {j})/(w {i}+w {j}) < ({lo+1} : ℝ)/1000000 := by
  have e := interval dual{n} hw
  norm_num at e ⊢
  exact e''']
    return '\n\n'.join(out)+'\n'

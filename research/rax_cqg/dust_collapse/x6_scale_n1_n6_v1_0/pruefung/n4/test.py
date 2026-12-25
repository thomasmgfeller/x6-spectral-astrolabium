# SPDX-License-Identifier: Apache-2.0
"""N4. Flux, curvature and incoming momentum for the I1.36 families."""
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise SystemExit("Optimierung ausschalten")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ref"))
from a36.test import box, sym, system, Poly, schalte
from a37rank.test import bounds
from lokal import quelle


def test(s):
    w,F,r,q = box(s)
    D = Q('1941.875')+Q('.875')*sym(-1)
    a = Q('1.5e-9')*sym(-2)
    M = list(schalte('L',Q('1941.875'),s,0)[:3])
    M[2] += (Q('.00635995')+s*Q('.00004045'))*(D-Q('1941.875'))
    e,c,f,t,u,eq,_,sign = system(s,M,D,a,Q(2049),sym(35+s)-3)
    P = sorted(i for i,j in c if j==16)
    assert P == [0,1,2,15] and not quelle(15,D,a)
    J = dict(enumerate(map(Poly,M)))
    J[15] = Poly()
    assert all(set(p)<= {()} for i in P for p in (t[i],u[i]))
    assert all(all(v<0 and v!=-3 for v in k) for p in J.values() for k in p)
    edges = {(i,j):v*(t[j] - u[j]*t[i]) if j in (8,9,10)
             else v*u[j]*(t[j]-t[i]) for (i,j),v in c.items() if i in P}
    def balance(i,A):
        return sum((v for (h,k),v in edges.items() if h==i and k in A),Poly()) - sum(
                   (v for (h,k),v in edges.items() if k==i and h in A),Poly())
    allnodes = set(t)
    residual = {i:balance(i,allnodes)-J[i] for i in P}
    assert all(row in eq for row in residual.values())
    cuts = components = 0
    for mask in range(1<<len(P)):
        A = {j for b,j in enumerate(P) if mask & (1<<b)}
        if any(j in A and i not in A for i,j in c):
            continue
        cuts += 1
        for i in A:
            flow = sum((v for (h,k),v in edges.items() if h==i and k not in A),Poly())
            rhs = J[i]-balance(i,A)
            assert flow-rhs == residual[i]
            assert all(all(v in (-1,-2) for v in key) for key in rhs)
            components += 1
    assert (cuts,components)==(5,10)
    print("past ideals incl. empty",cuts,"| invariant cut components",components)

    # Differentiate with all other fields fixed, then evaluate along the
    # stationary family. At 15 the incoming weight vanishes identically.
    assert not u[15]
    weights = {j:v for (i,j),v in c.items() if i==15 and v}
    assert set(weights)==set([7,16,18,19,21]+list(range(23,e)))
    assert all(j not in P for j in weights)
    left = right = Q(0)
    for j,v in weights.items():
        if j==7:
            assert set(w[j])=={()}
            continue
        d = [-v*y for y in bounds(w[j],F,r,q,-3)]
        left += min(d)
        right += max(d)
    assert Q('-2.4e-7') < left <= right < Q('-2.2e-7')
    print("d_eta H15 x 10^14 in",left*10**14//1,-(-right*10**14//1),
          "| prefix H15 = 0 | outgoing terms",len(weights))

    # F16(z)=A*z^2-2*B*z+C. Slope at chosen root = -2*sqrt(B^2-A*C).
    A = sum(c[i,16] for i in P)
    B = sum(c[i,16]*t[i].get((),Q()) for i in P)
    C = 19+sum(c[i,16]*t[i].get((),Q())**2 for i in P)
    sq = B*B-A*C
    assert sign[16]==-1 and A and Q('.99987')**2<sq<Q('.99988')**2
    lower,upper = bounds(w[16],F,r,q,-3)
    assert lower>0
    print("d_eta P16 x 10^14 in",lower*Q('.99987')*10**14//1,
          -(-upper*Q('.99988')*10**14//1),"| P16/w16 in 0.99987 0.99988")


if __name__ == "__main__":
    for branch in (-1,1):
        test(branch)
    print("PASS N4 | invariant first responses, retrospective second responses | P3 HOLD")

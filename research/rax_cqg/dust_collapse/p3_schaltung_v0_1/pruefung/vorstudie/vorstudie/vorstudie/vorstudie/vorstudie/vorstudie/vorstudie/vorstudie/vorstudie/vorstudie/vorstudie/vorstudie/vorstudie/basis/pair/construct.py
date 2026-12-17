# SPDX-License-Identifier: Apache-2.0
"""Recreate the four finite parameter vectors by fitting five prescribed signals."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "old"))
from modell import Model, D, controls, solve, norm, json

# In units of the quantisation steps, in the order P15-, P17-, P22-, P22+, w4-.
CENTRES = {
    25: (-148608, D("-413071.06"), 841805, -249135, 10668979),
    26: (-147329, D("-408741.10"), 809005, -270272, 10485872),
}

def reconstruct(n, sign):
    model = Model(n)
    a,b,c,d,e = CENTRES[n]
    s = D(sign+"0.499")
    target = [a, b+D("0.71")*s, c-s, d+s, e+s]
    target = [v*step for v,step in zip(target,[D("1e-13")]*4+[D("1e-9")])]
    x,p = model.solve([105,4],cal=True)
    seeds = [x,x]
    for _ in range(16):
        rows, values = [], []
        for i,w in enumerate((2042,2054)):
            x,_ = model.solve(p,w,seeds[i])
            seeds[i] = x
            C,T = model.deriv(x,p,w)
            forces = controls(x)
            for row in ((0,1,3) if i==0 else (3,)):
                rows.append(C[row])
                values.append(forces[row])
            if i==0:
                weight = x[n+4]
                weight_row = T[model.idx.index(n+4)]
        rows.append(weight_row)
        values.append(weight)
        step = [v[0] for v in solve(rows,[[a-b] for a,b in zip(target,values)])]
        if norm(step)<D("1e-60"):
            return [str(v.quantize(D("1e-50"))) for v in p]
        p = [v+u for v,u in zip(p,step)]
    raise ArithmeticError("Newton")
if __name__ == "__main__":
    if not __debug__: raise RuntimeError("Run without -O")
    params = {f"N{n}{sign}":reconstruct(n,sign)
              for n in (25,26) for sign in ("-", "+")}
    assert params == json.loads((HERE/"params.json").read_text())
    print("PASS 4 parameter vectors reconstructed")

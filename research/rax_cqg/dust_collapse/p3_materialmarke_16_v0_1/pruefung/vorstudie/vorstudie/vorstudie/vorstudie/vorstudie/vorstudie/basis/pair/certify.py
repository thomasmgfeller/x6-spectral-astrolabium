# SPDX-License-Identifier: Apache-2.0
"""Constructive counterexamples, checked using the exact #541 certificates."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "old"))
from modell import Model, D, Q, K, controls, norm, json
from zertifikat import one
from erzeugen import raw

def run():
    if not __debug__: raise RuntimeError("Run without -O")
    params = json.loads((HERE / "params.json").read_text())
    w = [2048,2042,2054,2051]
    cases = {}
    proof = {}
    rad = Q("1e-70")
    for n in (25,26):
        q = Model(n)
        packets = []
        for sign in ("-", "+"):
            key = f"N{n}{sign}"
            p = list(map(D, params[key]))
            xs = [q.solve(p, W)[0] for W in w]
            roots = []
            force = []
            for W, x in zip(w, xs, strict=True):
                _, _, P, cert, _ = one(q,x,p,W)
                assert norm(P)+2*K*rad < Q("1e-7")
                roots.append(cert)
                if W in (2042,2054):
                    force.extend(P)
            y = force + [Q(xs[1][n+4])]
            scales = [10**13]*8 + [10**9]
            error = [2*K*rad]*8 + [rad]
            packet = [round(a*b) for a,b in zip(y,scales)]
            slack = [Q(1,2) - abs(a*b-z) - e*b
                     for a,b,z,e in zip(y,scales,packet,error)]
            assert min(slack) > Q("0.000999")
            assert abs(y[-1]*10**8-round(y[-1]*10**8))+rad*10**8<Q(1,2)
            packets.append(packet+[round(y[-1]*10**8)])
            x = xs[-1]
            diff = x[n+9]-x[n+8]
            exact = Q(x[n+9])-Q(x[n+8])
            assert abs(Q(diff)-exact) < Q("1e-85")
            assert (1 if sign=="+" else -1)*exact - 2*rad > Q("2.378e-11")
            cases[key] = dict(n=n,group="Gegenpaar",params=params[key],
                              X=[list(map(str,x)) for x in xs],D=str(diff))
            proof[key] = dict(order=w, roots=roots, D=str(diff), packet=packet,
                              w4_8digits=packets[-1][-1],
                              min_cell_slack_steps_lower="0.000999",
                              D_abs_lower="2.378e-11")
        assert packets[0]==packets[1]
    return {"witness.json": raw(cases), "certificate.json": raw(proof)}
if __name__=="__main__":
    for name,content in run().items():
        path=HERE/name
        if "--generate" in sys.argv: path.write_text(content,encoding="utf8")
        else: assert path.read_bytes()==content.encode("utf8"), name
    print("PASS 2 pairs, 4 histories, 16 certified roots")

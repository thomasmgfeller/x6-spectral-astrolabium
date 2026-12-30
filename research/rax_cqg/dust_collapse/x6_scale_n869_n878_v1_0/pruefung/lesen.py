# SPDX-License-Identifier: Apache-2.0
"""N874–875. Readout bounds from the N872 Cartesian tubes. No sampling."""
from fractions import Fraction as Q
from pathlib import Path
import json


def run():
    if not __debug__:
        raise SystemExit("Run without -O")

    def load(name):
        return json.loads(Path(__file__).with_name(name+".json").read_bytes())

    a, b, ref = map(load, ("schieber", "gegen", "referenz"))
    assert a["counts"] == b["cases"] == {"0":232, "1":48, "2":16}
    assert b["bound_unit"] == "1e-10"
    l, H = Q("0.005"), Q("0.010")
    # Frame 20 and frame 40 enclosures of the W increment.
    left = max(Q(p["C"]["frames"][1][2][1]) for p in a["profiles"])
    right = min(Q(p["C"]["frames"][3][2][0]) for p in a["profiles"])
    assert left < Q("0.0005") < right

    # Boxes in gegen.solve. All bounds allow independent coordinate errors.
    eps, eta = Q("1e-6"), Q("1e-5")
    E = eps + H*eta
    radii = dict(X=Q(".025"), Z=Q(".015"), U=Q(".0001"),
                 V=Q(".0001"), W=Q(".002"))
    acc = dict(X=338, Z=215, U=Q("1.52"), V=Q(".913"), W=33)
    spare = {k:radii[k] - E - H*H*acc[k]/2 for k in radii}
    assert min(spare.values()) > 0
    unit = Q(b["bound_unit"])
    for i, p in b["profiles"].items():
        assert 14 < p["RW"][0]*unit <= p["RW"][1]*unit < acc["W"]
        zlo,zhi = (q*unit for q in p["RZ"])
        assert (-215 < zlo <= zhi < -73 if i=="0" else 73 < zlo <= zhi < 215)
        for k in ("X","U","V"):
            assert unit*p["abs_R"+k+"_upper"] < acc[k]*(1000 if k=="V" else 1)
        assert p["peak_upper"]*unit < 22325
    zlower = 73*l*l/2-E
    assert zlower > Q("0.0005")

    # Four output coordinates (W, u1, u2, u3), unequal starts allowed.
    h = Q(".02")+radii["W"]+radii["U"]
    g = Q(".05")+radii["W"]+radii["Z"]
    mmin = Q("68.5")-8*g*g
    assert Q("68.5")+3*h*h < 69
    f = 3*h+8*g
    # Use f<=.61 (simple absolute sum) in the following norm bounds.
    assert f < Q(".61")
    D = B = 560
    assert 8*69+2*f*f+6*h*f < D and 2*69+(2*f+6*h)*h < D
    assert 8*69+16*g*f < B and 16*g*h < B
    assert 8*mmin-16*g*f > 547
    # C, synchronized W-only incremental reader.
    rho = D*H**2/2
    assert rho < 1
    S0 = E*(1+B*H**2/2)/(1-rho)
    S4 = Q(B*acc["Z"],24)/(1-rho)
    signal = (Q(547*73,24)-D*S4*H**2/30)*l**4 - eta*H - (B*E+D*S0)*H**2/2
    assert signal > Q("8.70e-7")
    error = Q(ref["total_error_limit"])
    assert signal - error > Q("2e-7")

    # Additional local momentum channel. J = p^2/2 - a0 * measured W increment.
    a0 = (Q("68.5")+3*Q(".02")**2-8*Q(".05")**2)*Q(".34")
    K = 547*73 - D*acc["W"]
    J0 = 14*K*l**4/8
    drift = (B+D)*E
    scale = (B*acc["Z"]+D*acc["W"])*H**2/2
    J = J0 - drift*acc["W"]*H**2/2 - eta*H*(drift+scale) - eta**2/2
    ep, ew, er = Q("1e-5"), Q("1e-7"), Q("1e-8")
    measurement = (acc["W"]*H+eta)*ep + ep**2/2 + a0*ew + er
    assert J-measurement > Q("1.50e-5")
    return dict(common_increment_interval=[str(left),str(right)],
                cases=b["cases"], position_error=str(eps), speed_error=str(eta),
                box_margin={k:str(v) for k,v in spare.items()},
                Z_signed_lower=str(zlower), W_signed_lower=str(signal),
                W_after_measurement=str(signal-error), J_accel=str(a0),
                J_nominal_lower=str(J0), J_perturbed_lower=str(J),
                J_measurement_error=str(measurement), J_after_measurement=str(J-measurement))


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))

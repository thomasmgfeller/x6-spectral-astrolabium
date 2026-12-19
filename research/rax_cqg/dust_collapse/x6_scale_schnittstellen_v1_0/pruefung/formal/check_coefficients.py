# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Polynomkontrolle zu A7Six.lean. Führt kein Lean aus."""
import sympy as sp


def run():
    s, t, a, b = sp.symbols("s t a b")
    v = sp.symbols("d8 d9 d10 w8 w9 w10")
    d8, d9, d10, w8, w9, w10 = v
    t11, t12, t13, t14, t18, t7 = sp.symbols("t11 t12 t13 t14 t18 t7")
    h11 = -8*d8 - t11*(-8*w8)
    dA, wA = 16*d8 - 8*d9, 16*w8 - 8*w9
    dB, wB = -9*d8 + 16*d9 - 8*d10, -9*w8 + 16*w9 - 8*w10
    h7 = d8 - 9*d9 + 16*d10 - t7*(w8 - 9*w9 + 16*w10)
    rows = (h11, dA-t12*wA, dA-t13*wA, dB-t14*wB, dB-t18*wB, h7)
    det = sp.factor(sp.Matrix(rows).jacobian(v).det())
    checks = [
        det + 950272*(t13-t12)*(t18-t14)*(t7-t11),
        (a-t*b) - (a-s*b) - (s-t)*b,
        -h11/8 - (d8-t11*w8),
        h7/29 + 23*dA/232 + 2*dB/29 - 23*t7*wA/232 - 2*t7*wB/29 - (d8-t7*w8),
        2*d8 - dA/8 - d9,
        2*w8 - wA/8 - w9,
        -9*d8/8 + 2*d9 - dB/8 - d10,
        -9*w8/8 + 2*w9 - wB/8 - w10,
    ]
    for index, residual in enumerate(checks):
        if sp.expand(residual) != 0:
            raise ArithmeticError(f"Prüfung {index} fehlgeschlagen")
    return {"SymPy": sp.__version__, "Identitaeten": 7,
            "Determinante": str(det), "Lean": "UNGEPRÜFT"}


if __name__ == "__main__":
    print(run())

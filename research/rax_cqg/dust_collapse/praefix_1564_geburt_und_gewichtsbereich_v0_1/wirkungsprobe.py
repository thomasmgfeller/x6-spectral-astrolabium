"""Geerbte Feldwirkung auf einer vom neuen Geburtskern tatsächlich erreichten Ordnung."""
from fractions import Fraction
from pathlib import Path
import json
import sys

from transport import PARENT, TIP, bitids, folge, vergleich_archiv


def probe(zwei, vier):
    sys.path[:0] = [str(zwei), str(vier)]
    import two_event as fach

    with fach.upstream() as (prior, rand, geom):
        gemeinsam = vergleich_archiv(vier, prior["branches"])
        _, kandidaten = fach.candidates(prior, rand, geom)
        erlaubt = []
        for key, kanten, _, _ in kandidaten:
            if any(i >= 5 and j < 5 for i, j in kanten):
                continue
            d, e = [sum(1 << i for i, j in kanten if j == v) for v in (5, 6)]
            if gemeinsam[d, e][1] == key[1] == gemeinsam[e, d][1]:
                erlaubt.append((key, kanten, d, e))
        key, kanten, d, e = min(erlaubt, key=lambda row: row[0])
        _, typ, a, b, ca, cb = key
        assert (5, 6) not in kanten and (6, 5) not in kanten
        h, gewichte, f4 = fach.full_geometry(kanten)
        zwischen = {}
        for v, code in ((13, ca), (14, cb)):
            _, bi, gi = rand.geometry_for(code, 6)
            if v == 14:
                bi = {(14 if i == 13 else i, 14 if j == 13 else j):w for (i,j),w in bi.items()}
            zwischen[v] = bi, gi
        skalar = fach.scalar_check(h, rand, geom)
        uhr = fach.check_clocks(gewichte, f4, zwischen)
        assert skalar["raw_two_orders_and_direct_match"] and skalar["outer_kernel_determinant_and_phase_match"]
        assert len(uhr) == 8 and all(row["max_absolute_order_difference"] < 1e-12 for row in uhr)
        anteile = {}
        for p in (Fraction(1,3), Fraction(2,3)):
            pr = sum(prob for tip in TIP for (d1,d2,m,k),prob in folge(PARENT,tip,p).items()
                     if (d1,d2) == (d,e)) / len(TIP)
            assert pr > 0
            anteile[str(p)] = str(pr)
        return dict(gemeinsame_markierte_Diamanten=len(erlaubt), Endtyp=typ,
                    N14_Endtypen=[a,b], N14_Codes=[ca,cb], alte_Vorfahren=[bitids(d,5),bitids(e,5)],
                    F4_N13=prior["independent_bare_parent_F4"],F4_N14=[zwischen[v][1] for v in (13,14)],
                    F4_N15=f4, Jacobi=skalar["chart_delta_inverse_abs_jacobian"],
                    direkte_und_beide_Skalarreduktionen_gleich=True,Uhr_Dichte_Vergleiche=len(uhr),
                    absolute_Quadraturabweichung_unter="1e-12",Wahrscheinlichkeit_einer_Geburtsreihenfolge=anteile)


if __name__ == "__main__":
    print(json.dumps(probe(Path.cwd(), Path(sys.argv[1]))))

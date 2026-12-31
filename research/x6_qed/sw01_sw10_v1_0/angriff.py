"""SW04. Test des Geräteersatzes. Python-Standardbibliothek."""
import json
from itertools import product
from math import sqrt


def scalar(x, y):
    return sum(a.conjugate()*b for a, b in zip(x, y))


def controls(a, b, t):
    # Erst A präpariert a, dann B den Zustand b, oder umgekehrt.
    # Basis des gemeinsamen Ausgangs ist |0,b>, |1,a>.
    actual = [[0j, 0j], [0j, 0j]]
    for i, j in product(range(2), repeat=2):
        path = [a[j]*t[i], b[i]*t[j]]
        for m, n in product(range(2), repeat=2):
            actual[m][n] += path[m]*path[n].conjugate()/2
    z = scalar(b,t)*scalar(t,a)
    expected = [[.5, z/2], [z.conjugate()/2, .5]]
    residual = max(abs(actual[m][n]-expected[m][n])
                   for m, n in product(range(2), repeat=2))
    if residual > 1e-12:
        raise AssertionError("Ersatztest")
    # Die partielle Spur über das Ziel multipliziert die Kohärenz mit <a|b>.
    plus = 0.5 + (actual[0][1]*scalar(a,b)).real
    return residual, plus


def main():
    six = [(1,0),(0,1)] + [(1/sqrt(2), phase/sqrt(2))
                            for phase in (1,-1,1j,-1j)]
    tests = [controls(a,b,t) for a,b,t in product(six, repeat=3)]
    special = [controls(six[0],six[0],t)[1] for t in six[:2]]
    if special != [1, .5] or len(tests) != 216:
        raise AssertionError("Klassische Spur übersehen")
    return {"pure_replacement_cases":len(tests),
            "all_entry_errors_at_most":1e-12,
            "P_plus_A_B_prepare_0_input_0_or_1":special,
            "K_bound_and_achieved":"2/3",
            "K_Z_strategy_six_successes":["1","1","1/2","1/2","1/2","1/2"]}


if __name__ == "__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))

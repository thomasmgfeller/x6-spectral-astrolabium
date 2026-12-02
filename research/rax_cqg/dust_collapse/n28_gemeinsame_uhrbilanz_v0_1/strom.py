"""Two rational enclosures of a signed sum of free clock balances."""
from fractions import Fraction
from quellen.n23_modell import COLLAR, ZERO
from system_n25 import B, FREE25, POS25, I

FREE = (*FREE25, 25, 26, 27)
C, D = 26, 27
COLUMNS = ("Rand", *POS25, C, D, "c_a", "c_x", "d_a", "d_x", "d_v")
STRICT = ("Rand", *POS25, C, D)
GAPS = {C: ("c_a", "c_x"), D: ("d_a", "d_x", "d_v")}


def zero_columns():
    return {column: I() for column in COLUMNS}


def balance_matrix(kernel, times, boundary, lower):
    """Form G_i first. Columns multiply positive weights or nonnegative products."""
    matrix = {site: zero_columns() for site in FREE}
    for (i, j), coupling in kernel.items():
        if j in ZERO or j == 25:
            continue
        if j < C:
            if j in COLLAR:
                entries = {"Rand": coupling * (times[j] - times[i]) * boundary[j]}
            else:
                entries = {j: coupling * (times[j] - times[i])}
        else:
            base = times[B] - times[i] if i < B else I()
            entries = {}
            for gap in range(max(0, i-B), j-B):
                base += lower[gap]
                entries[GAPS[j][gap]] = coupling
            entries[j] = coupling * base
        for column, coefficient in entries.items():
            if i in matrix:
                matrix[i][column] += coefficient
            if j in matrix:
                matrix[j][column] -= coefficient
    return matrix


def via_rows(kernel, times, boundary, lower, phi):
    matrix = balance_matrix(kernel, times, boundary, lower)
    return {col: sum((weight*matrix[i][col] for i,weight in phi.items()), I())
            for col in COLUMNS}


def via_edges(kernel, times, boundary, lower, phi):
    """First contract the incidence matrix with phi, then group by receiver."""
    out = zero_columns()
    epoch = {B: (), 25:(0,), 26:(0,1), 27:(0,1,2)}
    for (i,j), k in kernel.items():
        if j in ZERO or j == 25:
            continue
        signed = (phi.get(i, 0) - phi.get(j, 0)) * k
        if not signed.l and not signed.h:
            continue
        if j in (C,D):
            # Start from the common reference Y_b. Gaps shared by both sites cancel.
            indices = set(epoch[j]) - set(epoch.get(i, ()))
            constant = times[B] - times[i] if i < B else I()
            out[j] += signed * (constant + sum(lower[q] for q in indices))
            for q in indices:
                out[GAPS[j][q]] += signed
        else:
            contribution = signed * (times[j] - times[i])
            if j in COLLAR:
                out["Rand"] += contribution * boundary[j]
            else:
                out[j] += contribution
    return out


def check_at_point(edges, times, boundary, lower, phi, forms):
    """Evaluate the unexpanded G on exact interior values, including old empty sites."""
    y = [v.mid() for v in times]
    gaps = [v + Fraction(i, 7) for i,v in enumerate(lower, start=1)]
    for value in gaps:
        y.append(y[-1]+value)
    weights = {j:Fraction(j+2,11) for j in (*POS25, C, D)}
    weights.update({j:v.mid() for j,v in boundary.items()})
    residual = [Fraction(0) for _ in y]
    for (i,j), k in edges.items():
        current = k.mid()*weights.get(j,0)*(y[j]-y[i])
        residual[i] += current
        residual[j] -= current
    lhs = sum(v*residual[i] for i,v in phi.items())
    variables = {"Rand":1, **{j:weights[j] for j in (*POS25,C,D)}}
    for j in (C,D):
        for q,col in enumerate(GAPS[j]):
            variables[col] = weights[j]*(gaps[q]-lower[q])
    for form in forms:
        value = sum((form[col]*variables[col] for col in COLUMNS), I())
        assert value.l <= lhs <= value.h


def prove(edges, times, boundary, lower, phi):
    assert set(phi) <= set(FREE)
    first = via_rows(edges,times,boundary,lower,phi)
    second = via_edges(edges,times,boundary,lower,phi)
    check_at_point(edges,times,boundary,lower,phi,(first,second))
    witnesses = {}
    for name, form in (("Uhrzeilen",first),("Kanten",second)):
        assert all(form[col].l >= 0 for col in COLUMNS)
        positive = [col for col in STRICT if form[col].l > 0]
        assert positive, "a strictly positive term is required, including fixed boundary terms"
        norm = sum(abs(k) for k in phi.values())
        residual_floor = form["Rand"].l / norm
        assert residual_floor > Fraction(3, 12500)
        witnesses[name] = {"Phi_Einsnorm": norm, "Max_Absolut_G_unten": str(residual_floor),
                           "Untere_Schranken":{str(col):str(form[col].l) for col in COLUMNS},
                           "Strikt_positive_Spalten": list(map(str,positive))}
    return witnesses

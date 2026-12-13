#!/usr/bin/env python3
"""Exakte Variationskontrollen eines endlichen kausalen Antwortfunktionals.

Dieses Modul prueft algebraische Identitaeten und gezielte Gegenbeispiele.
Es leitet keine mikroskopische In-In-Theorie und keine Staubdynamik her.
Ohne Option wird Variationsregister.json erzeugt; --check prueft es unveraendert.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import tempfile

import sympy as sp


SCHEMA = "x6.retardierte_quellenantwort.variationsregister.v0.1"
DEFAULT_REGISTER = Path(__file__).resolve().with_name("Variationsregister.json")


def _zero(expression: sp.Expr | sp.MatrixBase) -> bool:
    if isinstance(expression, sp.MatrixBase):
        return all(sp.simplify(value) == 0 for value in expression)
    return sp.simplify(expression) == 0


def _matrix_strings(matrix: sp.MatrixBase) -> list[list[str]]:
    return [[sp.sstr(sp.expand(matrix[i, j])) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def _vector_strings(vector: sp.MatrixBase) -> list[str]:
    return [sp.sstr(sp.expand(value)) for value in vector]


def _gradient(expression: sp.Expr, variables: sp.MatrixBase) -> sp.Matrix:
    return sp.Matrix([sp.diff(expression, variable) for variable in variables])


def compute_report() -> dict:
    """Return a deterministic JSON-compatible report; fail on a broken identity.

    The fixture is the five-element chain 0<1<2<3<4 with the normalized
    four-dimensional Benincasa--Dowker layer coefficients.  Event 0 is
    prescribed initial data and is excluded from the variation domain.
    """
    checks: list[dict] = []

    def record(identifier: str, condition: bool, explanation: str,
               evidence: dict | None = None) -> None:
        if not bool(condition):
            raise AssertionError(f"{identifier}: {explanation}")
        item = {"id": identifier, "status": "PASS", "statement": explanation}
        if evidence is not None:
            item["evidence"] = evidence
        checks.append(item)

    # An explicit fixture, not an operator builder shared with the main solver.
    # n(x,y) counts strictly intervening elements: the coefficients start at n=0.
    operator = sp.Matrix([
        [-1, 0, 0, 0, 0],
        [1, -1, 0, 0, 0],
        [-9, 1, -1, 0, 0],
        [16, -9, 1, -1, 0],
        [-8, 16, -9, 1, -1],
    ])
    initial_indices, free_indices = [0], [1, 2, 3, 4]
    aff = operator.extract(free_indices, free_indices)
    afi = operator.extract(free_indices, initial_indices)
    # Exact positive weights test the weighted adjoint, not only B^T at W=I.
    weights = sp.diag(1, 2, 3, 5)
    r = sp.Matrix(sp.symbols("r1:5", real=True))
    a = sp.Matrix(sp.symbols("a1:5", real=True))
    j = sp.Matrix(sp.symbols("j1:5", real=True))
    f = sp.Matrix([sp.Symbol("f0", real=True)])
    physical_limit = dict.fromkeys(a, sp.Integer(0))
    residual = aff * r + afi * f - j
    action = sp.expand((a.T * weights * residual)[0])
    grad_a = _gradient(action, a)
    grad_r = _gradient(action, r)
    record("RESPONSE_GRADIENT", _zero(grad_a - weights * residual),
           "Variation nach dem Differenzfeld liefert exakt W_F(A_FF r+A_FI f-j).",
           {"gradient_a": _vector_strings(grad_a)})
    record("ADJOINT_AUXILIARY_GRADIENT", _zero(grad_r - aff.T * weights * a),
           "Der adjungierte Operator bleibt im Hilfsfeldsektor vorhanden.",
           {"gradient_r": _vector_strings(grad_r)})
    record("PHYSICAL_LIMIT_AFTER_VARIATION",
           _zero(grad_r.subs(physical_limit))
           and _zero(grad_a.subs(physical_limit) - weights * residual),
           "Nach der Variation setzt a=0 nur die Hilfsfeldgleichung identisch null.")
    record("PREMATURE_PHYSICAL_LIMIT_LOSES_EQUATION",
           _zero(_gradient(action.subs(physical_limit), r))
           and not _zero(grad_a.subs(physical_limit)),
           "a=0 vor der Variation ergibt die Nullfunktion und verliert die Feldgleichung.")

    solution = aff.inv() * (j - afi * f)
    substitution = dict(zip(r, solution)) | physical_limit
    record("EXACT_STATIONARY_SOLUTION",
           aff.det() != 0 and weights.det() != 0
           and _zero(grad_a.subs(substitution, simultaneous=True))
           and _zero(grad_r.subs(substitution, simultaneous=True)),
           "Bei den festgelegten Anfangsdaten ist r=A_FF^(-1)(j-A_FI f), a=0 die eindeutige stationaere Loesung.",
           {"det_A_FF": sp.sstr(aff.det()), "det_W_F": sp.sstr(weights.det()),
            "det_auxiliary_operator": sp.sstr((aff.T * weights).det()),
            "field_solution": _vector_strings(solution),
            "initial_data_varied": False})

    effective_source = j - afi * f

    def one_copy(z: sp.MatrixBase) -> sp.Expr:
        return (z.T * weights * aff * z)[0] / 2 - (z.T * weights * effective_source)[0]

    naive = sp.expand(one_copy(r + a / 2) - one_copy(r - a / 2))
    naive_grad_a = _gradient(naive, a)
    symmetrized = (weights * aff + aff.T * weights) / 2
    expected_naive = symmetrized * r - weights * effective_source
    future_derivatives = [sp.diff(naive_grad_a[0], variable) for variable in r[1:]]
    record("NAIVE_DOUBLING_EXPECTED_COUNTEREXAMPLE",
           _zero(naive_grad_a - expected_naive)
           and not _zero(naive_grad_a - grad_a)
           and any(value != 0 for value in future_derivatives),
           "Die blosse Differenz zweier Einfeldwirkungen bleibt symmetrisiert und enthaelt Zukunftswerte; dies ist ein erwarteter Gegenbefund.",
           {"first_naive_equation": sp.sstr(sp.expand(naive_grad_a[0])),
            "derivatives_wrt_future_fields": [sp.sstr(value) for value in future_derivatives],
            "first_retarded_equation": sp.sstr(sp.expand(grad_a[0]))})

    cross_term = (a.T * (weights * aff - aff.T * weights) * r)[0] / 2
    record("REQUIRED_CROSS_TERM_IDENTITY", _zero(naive + cross_term - action),
           "Ein ausdruecklicher Kreuzterm reproduziert die Antwortwirkung algebraisch; seine physikalische Herleitung ist damit nicht erbracht.")

    # This is a current-dependence toy, not a proposed dust interaction law.
    u, lam, kappa, h, j0 = sp.symbols("u lambda kappa h j0", real=True)
    toy_current = j0 + kappa * u + lam * u**2
    toy_residual = -u + h - toy_current
    diagonal = sp.diff(toy_residual, u)
    current_toy = {h: 1, j0: 0, kappa: 0}
    two_roots = [(-1 - sp.sqrt(5)) / 2, (-1 + sp.sqrt(5)) / 2]
    two_root_residual = toy_residual.subs(current_toy | {lam: 1})
    no_real_residual = toy_residual.subs(current_toy | {lam: -1})
    record("CURRENT_FEEDBACK_CHANGES_JACOBIAN",
           _zero(diagonal - (-1 - kappa - 2 * lam * u))
           and diagonal.subs({kappa: -1, lam: 0}) == 0,
           "Abhaengigkeit der Quelle vom aktuellen Feld kann die nichtverschwindende Grunddiagonale aufheben.",
           {"source": sp.sstr(toy_current), "residual": sp.sstr(toy_residual),
            "jacobian_diagonal": sp.sstr(diagonal),
            "vanishing_diagonal_example": {"kappa": -1, "lambda": 0}})
    record("NONLINEAR_CURRENT_FEEDBACK_NONUNIQUENESS",
           all(_zero(two_root_residual.subs(u, root)) for root in two_roots)
           and two_roots[0] != two_roots[1]
           and sp.discriminant(no_real_residual, u) < 0,
           "Das eindimensionale Spielmodell hat bei lambda=1 zwei reelle Loesungen und bei lambda=-1 keine reelle Loesung.",
           {"fixed_parameters": {"h": 1, "j0": 0, "kappa": 0},
            "lambda_1_real_roots": [sp.sstr(root) for root in two_roots],
            "lambda_minus_1_discriminant": sp.sstr(sp.discriminant(no_real_residual, u)),
            "physical_dust_interpretation": "NONE"})

    past_fields = sp.Matrix(sp.symbols("u1 u2", real=True))
    past_operator = sp.Matrix([[-1, 0], [1, -1]])
    past_source = sp.Matrix([j[0], j[1] + lam * past_fields[0]**2])
    past_jacobian = (past_operator * past_fields - past_source).jacobian(past_fields)
    record("STRICT_PAST_FEEDBACK_PRESERVES_DIAGONAL",
           past_jacobian[0, 0] == -1 and past_jacobian[1, 1] == -1
           and past_jacobian[0, 1] == 0 and past_jacobian.det() == 1,
           "Die kontrastierende Quelle nur aus strikt vergangenen Feldwerten behaelt in diesem Spielmodell die kausale Diagonale.",
           {"jacobian": _matrix_strings(past_jacobian)})

    q = sp.Symbol("q", real=True)
    geometry_perturbation = sp.zeros(4)
    geometry_perturbation[2, 0] = 1
    q_operator = aff + q * geometry_perturbation
    q_source = j + q * sp.Matrix([1, 0, 0, 0])
    q_action = (a.T * weights * (q_operator * r + afi * f - q_source))[0]
    geometry_gradient = sp.diff(q_action, q)
    record("NO_GEOMETRY_EQUATION_FROM_PHYSICAL_RESPONSE_VALUE",
           not _zero(geometry_gradient)
           and _zero(geometry_gradient.subs(physical_limit)),
           "Die Variation der reinen Antwortwirkung nach einem Geometrieparameter verschwindet bei a=0 und liefert allein keine Rueckwirkungsgleichung.",
           {"geometry_gradient_before_limit": sp.sstr(geometry_gradient),
            "geometry_gradient_at_physical_limit": "0"})

    physical_action = action.subs(physical_limit)
    record("NO_BIRTH_PHASE_FROM_PHYSICAL_RESPONSE_VALUE",
           physical_action == 0 and sp.exp(sp.I * physical_action) == 1,
           "Der physikalische Wert der Antwortwirkung ist null; sein Exponential ist eins und liefert kein nichttriviales Geburtsgewicht.",
           {"S_at_a_0": "0", "exp_iS_at_a_0": "1"})
    record("NECESSARY_DOUBLED_ACTION_REALITY_IDENTITIES",
           _zero(action.subs(physical_limit))
           and _zero(sp.conjugate(action) + action.subs({variable: -variable for variable in a}, simultaneous=True))
           and sp.simplify(sp.im(action)) == 0,
           "Der reelle deterministische Ansatz erfuellt notwendige algebraische Verdopplungsidentitaeten; das ist kein mikroskopischer In-In-Nachweis.",
           {"S_r_0": "0", "imaginary_part": "0",
            "noise_kernel": "NOT_SPECIFIED", "microscopic_derivation": "NOT_ESTABLISHED"})

    return {
        "schema": SCHEMA,
        "mathematical_checks_status": "PASS",
        "mathematical_check_count": len(checks),
        "scope": "Exakte endliche Antwortfeld-Algebra auf festem Kettenposet mit externen Quellen und festgehaltenen Anfangsdaten.",
        "fixture": {
            "poset": "0 < 1 < 2 < 3 < 4",
            "operator_convention": "A=(sqrt(6)*ell^2/4)*B_4; j=(sqrt(6)*ell^2/4)*J",
            "diagonal": -1,
            "strict_interval_layer_coefficients": [1, -9, 16, -8],
            "initial_ideal": initial_indices,
            "free_events": free_indices,
            "A": _matrix_strings(operator),
            "A_FF": _matrix_strings(aff),
            "A_FI": _matrix_strings(afi),
            "W_F": _matrix_strings(weights),
            "W_interpretation": "Positive exakte Testgewichte, keine hergeleitete physikalische Volumenrekonstruktion.",
        },
        "checks": checks,
        "scientific_limits": {
            "microscopic_in_in_theory": "NOT_ESTABLISHED",
            "quantum_state_and_noise": "NOT_SPECIFIED",
            "dust_equations": "NOT_IMPLEMENTED",
            "dust_geometry_backreaction": "NOT_DERIVED",
            "growth_transition_weights": "NOT_DERIVED",
            "continuum_limit": "NOT_TESTED",
            "P3": "NOT_RUN",
            "previous_stationary_inconsistencies": "NOT_RESOLVED_BY_THIS_TEST",
        },
        "sources": [
            {"authors": "Benincasa; Dowker", "url": "https://arxiv.org/abs/1001.2725",
             "role": "Normalisierter vierdimensionaler Schichtoperator; hier nur endliche algebraische Testkonvention."},
            {"authors": "Galley", "url": "https://arxiv.org/abs/1210.2745",
             "role": "Problem der symmetrisierten Einfeldwirkung und Variationsprinzip mit verdoppelten Freiheitsgraden."},
            {"authors": "Galley; Tsang; Stein", "url": "https://arxiv.org/abs/1412.3082",
             "role": "Nichtkonservative Variationsprinzipien und die zusaetzliche mikroskopische Herleitung im klassischen Grenzfall."},
            {"authors": "Crossley; Glorioso; Liu", "url": "https://arxiv.org/abs/1511.03646",
             "role": "Normierung, Realitaet, Positivitaet und Fluktuationen einer effektiven Schwinger-Keldysh-Theorie."},
            {"authors": "Brown; Kuchar", "url": "https://arxiv.org/abs/gr-qc/9409001",
             "role": "Kontinuumsziel fuer Staubstrom, Normierung und gekoppelte Dynamik; nicht durch diese Kontrolle diskret hergeleitet."},
        ],
    }


def _render(report: dict) -> str:
    return json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Register exakt vergleichen, ohne es zu veraendern.")
    parser.add_argument("--output", type=Path, default=DEFAULT_REGISTER,
                        help="Registerpfad; Standard liegt neben diesem Skript.")
    args = parser.parse_args(argv)
    report = compute_report()
    rendered = _render(report)
    target = args.output.resolve()
    if args.check:
        if not target.is_file():
            print(json.dumps({"status": "FAIL", "reason": "REGISTER_MISSING", "path": str(target)}, ensure_ascii=False))
            return 1
        if target.read_text(encoding="utf-8") != rendered:
            print(json.dumps({"status": "FAIL", "reason": "REGISTER_DIFFERS", "path": str(target)}, ensure_ascii=False))
            return 1
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=target.parent,
                                         prefix=target.name + ".", suffix=".tmp", delete=False) as handle:
            handle.write(rendered)
            temporary = Path(handle.name)
        temporary.replace(target)
    print(json.dumps({"status": "PASS", "mode": "check" if args.check else "write",
                      "checks": report["mathematical_check_count"],
                      "scope": "finite_symbolic_variation_only", "path": str(target)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

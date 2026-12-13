"""Exact boundary/mask audit for the two explicitly distinguished kernels.

The two source plans are fixed inputs.  No sibling audit is imported.  Only
Randregister.json and RAND.md are written, unless --check requests read-only
byte comparison.  No stationary solution or additional contact is selected.
"""
from __future__ import annotations

import argparse
import ast
from fractions import Fraction
import gzip
from hashlib import sha1, sha256
import json
from pathlib import Path

import sympy as s


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PIN = "e02a0df9b43ae70808d640923b0e4f65336d8b6c"
PLAN = "46725d5c790eea029d9d3b91144810a08fb29f2369691ee3e723c160bf3901a7"
ADDENDUM = "4046553037524930120435a8eeac4b1350eb73f3575d7fab9c1d70ea66cc2554"
F_T = [4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
F_W = [4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21]
H_T = [0, 1, 2, 3, 7, 8, 9, 10]
ATOMS = [15, 17, 20, 22]
SPECIAL = {
    (15, 16): s.Rational(99999999999, 100000000000),
    (16, 18): s.Rational(99999999999, 100000000000),
    (17, 18): s.Rational(99999999999, 100000000000),
    (18, 7): s.Rational(99999999999, 100000000000),
    (22, 7): -s.Rational(81, 8),
    (22, 21): s.Integer(101),
}


def eq(left, right=0):
    assert s.expand(left - right) == 0, (left, right)


def expr(value):
    return s.sstr(s.factor(value))


def source_data():
    plans = {"Pruefplan.md": PLAN, "Pruefplan_Nachtrag.md": ADDENDUM}
    for path, expected in plans.items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == expected, path
    provenance = json.loads((ROOT / "Quellen.json").read_text(encoding="utf-8"))
    assert provenance["commit"] == PIN and len(provenance["files"]) == 11
    verified = {}
    for entry in provenance["files"]:
        path = ROOT / entry["local"]
        assert not path.is_symlink()
        raw = path.read_bytes()
        assert len(raw) == entry["bytes"]
        assert sha256(raw).hexdigest() == entry["sha256"]
        assert sha1(("blob " + str(len(raw)) + "\0").encode() + raw).hexdigest() == entry["git_blob_sha1"]
        verified[entry["local"]] = entry["sha256"]
    snapshot = json.loads(gzip.decompress((ROOT / "quellen/Stationaritaetsdaten.json.gz").read_bytes()))
    native = json.loads((ROOT / "quellen/wirkung_contract.json").read_text(encoding="utf-8"))
    boundary = json.loads((ROOT / "quellen/rand_contract.json").read_text(encoding="utf-8"))
    assert native["parameters"]["direct_dust_scalar_coupling"] == 0
    assert "unmodified unsmoothed 4D BD" in native["action"]["B"]
    assert boundary["classical_results"]["boundary_relation_is_evolution_map"] is False
    assert boundary["conditional_reduction"]["fixed_extra_data"] == ["t_star", "w_star"]
    assert not boundary["claims"]["physical_preparation_derived"]
    assert not boundary["claims"]["physical_hamiltonian_derived"]
    return snapshot, native, boundary, verified


def original_dust_action():
    """Use only the original local algebra functions, without missing adapters."""
    path = ROOT / "quellen/wirkung_model.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    wanted = {"_real_finite", "gamma", "dust_action"}
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in wanted]
    assert {node.name for node in nodes} == wanted
    namespace = {"s": s}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), "exec"), namespace)
    return namespace["dust_action"]


def order_and_kernels(snapshot, n):
    pairs = [tuple(pair) for pair in snapshot["old_orders"][str(n)]]
    relation = set(pairs)
    assert len(relation) == len(pairs)
    assert all(0 <= y < n and 0 <= x < n and x != y for y, x in relation)
    assert all((x, y) not in relation for y, x in relation)
    assert all((y, z) in relation for y, x in relation for u, z in relation if u == x)
    pure = {}
    sizes = {}
    for y, x in relation:
        size = sum((y, z) in relation and (z, x) in relation for z in range(n))
        sizes[y, x] = size
        coefficient = (1, -9, 16, -8)[size] if size < 4 else 0
        if coefficient:
            pure[y, x] = s.Integer(coefficient)
    archived = {}
    for y, x, coefficient in snapshot["old_coefficients"][str(n)]:
        assert (y, x) in relation and (y, x) not in archived
        value = s.Rational(coefficient)
        assert value != 0
        archived[y, x] = value
    differences = {}
    for pair in relation:
        if archived.get(pair, 0) != pure.get(pair, 0):
            assert sizes[pair] == 0
            differences[pair] = archived.get(pair, 0)
    assert differences == SPECIAL
    return relation, {"pure_BD": pure, "archived_pairs": archived}, sizes


def pair_action(n, coefficients, T, W, a):
    return -sum(W[:n]) / 2 - a * sum(
        W[x] * c * (T[x] - T[y]) ** 2 for (y, x), c in coefficients.items()
    ) / 4


def compute():
    assert s.__version__ == "1.14.0", "Use the declared SymPy 1.14.0 environment"
    snapshot, native, boundary, sources = source_data()
    assert snapshot["free_clock_sites_N23"] == F_T
    assert snapshot["free_weight_sites_N23"] == F_W
    assert sorted(set(range(23)) - set(F_T)) == H_T
    assert snapshot["additional_free_sites_N25_N26"] == "range(23,n-1), for both old clocks and weights; terminal fixed"
    assert snapshot["density_constant"] == 19
    for label in ("N23_heavy", "N23_light"):
        weights = snapshot["states"][label]["w"]
        zeros = [k for k, interval in enumerate(weights) if list(map(Fraction, interval)) == [0, 0]]
        assert zeros == ATOMS
        assert all(Fraction(weights[k][0]) > 0 for k in F_W)
    assert set(ATOMS) <= set(F_T) and not set(ATOMS) & set(F_W)

    a = s.Symbol("a", positive=True)
    T = s.symbols("T0:26", real=True)
    Y = s.symbols("y0:26", real=True)
    W = s.symbols("w0:26", nonnegative=True)
    native_action = original_dust_action()
    orders, kernels, actions, action_meta, corrections = {}, {}, {}, {}, {}
    comparison_rows = []
    for n in (23, 25, 26):
        orders[n], kernels[n], sizes = order_and_kernels(snapshot, n)
        for pair in sorted(SPECIAL):
            y, x = pair
            comparison_rows.append({"order": n, "past": y, "future": x,
                                    "open_interval_size": sizes[pair], "pure_BD": "1",
                                    "archived_pairs": str(SPECIAL[pair]),
                                    "archived_minus_pure": str(SPECIAL[pair] - 1)})
        actions[n], action_meta[n] = {}, {}
        for variant, coefficients in kernels[n].items():
            B = -a * s.eye(n)
            for (y, x), c in coefficients.items():
                B[x, y] = a * c
            full = native_action(B, T[:n], W[:n])
            eq(full, pair_action(n, coefficients, T, W, a))
            actions[n][variant] = full
            action_meta[n][variant] = {
                "Gamma_equals_pair_action": True,
                "expanded_expression_sha256": sha256(s.sstr(full).encode()).hexdigest(),
                "expanded_terms": len(s.Add.make_args(full)),
            }
        corrections[n] = s.expand(actions[n]["archived_pairs"] - actions[n]["pure_BD"])
        expected_correction = -a * sum(W[x] * (c - 1) * (T[x] - T[y]) ** 2
                                       for (y, x), c in SPECIAL.items()) / 4
        eq(corrections[n], expected_correction)
        assert corrections[n] != 0
    eq(corrections[25], corrections[23])
    eq(corrections[26], corrections[23])
    correction_15 = s.diff(corrections[23], T[15])
    expected_15 = -a * W[16] * (T[16] - T[15]) / (2 * 10**11)
    eq(correction_15, expected_15)
    u, gap = s.symbols("u gap", positive=True)
    assert (-a * u * gap / (2 * 10**11)).is_negative is True
    assert (15, 16) in orders[23]

    # Independently reproduce the sign convention of the old four-clock example.
    U = s.symbols("U0:4", real=True)
    t, w = s.symbols("t w", real=True)
    F1 = sum(c * value for c, value in zip((-8, 16, -9, 1), U))
    F2 = 2 + sum(c * value**2 for c, value in zip((-8, 16, -9, 1), U))
    reference_action = w * t * F1 / 2 - w * F2 / 4
    for coordinate in U:
        supporting = -w * t * s.diff(F1, coordinate) / 2 + w * s.diff(F2, coordinate) / 4
        eq(supporting, -s.diff(reference_action, coordinate))

    cases = {}
    for n in (25, 26):
        Z = list(range(23, n))
        relation = orders[n]
        assert {(y, x) for y, x in relation if y < 23 and x < 23} == orders[23]
        assert all(not (y >= 23 and x < 23) for y, x in relation)
        for variant in ("pure_BD", "archived_pairs"):
            assert {pair: c for pair, c in kernels[n][variant].items() if pair[1] < 23} == kernels[23][variant]
        assert {pair: c for pair, c in kernels[n]["pure_BD"].items() if pair[1] in Z} == {
            pair: c for pair, c in kernels[n]["archived_pairs"].items() if pair[1] in Z}

        deltas = {variant: s.expand(actions[n][variant] - actions[23][variant])
                  for variant in ("pure_BD", "archived_pairs")}
        eq(deltas["pure_BD"], deltas["archived_pairs"])
        delta = deltas["pure_BD"]
        # Only after the equality above do the following tests use one increment.
        gradient = [s.diff(delta, coordinate) for coordinate in T[:n]]
        old_gradient = gradient[:23]
        for k in range(23):
            expected = a * sum(W[z] * kernels[n]["pure_BD"].get((k, z), 0)
                               * (T[z] - T[k]) for z in Z) / 2
            eq(old_gradient[k], expected)
            eq(s.diff(delta, W[k]))
        zero_old_atoms = {W[k]: 0 for k in ATOMS}
        for k in ATOMS:
            eq(old_gradient[k].subs(zero_old_atoms), old_gradient[k])
            assert k in F_T and k not in F_W

        new_load_sites = [23] if n == 25 else [23, 24]
        for k in (3, 15):
            assert all((k, z) in relation for z in new_load_sites)
            expected = -4 * a * sum(W[z] * (T[z] - T[k]) for z in new_load_sites)
            eq(old_gradient[k], expected)
        assert [k for k in H_T if old_gradient[k] != 0] == [3]
        for k in H_T:
            assert k not in F_T
        assert 15 in F_T
        positive_weights = s.symbols("positive_weight0:" + str(len(new_load_sites)), positive=True)
        positive_gaps = s.symbols("positive_gap0:" + str(len(new_load_sites)), positive=True)
        negative_form = -4 * a * sum(weight * distance for weight, distance in zip(positive_weights, positive_gaps))
        assert negative_form.is_negative is True

        bridge = s.sqrt(s.Rational(2, 19) / a)
        substitution = {T[k]: bridge * Y[k] for k in range(n)}
        raw = sum(W[x] * (19 + sum(c * (Y[x] - Y[y])**2
                      for (y, future), c in kernels[n]["pure_BD"].items() if future == x))
                  for x in range(n))
        raw_old = sum(W[x] * (19 + sum(c * (Y[x] - Y[y])**2
                          for (y, future), c in kernels[23]["pure_BD"].items() if future == x))
                      for x in range(23))
        native_y = s.expand(delta.subs(substitution, simultaneous=True))
        eq(native_y, -(raw - raw_old) / 38)
        for k in range(23):
            expected_y = sum(W[z] * kernels[n]["pure_BD"].get((k, z), 0)
                             * (Y[z] - Y[k]) for z in Z) / 19
            eq(s.diff(native_y, Y[k]), bridge * old_gradient[k].subs(substitution, simultaneous=True))
            eq(s.diff(native_y, Y[k]), expected_y)
        # The identity holds for the two full action conventions separately too.
        for variant in ("pure_BD", "archived_pairs"):
            full_raw = sum(W[x] * (19 + sum(c * (Y[x] - Y[y])**2
                           for (y, future), c in kernels[n][variant].items() if future == x))
                           for x in range(n))
            eq(actions[n][variant].subs(substitution, simultaneous=True), -full_raw / 38)

        free_rows = []
        for k in F_T:
            required = -old_gradient[k]
            eq(old_gradient[k] + required)
            free_rows.append({"site": k, "incremental_action_gradient": expr(old_gradient[k]),
                              "necessary_extra_action_gradient_if_chosen": expr(required),
                              "new_action_selected": False})
        held_rows = [{"site": k, "incremental_action_gradient": expr(old_gradient[k]),
                      "supporting_covector_orientation": expr(-old_gradient[k]),
                      "free_zero_equation_required": False} for k in H_T]
        # Pairwise cancellation is a shift identity, not a new boundary law.
        eq(sum(gradient))
        future_dependency = s.diff(old_gradient[3], T[23])
        eq(future_dependency, -4 * a * W[23])
        eq(future_dependency, s.diff(gradient[23], T[3]))
        assert (23, 3) not in relation
        eq(delta.subs({W[z]: 0 for z in Z}))

        cases["N" + str(n)] = {
            "kernel_variants": ["pure_BD", "archived_pairs"],
            "stationarity_assumed_under_each_kernel_separately": True,
            "old_set_is_initial_ideal": True,
            "old_coefficients_unchanged_within_each_variant": True,
            "new_pair_coefficients_equal_across_variants": True,
            "complete_increment_equality": "EXACTLY_PROVED_BEFORE_SHARED_BOUNDARY_TESTS",
            "delta_action": expr(delta),
            "new_new_terms_included": [[y, x, str(c)] for (y, x), c in sorted(kernels[n]["pure_BD"].items()) if y in Z],
            "new_free_clocks_and_weights": list(range(23, n - 1)),
            "new_held_clock_and_weight": n - 1,
            "old_held_clock_reactions": held_rows,
            "old_free_clock_loads_and_formal_compensation": free_rows,
            "old_weight_derivative_increment": ["0"] * 23,
            "old_null_weight_clocks_remain_free": ATOMS,
            "nonzero_old_held_clock_reactions": [3],
            "held_v3_load_sign": "STRICTLY_NEGATIVE_FOR_STATED_POSITIVE_WEIGHTS_AND_ORDER_GAPS",
            "held_v3_support_sign": "STRICTLY_POSITIVE_UNDER_P_SUPPORT_EQUALS_MINUS_D_S_ORIENTATION",
            "free_v15_incremental_load": expr(old_gradient[15]),
            "free_v15_necessary_compensation_if_extra_action_chosen": expr(-old_gradient[15]),
            "gaps_are_independent_fit_variables": False,
            "raw_v3_gradient": expr(s.diff(native_y, Y[3])),
            "raw_v15_gradient": expr(s.diff(native_y, Y[15])),
            "raw_chain_rule_old_clock_components": 23,
            "common_shift_gradient_sum": "0",
            "global_shift_identity_selects_physical_gauge": False,
            "future_dependency_of_variational_gradient": {
                "B_old3_new23": "0",
                "d_increment_q_T3_d_T23": expr(future_dependency),
                "equals_d_increment_q_T23_d_T3": True,
                "physical_acausality_conclusion": "NOT_DERIVED",
            },
            "all_new_weights_zero_increment": "0",
            "zero_weight_control_is_physical_preparation": False,
            "native_contact_or_compensation_added": False,
        }

    return {
        "status": "PASS_BOUNDARY_MASKS_ORIENTATION_AND_CONDITIONAL_LOAD_IDENTITIES",
        "algebra_status": "PASS",
        "source_kernel_identification": "FAIL_GEOMETRIC_KERNEL_IDENTIFICATION",
        "source_commit": PIN,
        "plan_sha256": PLAN,
        "plan_addendum_sha256": ADDENDUM,
        "code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "verified_source_sha256": sources,
        "implementation": "Original Gamma/dust_action functions extracted through AST; independent order intervals and full pair/Gamma actions; no sibling audit imports.",
        "counts": {"orders": 3, "kernel_variants": 2, "full_actions": 6,
                   "distinct_modified_old_pairs": 6, "kernel_mismatch_entries": 18,
                   "common_extension_problems": 2, "held_old_clock_components": 16,
                   "free_old_clock_load_components": 30, "ambient_old_weight_increment_components": 46,
                   "raw_chain_rule_old_clock_components": 46,
                   "reference_support_orientation_components": 4},
        "masks": {"old_free_clocks": F_T, "old_free_weights": F_W,
                  "old_held_clocks": H_T,
                  "old_held_or_stratum_fixed_weights": sorted(set(range(23)) - set(F_W)),
                  "old_isolated_null_weights": ATOMS,
                  "frozen_values_change_allowed_variations": False},
        "kernel_comparison": comparison_rows,
        "full_action_checks": {"N" + str(n): action_meta[n] for n in (23, 25, 26)},
        "common_old_action_correction": expr(corrections[23]),
        "old_v15_stationarity_difference": {
            "E_arch_minus_E_pure_BD": expr(correction_15),
            "assumptions_for_strict_sign": ["a>0", "w16>0", "15 precedes 16, hence T16>T15"],
            "sign": "STRICTLY_NEGATIVE",
            "if_E_arch_zero_then_E_pure_BD": expr(-correction_15),
            "same_old_values_stationary_for_both_kernels": "EXCLUDED_UNDER_STATED_ASSUMPTIONS",
            "archived_state_replayed_as_pure_BD_solution": False,
        },
        "cases": cases,
        "boundary_convention": {
            "action_covector": "q=dS",
            "supporting_covector": "p_support=-dS",
            "shared_free_boundary_balance": "dS_left+dS_right+dS_extra=0 on actually identified free boundary directions",
            "without_extra_action": "dS_right=p_support_left",
            "necessary_compensation_only": "d_F S_comp=-d_F DeltaS; no S_comp or physical mechanism is selected",
            "existing_reference_geometry": boundary["scope"]["geometry"],
            "existing_reference_past_densities": boundary["scope"]["past_densities"],
            "existing_reference_positive_stratum": boundary["scope"]["positive_stratum"],
            "existing_reference_fixed_extra_data": boundary["conditional_reduction"]["fixed_extra_data"],
            "reference_reduction_transferred_to_current_geometries": False,
            "global_density_momentum_at_null_atom_introduced": False,
        },
        "scope": {
            "frozen_history": "Same old values and unchanged old free variational directions; old stationarity is conditional on the named kernel.",
            "adjusted_histories": "Not excluded: E_O(T'_O,w'_O) may be nonzero and cancel DeltaE in a globally stationary continuation.",
            "four_point_ideal": "No common exact solution proved or excluded; common configuration values alone do not determine boundary covectors or preparation.",
            "retardation": "Retarded B is distinct from the two-sided variational gradient; no physical causality or initial-value theorem is inferred.",
            "atom_ambient_derivative": "Polynomial checking at a fixed null weight does not license a tangent density variation or a physical density momentum.",
            "next_model_decision": "After the finite test: specify native common initial data, actual shared boundary directions, and treatment of the action-derived boundary covectors.",
            "new_stationary_state_or_boundary_law_selected": False,
            "previous_canonical_apparatus_recomputed_or_modified": False,
        },
        "physical_boundary_impulse": "NOT_DERIVED",
        "physical_material_transfer": "NOT_DERIVED",
        "common_native_initial_preparation": "NOT_DERIVED",
        "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
    }


def markdown(report):
    return r'''# Randaudit: Masken, Wirkungsdifferential und notwendige Lastbilanz

**Algebra und Reproduktion: PASS. Quellenidentifikation: FAIL_GEOMETRIC_KERNEL_IDENTIFICATION.**
Physischer Randimpuls, Materietransfer und gemeinsame native Präparation bleiben
NOT_DERIVED; P3 bleibt HOLD, acht Pilotradien und 60 Prüfpunkte NOT_RUN.

## 1. Vertrag und konkrete Operatoren

Der unveränderte ursprüngliche Prüfplan und sein transparenter Nachtrag werden
beide gehasht geprüft. Die Quellen sind auf Commit
`e02a0df9b43ae70808d640923b0e4f65336d8b6c` gepinnt. Elf Quellkopien werden anhand
von Bytezahl, SHA-256 und Git-Blob-SHA1 verifiziert. Der Prüfer importiert keinen
anderen Audit. Er verwendet die drei originalen lokalen Funktionen
`_real_finite`, `gamma` und `dust_action` mittels AST-Extraktion; dadurch werden
unbenutzte historische Adapterimporte nicht benötigt.

Die Varianten `pure_BD` und `archived_pairs` werden auf N23, N25 und N26
getrennt berechnet. Der Originalvertrag nennt den unmodifizierten BD-Operator;
der archivierte Kernel enthält sechs geerbte andere Paargewichte. Vier lauten
99999999999/100000000000 statt 1; hinzu kommen −81/8 statt 1 und 101 statt 1.
Alle sechs offenen Intervalle sind leer, alle Änderungen liegen im alten Block.
Die achtzehn Abweichungen über drei Ordnungen bleiben ein sichtbarer negativer
Quellenbefund. Die Γ-Wirkungsform und die konkrete Operatorwahl sind getrennte
Eingaben. `archived_pairs` bezeichnet die algebraische Rekonstruktion dieser
Quelldaten und keinen unbemerkt reparierten reinen BD-Operator.

Alle sechs vollen Γ-Wirkungen stimmen jeweils mit ihrer eigenen Paardarstellung
überein. Ihre nichtverschwindende Differenz ist genau

\[
D_O=-\frac a4\sum_{(y,x)\in\mathcal M}
w_x\bigl(c^{\rm arch}_{(y,x)}-c^{\rm BD}_{(y,x)}\bigr)(T_x-T_y)^2.
\]

Dabei enthält \(\mathcal M\) die sechs im Register aufgeführten alten Paare.
Exakt gerechnet sind \(D_{23}=D_{25}=D_{26}\) und damit
\(\Delta S_{\rm arch}=\Delta S_{\rm BD}\). Erst nach dieser Kontrolle wird
die gemeinsame Erweiterungswirkung im folgenden Randaudit benutzt. Beide
neue-neue Terme in N26 und der neue-neue Term in N25 sind enthalten.

Die alten stationären Zustandsmengen werden nicht gleichgesetzt. Insbesondere:

\[
E^{\rm arch}_{O,T_{15}}-E^{\rm BD}_{O,T_{15}}
=-\frac{a w_{16}(T_{16}-T_{15})}{2\cdot10^{11}}<0
\]

für \(a>0,w_{16}>0,15\prec16\). Erfüllt eine alte Belegung die archivierte
v15-Gleichung, so ist ihre reine BD-v15-Ableitung strikt positiv. Dieselben Werte
können unter diesen Bedingungen nicht für beide vollen Wirkungen stationär sein.
Es wird kein Boxmittelpunkt als exakte Lösung eingesetzt.

## 2. Werte festhalten ist keine Änderung der Variationsmasken

Die alten freien Uhrorte sind
`{4,5,6,11,12,13,14,15,16,17,18,19,20,21,22}`; die freien Gewichtsorte sind
`{4,5,6,11,12,13,14,16,18,19,21}`. Gehaltene alte Uhrorte sind
`{0,1,2,3,7,8,9,10}`. Diese Mengen sind unabhängig direkt aus dem Snapshot geprüft.

Die Gewichte an `{15,17,20,22}` sind in beiden alten N23-Archivboxen exakt null
und besitzen in diesem Vertrag keine freie infinitesimale Gewichtsvariation.
Ihre Uhren sind dennoch frei. Das Einsetzen dieser vier Nullgewichte löscht
die aus neuen Wirkungszeilen kommenden Uhrableitungen nicht.

| Erweiterung | Neue freie Uhren und Gewichte | Neuer gehaltener Terminalort |
| --- | --- | --- |
| N25 | v23 | v24 |
| N26 | v23,v24 | v25 |

Die Idealeigenschaft des alten Blocks, die alte Ordnung und seine Koeffizienten
sind innerhalb jeder Variante unverändert. Numerische Labels werden nicht als
zusätzliche Zeitordnung verwendet.

## 3. Gehaltene Reaktion an v3 und freie Last an v15

Für jeden alten Ort gilt aus der vollständigen Differenzwirkung

\[
\Delta q_{T_k}=\frac a2\sum_{z\in Z}w_zc_{(k,z)}(T_z-T_k),
\qquad \partial_{w_k}\Delta S=0.
\]

Das Register enthält alle sechzehn gehaltenen Uhrkomponenten über beide
Erweiterungen. Nur v3 ist nicht null:

\[
\Delta q^{25}_{T_3}=-4a w_{23}(T_{23}-T_3),
\]
\[
\Delta q^{26}_{T_3}=-4a\left[w_{23}(T_{23}-T_3)
                         +w_{24}(T_{24}-T_3)\right].
\]

Bei den benannten positiven neuen Gewichten und tatsächlichen strikten
Relationen sind diese Beiträge negativ. Sie sind an v3 als Randreaktionen
auszuweisen; dort wird keine zusätzliche freie Nullgleichung verlangt.
Die anderen sieben gehaltenen alten Uhrkomponenten verschwinden.

Am freien v15 lauten die Beiträge analog mit T15 anstelle von T3. Hier bleibt
die alte freie Gleichung erhalten. Die gleichen Vorzeichen entstehen aus
positiven Summanden für die tatsächlichen Ordnungslücken; deren unabhängige
Wählbarkeit oder Optimierbarkeit wird nicht behauptet.

Alle 46 alten Gewichtsableitungen der gemeinsamen Erweiterungswirkung sind
null. An den festen Nullgewichten ist das eine polynomiale Kontrollidentität,
keine zugelassene Dichtevariation oder physische Gewichtskraft.

## 4. Wirkungsdifferential, Support-Orientierung und Rohbrücke

Die vorhandene spezielle Randkonstruktion benutzt
\(p_{\rm support}=-dS\), während das Wirkungsdifferential selbst \(q=dS\)
lautet. Die vier Komponenten ihres ursprünglichen erzeugenden Ausdrucks werden
mit dieser Orientierung kontrolliert. Für die gemeinsame Erweiterung ist die
formale Supportkomponente deshalb \(-\Delta q\), nicht \(+\Delta q\).
Das definiert noch keinen physikalischen Impuls an den aktuellen Trägern.

Mit \(s=\sqrt{2/(19a)}\) und \(T=s\,y\) ergibt sich für beide vollständigen
Operatorvarianten separat

\[
S_{\rm native}(T(y),w)=-\frac1{38}S_{\rm raw}(y,w),
\quad
S_{\rm raw}=\sum_xw_x\left[19+\sum_{y\prec x}c_{(y,x)}(y_x-y_y)^2\right].
\]

Für alle 46 alten Uhrkomponenten wird die Kettenregel geprüft:

\[
\partial_{y_k}\Delta S=s\,\partial_{T_k}\Delta S
=\frac1{19}\sum_{z\in Z}w_zc_{(k,z)}(y_z-y_k).
\]

Die Gleichungen bezeichnen die ausdrücklich definierte Roh-Normierung. Es wird
keine anders benannte archivierte Residualkonvention ohne Quellenbeleg
gleichgesetzt und keine endtypspezifische Kalibrierung gewählt.

## 5. Notwendige Bilanz ohne Wahl einer Zusatzwirkung

Bei tatsächlich identifizierten und gemeinsam variierten Randrichtungen wäre
die notwendige Verklebungsbilanz

\[
dS_{\rm links}+dS_{\rm rechts}+dS_{\rm extra}=0.
\]

Ohne Zusatzterm lautet dies in der genannten Orientierung
\(dS_{\rm rechts}=p_{\rm support,links}\). Um die alten freien Gleichungen bei
unveränderten alten Werten durch einen zusätzlichen Term zu erhalten, wäre
notwendig

\[
d_F S_{\rm comp}=-d_F\Delta S.
\]

Das Register gibt die rechte Seite für alle dreißig alten freien Uhrkomponenten
an. Beispielsweise müsste sie an v15 in N25
\(+4a w_{23}(T_{23}-T_{15})\) und in N26
\(+4a[w_{23}(T_{23}-T_{15})+w_{24}(T_{24}-T_{15})]\) betragen.
Dies sind **ungewählte notwendige Ableitungen**, keine vorgeschlagene Reparatur
oder bereits vorhandene Haltekraft. Es wird kein S_comp hinzugefügt; ein realer
zusätzlicher Term müsste auch in allen anderen freien Variationen berücksichtigt
werden. Die v15-Uhr wird nicht nachträglich zu einem gehaltenen Randdatum gemacht.

Die Summe aller alten und neuen Uhrableitungen von ΔS verschwindet exakt durch
die gemeinsame Verschiebungsinvarianz. Das ist eine Wirkungsidentität, kein
abgeleitetes Eichgesetz und keine Auswahl einer Randpräparation. Das Setzen
aller neuen Gewichte auf null macht ΔS null; es liefert keine physisch
präparierte Vakuumfortsetzung und keine Aussage über alle neuen ambienten
Gewichtsableitungen am Nullatom.

## 6. Endlicher Schluss und verbleibende Entscheidung

Der Haupttest setzt alte Stationarität jeweils unter dem ausdrücklich benannten
Kernel voraus. Die negative freie Last ist mit der Forderung unvereinbar, die
gesamte alte stationäre Restriktion unverändert zu erhalten. Andere vollständige
stationäre Fortsetzungen sind damit nicht ausgeschlossen: Nach Anpassung alter
Werte kann E_O ungleich null sein und die neue Last ausgleichen. Eine gemeinsame
exakte Anfangslösung nur ab `{v0,v1,v2,v3}` wird hier weder hergestellt noch
ausgeschlossen. Gemeinsame Konfigurationsdaten an v3 würden seine Randreaktion
oder eine dafür nötige Präparation noch nicht festlegen.

Auch Retardierung und stationäre Variation sind getrennt. Obwohl B[3,23]=0,
enthält die neue Uhrableitung an v3 den Term
`d(Delta q_T3)/dT23 = -4*a*w23`. Die vertauschte gemischte Wirkungsableitung ist
gleich. Das ist kein Nachweis physikalischer Akausalität und keine Prüfung einer
noch nicht spezifizierten retardierten Anfangswertdynamik.

Die vorhandene bedingte Randreduktion betrifft eine Vier-Vorgänger-Kette mit
festen vergangenen Nullgewichten, speziellen F1/F2-Constraints und zusätzlich
festen t_star,w_star. Sie wird nicht auf diese Geometrien übertragen. Der
isolierte Nullatomzweig erhält keinen erfundenen globalen Gewichtimpuls.
Der bereits veröffentlichte kanonische Zusatzapparat wird weder neu gerechnet
noch mit den nativen Vorgeschichtsverträgen gleichgesetzt.

Nach Abschluss dieses endlichen Konsistenztests bleibt eine konkrete
Modellentscheidung: Welche nativen gemeinsamen Anfangsdaten und tatsächlich
geteilten Randrichtungen sollen gelten, und wie werden die aus derselben
Wirkung folgenden Randkovektoren behandelt? Dieser Audit trifft diese Wahl
nicht und rechnet die nächste Stufe nicht vorweg.

## 7. Reproduktion und Quellen

Aus dem Studienroot mit Python ab 3.10 und SymPy 1.14.0:

```sh
python3 -B audit_rand/rand_pruefen.py --check
```

Ohne `--check` werden ausschließlich die beiden eigenen Dateien
`Randregister.json` und `RAND.md` deterministisch erzeugt. Die Prüfung ist
offline; Netzwerk, Quelländerungen und kostenpflichtige Rechnungen sind nicht
erforderlich. Der Quellenfehlbefund wird bei jedem Lauf neu festgestellt.

- [Ursprünglicher Prüfplan](../Pruefplan.md) und [fixierter Nachtrag](../Pruefplan_Nachtrag.md).
- [Originaler Stationaritätssnapshot](../quellen/Stationaritaetsdaten.json.gz).
- [Native Wirkungsimplementierung](../quellen/wirkung_model.py), [Vertrag](../quellen/wirkung_contract.json) und [Herleitung](../quellen/wirkung_Herleitung.md).
- [Vorhandene Randherleitung](../quellen/rand_Herleitung.md) und [Randvertrag](../quellen/rand_contract.json).
- [Gepinnte Herkunft und Git-Identitäten](../Quellen.json).
'''


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Read-only exact comparison of both generated audit files.")
    args = parser.parse_args(argv)
    report = compute()
    outputs = {
        "Randregister.json": json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        "RAND.md": markdown(report),
    }
    for name, content in outputs.items():
        path = HERE / name
        data = content.encode("utf-8")
        if args.check:
            assert path.is_file() and path.read_bytes() == data, name + " differs from deterministic output"
        else:
            path.write_bytes(data)
    print(json.dumps({"status": report["algebra_status"],
                      "source_kernel_identification": report["source_kernel_identification"],
                      "mode": "check" if args.check else "build", "counts": report["counts"],
                      "nonzero_held_old_clock_sites": {key: value["nonzero_old_held_clock_reactions"] for key, value in report["cases"].items()},
                      "P3": report["P3"]}, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# GFEST · Drei bewegliche Stützpunkte

14. Dezember 2026 · Konsolidierung der 15 Stufen aus #109–#122 und #124

## Was ist entschieden?

Kann sich der Vektor der 17 Operatorgewichte gegenüber einer festen Referenz um mehr als 20 Prozent ändern, während der Abstand der gemeinsamen Zählverteilungen höchstens 1/4 beträgt? **Für die unten definierte Familie schliesst das Zertifikat diese Kombination aus.** Der Abstand ist die totale Variation (TV). Der symmetrische relative Gewichtsunterschied ist

$$g(s)=2\,\frac{\lVert W_s-W_0\rVert_2}{\lVert W_s\rVert_2+\lVert W_0\rVert_2}.$$

Für alle zulässigen Verschiebungen mit unveränderter Ordnung der ausgewählten Knoten gilt

$$\mathrm{TV}(P_s,P_0)\le 1/4 \quad\Longrightarrow\quad g(s)\le 1/5.$$

In der festen rationalen 2+1-Minkowski-Referenz bewegen sich nur 15, 17 und 5 unabhängig in der transformierten x-Richtung im geschlossenen Würfel $[-0.1,0.1]^3$. Zeit, Querrichtung, übrige Knoten, Landmarken, Dichte, Skala und Beobachtungsprotokoll bleiben fest. $P_s$ umfasst 90 beschriftete Zählungen samt ihren Überlappungen. Die Aussage vergleicht jeden Zustand mit derselben Referenz. Sie liefert weder eine Schranke für beliebige Zustandspaare noch eine Fehlergarantie aus einer Stichprobe. Die vollständige Selektions- und Graphwahrscheinlichkeit, allgemeine GFEST-Stabilität und der P3-Test bleiben offen.

## Wie schliessen die 38 Zellen?

Die Ausgangsrechnung #122 enthält 1’314 abgeschlossene und 38 offene Zellen. Vier Runden erzeugen 1’160 Kinder, davon 107 weiter verfeinerte Zellen und 1’053 neue Endzellen. Die Folge der offenen Anzahlen ist 38 → 51 → 54 → 2 → 0. Die vollständige Überdeckung einschliesslich Randflächen, Kanten und Ecken ergibt 2’367 Endzellen. Die Überdeckung wird über den Verfeinerungsbaum geprüft. Die Volumensumme allein wäre dafür unzureichend.

[Satz und Beweis](../../../../research/lorentz_local_dalembert/triple_hold_closure/THEOREM.md) · [Zellinventar](../../../../research/lorentz_local_dalembert/triple_hold_closure/closed_cells.json) · [Audit](../../../../research/lorentz_local_dalembert/triple_hold_closure/audit.json) · [Ergebnis](../../../../research/lorentz_local_dalembert/triple_hold_closure/summary.json)

## Herkunft und Reihenfolge

Die 263 Fachdateien folgen dem Endstand von #124. Die Tabelle ordnet jede Datei der Stufe ihrer Aufnahme zu. #110 enthält bereits #109. #123 dokumentiert die separat veröffentlichten GFEST-Texte. Historische Zwischenstände und deren damalige offene Fragen bleiben lesbar.

| PR | Fachverzeichnis | Dateien | Quellcommit |
|---|---|---:|---|
| [#109](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/109) | [continuous_energy](../../../../research/lorentz_local_dalembert/continuous_energy/README.md) | 17 | [`ff90d3b9f364`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ff90d3b9f364d08c83adc96931f38a71bf58fdfc) |
| [#110](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/110) | [joint_ray_obstruction](../../../../research/lorentz_local_dalembert/joint_ray_obstruction/README.md) | 10 | [`45cfcc3d8432`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/45cfcc3d8432bcab0fcdfc6694aba0f257f5cf48) |
| [#111](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/111) | [coordinated_motions](../../../../research/lorentz_local_dalembert/coordinated_motions/README.md) | 21 | [`5b47e2761462`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5b47e27614627a169986344d2d56e66e8e7ae753) |
| [#112](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/112) | [paired_continuous](../../../../research/lorentz_local_dalembert/paired_continuous/README.md) | 21 | [`3dc35356fbec`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/3dc35356fbecae2a0dac485dd64bc0c86a508206) |
| [#113](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/113) | [paired_family](../../../../research/lorentz_local_dalembert/paired_family/README.md) | 25 | [`db15b4d05671`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/db15b4d056713f4644386df620720d0dc2c7cddc) |
| [#114](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/114) | [paired_tail](../../../../research/lorentz_local_dalembert/paired_tail/README.md) | 13 | [`e65bfac83e51`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e65bfac83e51f0b8e0ce60d480bf5d6dc23fbf69) |
| [#115](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/115) | [overlap_tails](../../../../research/lorentz_local_dalembert/overlap_tails/README.md) | 13 | [`0e016fa058f9`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/0e016fa058f916480a36d3efade415785089de37) |
| [#116](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/116) | [paired_surface](../../../../research/lorentz_local_dalembert/paired_surface/README.md) | 14 | [`c2af48b6210b`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/c2af48b6210b24809959a2ffe6e50503308b9f85) |
| [#117](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/117) | [surface_tail](../../../../research/lorentz_local_dalembert/surface_tail/README.md) | 14 | [`cc86d2336789`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/cc86d2336789867944ee2c9bd67945d8ade206e6) |
| [#118](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/118) | [surface_overlap_refinement](../../../../research/lorentz_local_dalembert/surface_overlap_refinement/README.md) | 15 | [`beb736d5e5a0`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/beb736d5e5a025db924d568092b668e7ac51044b) |
| [#119](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/119) | [triple_cube](../../../../research/lorentz_local_dalembert/triple_cube/README.md) | 17 | [`19dbcf0fb9c0`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/19dbcf0fb9c0e87276a7b76d77dab4d42bfbcabd) |
| [#120](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/120) | [triple_tail](../../../../research/lorentz_local_dalembert/triple_tail/README.md) | 15 | [`dee0d9df06c0`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/dee0d9df06c03da63fc5147a7e26b67caeae92d5) |
| [#121](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/121) | [triple_overlap_refinement](../../../../research/lorentz_local_dalembert/triple_overlap_refinement/README.md) | 20 | [`44b8a99198a3`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/44b8a99198a3cbbb51014d94002dd76705b22211) |
| [#122](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/122) | [triple_subdivision](../../../../research/lorentz_local_dalembert/triple_subdivision/README.md) | 20 | [`ebe17b12f56a`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ebe17b12f56a1220ee78d08a129488f1eb6bc944) |
| [#124](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/124) | [triple_hold_closure](../../../../research/lorentz_local_dalembert/triple_hold_closure/README.md) | 28 | [`ce3e87c97a74`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ce3e87c97a74ab843819844993a0d8dc9196533f) |

## Vollständige Reproduktion

Im vollständigen Checkout ab Repository-Wurzel unter Python 3.12 auf Linux in einer eigenen virtuellen Umgebung ausführen. Die folgenden Befehle entsprechen den 15 Fachjobs im [Workflow](../../../../.github/workflows/lorentz-bd-reference.yml). Die drei letzten Stufen setzen die geteilten Archive lokal zusammen. Die historischen Laufprotokolle sind Teil der Ursprungsdaten. Für einen neuen Nachweis zählt der jeweilige frische Lauf. Die rechnerische Gegenprüfung ersetzt keine unabhängige Begutachtung.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -m pip install -r research/lorentz_local_dalembert/finite_poisson_bounds/requirements.txt
python3 -B research/lorentz_local_dalembert/continuous_energy/ce_run.py --verify
python3 -B research/lorentz_local_dalembert/continuous_energy/ce_energy.py --verify
python3 -B research/lorentz_local_dalembert/continuous_energy/ce_compat.py --verify
python3 -B research/lorentz_local_dalembert/continuous_energy/ce_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/continuous_energy/SHA256SUMS
python3 -B research/lorentz_local_dalembert/joint_ray_obstruction/jr_run.py --verify
python3 -B research/lorentz_local_dalembert/joint_ray_obstruction/jr_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/joint_ray_obstruction/SHA256SUMS
python3 -B research/lorentz_local_dalembert/coordinated_motions/cm_run.py --verify
python3 -B research/lorentz_local_dalembert/coordinated_motions/cm_audit.py --verify
python3 -B research/lorentz_local_dalembert/coordinated_motions/cm_joint.py --verify
python3 -B research/lorentz_local_dalembert/coordinated_motions/cm_joint_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/coordinated_motions/SHA256SUMS
python3 -B research/lorentz_local_dalembert/paired_continuous/pc_run.py --verify
python3 -B research/lorentz_local_dalembert/paired_continuous/pc_audit.py --verify
python3 -B research/lorentz_local_dalembert/paired_continuous/pc_overlap.py --verify
python3 -B research/lorentz_local_dalembert/paired_continuous/pc_overlap_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/paired_continuous/SHA256SUMS
python3 -B research/lorentz_local_dalembert/paired_family/pf_fast.py --verify
python3 -B research/lorentz_local_dalembert/paired_family/pf_audit.py --verify
python3 -B research/lorentz_local_dalembert/paired_family/pf_directions.py --verify
python3 -B research/lorentz_local_dalembert/paired_family/pf_transfer.py --verify
python3 -B research/lorentz_local_dalembert/paired_family/pf_transfer_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/paired_family/SHA256SUMS
python3 -B research/lorentz_local_dalembert/paired_tail/pft_run.py --verify
python3 -B research/lorentz_local_dalembert/paired_tail/pft_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/paired_tail/SHA256SUMS
python3 -B research/lorentz_local_dalembert/overlap_tails/ot_run.py --verify
python3 -B research/lorentz_local_dalembert/overlap_tails/ot_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/overlap_tails/SHA256SUMS
python3 -B research/lorentz_local_dalembert/paired_surface/ps_run.py --verify
python3 -B research/lorentz_local_dalembert/paired_surface/ps_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/paired_surface/SHA256SUMS
python3 -B research/lorentz_local_dalembert/surface_tail/sft_run.py --verify
python3 -B research/lorentz_local_dalembert/surface_tail/sft_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/surface_tail/SHA256SUMS
python3 -B research/lorentz_local_dalembert/surface_overlap_refinement/sor_run.py --verify
python3 -B research/lorentz_local_dalembert/surface_overlap_refinement/sor_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/surface_overlap_refinement/SHA256SUMS
python3 -B research/lorentz_local_dalembert/triple_cube/tc_algebra.py --verify
python3 -B research/lorentz_local_dalembert/triple_cube/tc_run.py --verify
python3 -B research/lorentz_local_dalembert/triple_cube/tc_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/triple_cube/SHA256SUMS
python3 -B research/lorentz_local_dalembert/triple_tail/tt_run.py --verify
python3 -B research/lorentz_local_dalembert/triple_tail/tt_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/triple_tail/SHA256SUMS
python3 -B research/lorentz_local_dalembert/triple_overlap_refinement/assemble.py
python3 -B research/lorentz_local_dalembert/triple_overlap_refinement/tor_run.py --verify
python3 -B research/lorentz_local_dalembert/triple_overlap_refinement/tor_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/triple_overlap_refinement/SHA256SUMS
python3 -B research/lorentz_local_dalembert/triple_subdivision/assemble.py
python3 -B research/lorentz_local_dalembert/triple_subdivision/tsd_run.py --verify
python3 -B research/lorentz_local_dalembert/triple_subdivision/tsd_audit.py --verify
sha256sum -c research/lorentz_local_dalembert/triple_subdivision/SHA256SUMS
python3 -B research/lorentz_local_dalembert/triple_hold_closure/assemble.py
python3 -B research/lorentz_local_dalembert/triple_hold_closure/thc_run.py --workers 2 --verify
python3 -B research/lorentz_local_dalembert/triple_hold_closure/thc_audit.py --verify
python3 -B research/lorentz_local_dalembert/triple_hold_closure/thc_inventory.py --verify
sha256sum -c research/lorentz_local_dalembert/triple_hold_closure/SHA256SUMS
python3 tests/python/verify_manifest.py
```

## English scope

The certificate covers the entire closed cube against one fixed reference with three independently moving supports, under the stated model and order restrictions. It rules out a symmetric operator-weight gap above 1/5 at conditional count-law TV at most 1/4. The general pairwise claim remains open. The table links each original source commit and the commands replay all stages.

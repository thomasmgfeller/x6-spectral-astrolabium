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

## Prüfbericht vom 14. Dezember 2026

Die [Integration #518](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/518) wurde zweimal vollständig nachgerechnet. Alle 15 Fachjobs bestanden zuerst im [PR-Lauf](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749) mit [Head `5a5f59d6ea55`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5a5f59d6ea553d634a17ac0b9d24f1bdc4073487) auf Basis `b037a1eb9a14` und danach im [Lauf auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886) für den [Integrationscommit `0014ef1733e5`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/0014ef1733e5219b16e100106c725eda2f7ab00e). Die Quelldateien blieben beim Squash bytegleich. In beiden Läufen wurden die Archivteile zusammengesetzt, Ergebnisse deterministisch nachgerechnet, die Audits ausgeführt und SHA-256 geprüft. Die Tabelle verweist auf die einzelnen Jobs. GitHub kann für Detailprotokolle eine Anmeldung verlangen und die Aufbewahrungszeit begrenzen.

Der Audit von #122 bestätigte 38 offene unter 1’352 Endzellen. Die vier Prüfungen von #124 bestätigten die vollständige Schliessung. Eine zusätzliche rationale Kontrolle der Teilwürfel ergab in jeder Runde das Gesamtvolumen 1/125. Die Zwischenstände dokumentieren auch offene Fälle. Das Bestehen eines Jobs besagt, dass das jeweilige Ergebnis reproduziert wurde. Die allgemeine paarweise Behauptung bleibt offen. Aus dem Ergebnis folgt keine Aussage zur Erzeugung einer lokalen Uhr.

### Reproduktionsmaterial und Integrität

[Alle 263 Fachdateien im geprüften Stand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert) · [SHA-256-Liste](EIGENZEIT_15.sha256) · [Liste direkt herunterladen](https://raw.githubusercontent.com/thomasmgfeller/x6-spectral-astrolabium/main/docs/research/eigenzeit/gfest/EIGENZEIT_15.sha256) · [Workflow des geprüften Commits](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/.github/workflows/lorentz-bd-reference.yml)

SHA-256 der Liste mit den 263 Originaldateien einschliesslich der Transportteile

`e28fad427ef9abfa1ec74fe4047efc6f651ccb7c7946ce5316ff887ea075b1c7`

Die Liste separat speichern und im Repository am Integrationscommit vor dem Zusammensetzen ausführen. Die im Abschnitt „Vollständige Reproduktion“ aufgeführten stufeneigenen Prüflisten decken zusätzlich die rekonstruierten Archive ab.

```bash
sha256sum -c /pfad/zur/EIGENZEIT_15.sha256
```

## Herkunft und Reihenfolge

Die 263 Fachdateien folgen dem Endstand von #124. Die Tabelle ordnet jede Datei der Stufe ihrer Aufnahme zu. #110 enthält bereits #109. #123 dokumentiert die separat veröffentlichten GFEST-Texte. Historische Zwischenstände und deren damalige offene Fragen bleiben lesbar.

| PR | Fachverzeichnis | Dateien | Quellcommit | PR-Lauf | main-Lauf | SHA-256 |
|---|---|---:|---|---|---|---|
| [#109](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/109) | [continuous_energy](../../../../research/lorentz_local_dalembert/continuous_energy/README.md) | 17 | [`ff90d3b9f364`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ff90d3b9f364d08c83adc96931f38a71bf58fdfc) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245387) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625186) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/continuous_energy/SHA256SUMS) |
| [#110](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/110) | [joint_ray_obstruction](../../../../research/lorentz_local_dalembert/joint_ray_obstruction/README.md) | 10 | [`45cfcc3d8432`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/45cfcc3d8432bcab0fcdfc6694aba0f257f5cf48) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245324) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625240) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/joint_ray_obstruction/SHA256SUMS) |
| [#111](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/111) | [coordinated_motions](../../../../research/lorentz_local_dalembert/coordinated_motions/README.md) | 21 | [`5b47e2761462`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5b47e27614627a169986344d2d56e66e8e7ae753) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245364) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625243) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/coordinated_motions/SHA256SUMS) |
| [#112](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/112) | [paired_continuous](../../../../research/lorentz_local_dalembert/paired_continuous/README.md) | 21 | [`3dc35356fbec`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/3dc35356fbecae2a0dac485dd64bc0c86a508206) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245414) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625284) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/paired_continuous/SHA256SUMS) |
| [#113](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/113) | [paired_family](../../../../research/lorentz_local_dalembert/paired_family/README.md) | 25 | [`db15b4d05671`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/db15b4d056713f4644386df620720d0dc2c7cddc) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245500) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625099) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/paired_family/SHA256SUMS) |
| [#114](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/114) | [paired_tail](../../../../research/lorentz_local_dalembert/paired_tail/README.md) | 13 | [`e65bfac83e51`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e65bfac83e51f0b8e0ce60d480bf5d6dc23fbf69) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299244925) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625105) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/paired_tail/SHA256SUMS) |
| [#115](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/115) | [overlap_tails](../../../../research/lorentz_local_dalembert/overlap_tails/README.md) | 13 | [`0e016fa058f9`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/0e016fa058f916480a36d3efade415785089de37) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245192) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625249) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/overlap_tails/SHA256SUMS) |
| [#116](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/116) | [paired_surface](../../../../research/lorentz_local_dalembert/paired_surface/README.md) | 14 | [`c2af48b6210b`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/c2af48b6210b24809959a2ffe6e50503308b9f85) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245358) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625206) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/paired_surface/SHA256SUMS) |
| [#117](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/117) | [surface_tail](../../../../research/lorentz_local_dalembert/surface_tail/README.md) | 14 | [`cc86d2336789`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/cc86d2336789867944ee2c9bd67945d8ade206e6) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245223) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625082) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/surface_tail/SHA256SUMS) |
| [#118](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/118) | [surface_overlap_refinement](../../../../research/lorentz_local_dalembert/surface_overlap_refinement/README.md) | 15 | [`beb736d5e5a0`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/beb736d5e5a025db924d568092b668e7ac51044b) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245169) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625100) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/surface_overlap_refinement/SHA256SUMS) |
| [#119](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/119) | [triple_cube](../../../../research/lorentz_local_dalembert/triple_cube/README.md) | 17 | [`19dbcf0fb9c0`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/19dbcf0fb9c0e87276a7b76d77dab4d42bfbcabd) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245280) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306624827) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/triple_cube/SHA256SUMS) |
| [#120](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/120) | [triple_tail](../../../../research/lorentz_local_dalembert/triple_tail/README.md) | 15 | [`dee0d9df06c0`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/dee0d9df06c03da63fc5147a7e26b67caeae92d5) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245354) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625043) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/triple_tail/SHA256SUMS) |
| [#121](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/121) | [triple_overlap_refinement](../../../../research/lorentz_local_dalembert/triple_overlap_refinement/README.md) | 20 | [`44b8a99198a3`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/44b8a99198a3cbbb51014d94002dd76705b22211) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245279) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306624991) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/triple_overlap_refinement/SHA256SUMS) |
| [#122](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/122) | [triple_subdivision](../../../../research/lorentz_local_dalembert/triple_subdivision/README.md) | 20 | [`ebe17b12f56a`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ebe17b12f56a1220ee78d08a129488f1eb6bc944) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245341) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625101) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/triple_subdivision/SHA256SUMS) |
| [#124](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/124) | [triple_hold_closure](../../../../research/lorentz_local_dalembert/triple_hold_closure/README.md) | 28 | [`ce3e87c97a74`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ce3e87c97a74ab843819844993a0d8dc9196533f) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49182738749/job/151299245221) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/49185047886/job/151306625116) | [Liste](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0014ef1733e5219b16e100106c725eda2f7ab00e/research/lorentz_local_dalembert/triple_hold_closure/SHA256SUMS) |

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

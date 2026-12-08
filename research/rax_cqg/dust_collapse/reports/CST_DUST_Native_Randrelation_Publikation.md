# Native Randrelation der Mehrgeburten: Publikationsprüfung

Stand: **8. Dezember 2026, Europe/Zurich**.

Diese Publikation übernimmt die **34 Dateien** des abgeschlossenen Originalpakets einschließlich `SHA256SUMS` unverändert nach [`native_randrelation_mehrgeburt_v0_1/`](../native_randrelation_mehrgeburt_v0_1/). Das [Original-ZIP](../packages/CST_DUST_Native_Randrelation_Pruefpaket.zip) wird ebenfalls bytegleich veröffentlicht. Dieser gesonderte Publikationshinweis gehört nicht zum eingefrorenen Paket; die Repository-Einstiege und übergeordneten Quellen- und Prüfsummenverzeichnisse ergänzen dessen Auffindbarkeit.

## 1. Ausgangspunkt und belegter Umfang

Die Studie führt den [Anschlussvertrag des vorherigen Pakets](../native_mehrgeburtskonsistenz_v0_1/Anschlussvertrag.md) aus. Veröffentlichter Ausgangspunkt ist [PR #462](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/462), Commit [`30413d3801a31a9be891152e0d0930e408fb8317`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/30413d3801a31a9be891152e0d0930e408fb8317).

Die vollständige Darstellung steht im [Hauptbericht](../native_randrelation_mehrgeburt_v0_1/README.md) und im [eigenständigen HTML-Bericht](../native_randrelation_mehrgeburt_v0_1/CST_DUST_Native_Randrelation.html). Das [Validierungsregister](../native_randrelation_mehrgeburt_v0_1/Validierung.json) hält die maschinenlesbaren Ergebnisse und ihre Grenzen fest.

- Der tatsächlich freie neue Block besitzt auf der expliziten offenen Domäne genau einen zulässigen Zweig, andernfalls keinen. Alle 161 alten strikten Ordnungsrelationen sowie die neuen Vorgänger- und Terminalabstände bleiben Bestandteil der Domäne. In N26 sind die beiden inneren Geburten unvergleichbar.
- Die vollständigen kritischen Differentiale haben Rang 2 beziehungsweise 4. Die reduzierte Wirkung erzeugt einen glatten eingebetteten exakten Lagrange-Graphen der Dimension 11. Eine physikalische Bedeutung als Randimpuls oder physischer Phasenraum wird damit nicht behauptet.
- Ein divisionsfreies positives Zertifikat an den freien alten Uhren 15 und 16 schließt beide vollständigen stationären Anschlüsse an dieselbe vollständige alte Uhren- und Gewichtsbelegung unter demselben alten Kernel und derselben Skala aus, selbst bei unterschiedlichen jeweils zulässigen positiven Terminaldaten. Kleinere gemeinsame Anfangsdaten und verschiedene vollständige Altbelegungen werden dadurch nicht ausgeschlossen.
- Für alle 32 ursprünglichen Archivfälle wird die bedingte Existenz und Eindeutigkeit des neuen Blocks über der gesamten jeweiligen alten Uhrbox bewiesen. Komponentenweise Überlappungen mit früheren Ergebnisintervallen sind keine vollständige stationäre Verklebungsbescheinigung.

Das zusätzliche Zwei-Komponenten-Korollar wurde während der Herleitung erkannt. Der Prüfplan dokumentiert seinen Entstehungszeitpunkt; es wird keine blinde oder externe Präregistrierung beansprucht. Die beiden alten Kernelverträge bleiben getrennt. Der frühere Status `FAIL_GEOMETRIC_KERNEL_IDENTIFICATION` bleibt erhalten.

## 2. Unveränderte Artefakte und Herkunft

| Artefakt | Bytes | SHA-256 |
| --- | ---: | --- |
| Original-Prüfpaket, 34 Archivmitglieder | 264245 | `5e885e8116c53a0f78c1553ac08edd4cde22d27fd17ac9182d180140c884c001` |
| Eigenständiger HTML-Bericht | 42479 | `3ebf2824308e308c94d10f29a6cbf15f770d7f18cd45b7a93f7c28014e7f3a01` |
| Validierungsregister | 3385 | `e50802563ca3425c8f1d0a1f0566a3bf1fe4a941ce831fc3eede1c33f4d6ad0a` |

Die Publikationsprüfung bestätigt ZIP-CRC, vollständige Mitgliedschaft und alle Inhaltsbytes sowie sämtliche **33 Einträge** des Paketmanifests. Die sechs wissenschaftlichen Eingaben und die gesonderte Darstellungsquelle stimmen mit ihren gepinnten Git-Bytes überein. `LICENSE` und `NOTICE` bleiben erhalten. Das ZIP liegt außerhalb des versiegelten Studienverzeichnisses, dessen gewöhnlicher Prüfer ein genaues Dateiinventar verlangt.

## 3. Tatsächlich ausgeführte Reproduktion

Vor der Publikation wurde eine frisch entpackte Kopie des Original-ZIP mit **Python 3.12.16 und SymPy 1.14.0**, bei aktiven Assertions, vollständig reproduziert:

```sh
python3 -B alles_pruefen.py
```

Vom Repository-Stamm aus kann derselbe lesende Prüfer nach Installation der enthaltenen `requirements.txt` so aufgerufen werden:

```sh
python3 -B research/rax_cqg/dust_collapse/native_randrelation_mehrgeburt_v0_1/alles_pruefen.py
```

Der Lauf endete mit **Exit 0**. Reproduziert wurden Theorie und Zwei-Komponenten-Zertifikat, die unabhängige Gegenrechnung aus vollständigen ursprünglichen Wirkungen, die rationale Intervallprüfung aller 32 ganzen alten Uhrboxen und der vollständige HTML-Bytevergleich. Der Standardaufruf verändert keine Ergebnisregister. Der Abschluss lautete:

```json
{
  "P3": "HOLD",
  "archive_cases": 32,
  "conditional_branch": "UNIQUE_OR_EMPTY",
  "cross_compared_covectors": 22,
  "execution_status": "PASS",
  "manifest_entries_verified": 33,
  "two_component_certificate": "PASS"
}
```

Die drei getrennt erstellten wissenschaftlichen Prüfer umfassen unter anderem 128 unabhängige Ableitungsidentitäten, 48 neue Uhr-Gewicht-Paare und 352 eingeschlossene Kovektorkomponenten. Diese lokale Reproduktion und die GitHub-Prüfungen der Repository-Integration sind getrennte Nachweise. Die Publikationsprüfung ist keine externe Replikation und kein physischer Kollapsversuch.

Inhalt, Struktur und Offline-Darstellungsabhängigkeiten des HTML-Berichts wurden geprüft. Eine zusätzliche visuelle mobile Browserprüfung konnte in der Arbeitsumgebung mangels ausführbarer Browserinstallation nicht abgeschlossen werden.

## 4. Offene Fragen und begrenzter Anschluss

**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.** Physikalischer Randimpuls und Materietransfer bleiben **NOT_DERIVED**, eine gemeinsame physikalische Anfangspräparation **NOT_PROVED**. Die vollständige stationäre Verklebung der einzelnen Archivfälle ist durch diesen Lauf nicht bewiesen.

Der neue [Anschlussvertrag](../native_randrelation_mehrgeburt_v0_1/Anschlussvertrag.md) ist **NEXT_CONTRACT_NOT_RUN**: Aus der reduzierten vollständigen alten Wirkung sind die 26 verbleibenden freien Gleichungen samt vollständiger Jacobi-Matrix abzuleiten; die 32 Originalfälle werden unter beiden alten Kernelverträgen getrennt bilanziert, insgesamt 64 benannte Fälle. Die ursprünglichen Terminaldaten und Variationsmasken bleiben erhalten. Vor neuen Nullstellenrechnungen ist der genaue Status gehaltener Randwerte zu klären; bloße Residuenintervalle mit Nullinhalt gelten nicht als Existenznachweis.

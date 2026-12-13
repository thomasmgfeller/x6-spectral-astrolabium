# Native Mehrgeburtskonsistenz: Publikationsprüfung und Formelerratum

Stand: **8. Dezember 2026, Europe/Zurich**.

Diese Publikation übernimmt die 45 Dateien des abgeschlossenen Originalpakets einschließlich `SHA256SUMS` unverändert nach [`native_mehrgeburtskonsistenz_v0_1/`](../native_mehrgeburtskonsistenz_v0_1/). Auch das [Original-ZIP](../packages/CST_DUST_Native_Mehrgeburtskonsistenz_Pruefpaket.zip) wird bytegleich veröffentlicht. Dieser gesonderte Publikationshinweis gehört nicht zum eingefrorenen Paket und ändert keine seiner Eingaben oder Ergebnisregister.

## 1. Erratum: fehlendes Pluszeichen in einer ergänzenden Herleitung

In [`audit_ordnung/ORDNUNG.md`, Abschnitt 4](../native_mehrgeburtskonsistenz_v0_1/audit_ordnung/ORDNUNG.md#4-ausschlusszeugnis-v15-und-gehaltene-reaktion-v3), fehlt in der dargestellten N26-Formel das Pluszeichen zwischen den beiden Geburtsbeiträgen. Richtig lautet die Gleichung:

\[
\Delta E^{26}_{T_{15}}
=-4a\left[w_{23}(T_{23}-T_{15})
+w_{24}(T_{24}-T_{15})\right]<0.
\]

Die beiden Beiträge werden **addiert**. Der [Hauptbericht, Abschnitt 7](../native_mehrgeburtskonsistenz_v0_1/README.md#7-das-strikte-ausschlusszertifikat-an-v15), das daraus erzeugte [HTML](../native_mehrgeburtskonsistenz_v0_1/CST_DUST_Native_Mehrgeburtskonsistenz.html), die ausführbaren Prüfer und die [Validierung](../native_mehrgeburtskonsistenz_v0_1/Validierung.json) enthalten bereits diese korrekte Summe. Es handelt sich um einen Textfehler in der ergänzenden Markdownherleitung; keine Rechnung und kein Ergebnisregister wird durch dieses Erratum geändert. Die ursprüngliche Datei bleibt zur vollständigen Nachvollziehbarkeit des archivierten Pakets erhalten.

## 2. Herkunft und unveränderte Artefakte

Ausgangsstand ist [PR #461](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/461), Commit [`e02a0df9b43ae70808d640923b0e4f65336d8b6c`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e02a0df9b43ae70808d640923b0e4f65336d8b6c). Alle elf ursprünglichen Eingabedateien und die fünf gesonderten Herkunftsdateien wurden zusätzlich gegen die Repository-Dateien und Git-Blob-Identitäten dieses Ausgangsstands verglichen: **16 von 16 stimmen bytegenau überein**.

| Artefakt | Bytes | SHA-256 |
| --- | ---: | --- |
| Original-Prüfpaket, 45 Archivmitglieder | 272907 | `8ba3594098790a026a2505d817fd39875f6c24031ccd8b1c3fe113421ec70707` |
| Eigenständiger HTML-Bericht | 41939 | `f86e4c9c367487e87a36cddfe6176ade57554e8b2248cf50939c0e21450e198e` |
| Validierungsregister | 5204 | `59dbe4558f666cac85ec854cf1432bf31772356b41b63286d83d416b41471561` |

Das ZIP wurde vollständig auf CRC, Mitgliedschaft und Inhaltsbytes geprüft. Alle 44 Einträge seines `SHA256SUMS` stimmen. Die separat gespeicherten HTML- und JSON-Ausgaben sind bytegleich mit den entsprechenden Paketdateien. Lizenz, NOTICE, der ursprüngliche Prüfplan, dessen ausdrücklicher Nachtrag und der erste negative Quellenbefund bleiben erhalten. Der feste ZIP-Zeitstempel ist Reproduktionsmetadatum und keine externe Präregistrierung.

## 3. Tatsächlich ausgeführte Reproduktion

Der dokumentierte Prüfer wurde mit **Python 3.12.16 und SymPy 1.14.0** bei aktiven Assertions in einer gesonderten Kopie des entpackten Originalpakets ausgeführt:

```sh
python3 -B alles_pruefen.py
```

Vom Repository-Stamm aus lautet derselbe Aufruf:

```sh
python3 -B research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/alles_pruefen.py
```

Der Lauf endete mit **Exit 0**. Die Ordnungsprüfung beider vollständiger Koeffizientenfamilien, die vollständige symbolische Variation, die Rohkoordinatenbrücke, die Randrollenprüfung, die exakten rationalen Differenzen und der HTML-Bytevergleich wurden reproduziert. Das vollständige Dateiinventar wurde vor und nach dem Lauf geprüft. Der Standardaufruf schreibt keine Ergebnisdateien.

Der tatsächliche Abschluss des Prüfers lautet:

```json
{
  "execution_status": "PASS",
  "source_identity_status": "FAIL_GEOMETRIC_KERNEL_IDENTIFICATION",
  "native_consistency": "EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT",
  "cross_checked_derivatives": 612,
  "P3": "HOLD",
  "manifest_entries_verified": 44
}
```

Ein zusätzlicher Quellencheck ohne Import der Paketprüfer bestätigt die irreflexiven transitiven Ordnungen, das N23-Anfangsideal, die unveränderten sechs alten Sonderpaare und die v15-Koeffizienten `(-8,0)` beziehungsweise `(-8,-8,0)`. Die Publikationsprüfung ist keine neue externe Replikation, keine Blindprüfung und kein physischer Kollapsversuch. Der lokale Reproduktionslauf und die anschließend auf GitHub sichtbaren CI-Läufe sind getrennte Prüfungen.

## 4. Geltungsbereich und Anschluss

Der Ausschluss gilt für die unveränderte Übernahme einer bereits unter derselben Kernfassung stationären vollständigen N23-Geschichte, bei erhaltenen alten freien Gleichungen, strikt positiven neuen Gewichten, streng ordnungserhaltenden Uhren und ohne ergänzende Kompensationskräfte. Er gilt getrennt für `pure_BD` und `archived_pairs`. Die sechs alten Modifikationen sind dokumentierte Modelländerungen; gleiche Erweiterungsdifferenzen machen die alten stationären Zustände der beiden Varianten nicht identisch.

Gemeinsam neu gelöste vollständige Geschichten, eine gemeinsame exakte Präparation ab einem kleineren Anfangsideal oder ein gesondert begründeter Randvertrag werden dadurch nicht ausgeschlossen. Physischer Materietransfer und physischer Randimpuls bleiben **NOT_DERIVED**, eine gemeinsame exakte Anfangspräparation **NOT_PROVED**. **P3 bleibt HOLD; die acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**

Der genau begrenzte nächste Auftrag steht im [Anschlussvertrag](../native_mehrgeburtskonsistenz_v0_1/Anschlussvertrag.md): die bedingte native Randrelation des tatsächlichen Zwei-/Dreigeburtsblocks. Sein Status bleibt **NEXT_CONTRACT_NOT_RUN**.

# Reduzierte native Verklebung: Publikationsprüfung

Stand: **8. Dezember 2026, Europe/Zurich**.

Diese Publikation übernimmt die **69 Dateien** des abgeschlossenen Originalpakets einschließlich `SHA256SUMS` unverändert nach [`native_reduzierte_verklebung_v0_1/`](../native_reduzierte_verklebung_v0_1/). Auch das [Original-ZIP](../packages/CST_DUST_Reduzierte_Native_Verklebung_Pruefpaket.zip) wird bytegleich veröffentlicht. Dieser gesonderte Publikationshinweis gehört nicht zum versiegelten Paket. Die Repository-Einstiege und übergeordneten Quelleninventare ergänzen dessen Auffindbarkeit, ohne wissenschaftliche Eingaben oder Ergebnisregister zu verändern.

## 1. Ausgangspunkt und genaues Ergebnis

Die Studie führt den [Anschlussvertrag des vorherigen Pakets](../native_randrelation_mehrgeburt_v0_1/Anschlussvertrag.md) aus. Veröffentlichter Ausgangspunkt ist [PR #463](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/463), Commit [`5edbfaad828886c1a181a6f34ce89f82b4d56d83`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5edbfaad828886c1a181a6f34ce89f82b4d56d83).

Die vollständige Darstellung steht im [Hauptbericht](../native_reduzierte_verklebung_v0_1/README.md) und im [eigenständigen HTML-Bericht](../native_reduzierte_verklebung_v0_1/CST_DUST_Reduzierte_Native_Verklebung.html). Das [Validierungsregister](../native_reduzierte_verklebung_v0_1/Validierung.json) und das [Integrationsregister](../native_reduzierte_verklebung_v0_1/Integrationsregister.json) halten Ergebnisse, Fallzuordnung und Beweisgrenzen fest.

Für N25 und N26 wurden unter beiden alten Kernvarianten sämtliche 26 verbleibenden freien Gleichungen und die vollständigen 26×26-Jacobi-Matrizen hergeleitet. Das sind **104 Einzelgleichungen und 2.704 symbolische Matrixeinträge**. Die rationale Prüfung umfasst die 32 ursprünglichen Archivfälle unter beiden Kernen, insgesamt 64 benannte Fälle, mit 1.664 Gradienten- und 43.264 Jacobi-Intervallen.

| Vertrag und Bereich | Ergebnis | Geltungsbereich |
| --- | --- | --- |
| `pure_BD`, 32 ursprüngliche Archivfälle | Alle 32 aktuellen alten Archivboxen ausgeschlossen | Die freie Gewichtszeile w21 ist über der ganzen jeweiligen Box einschließlich ihrer gehaltenen Parameter strikt negativ. Andere Boxen werden nicht ausgeschlossen. |
| `archived_pairs`, alle 32 Fälle | Uniforme vollständige Zertifikate und reduzierte Existenz | Für jedes feste gehaltene Parameter-Tupel genau eine vollständige Lösung in der ursprünglichen Vollbox; ihre Projektion bleibt in der jeweiligen aktuellen alten Archivbox. |
| `archived_pairs`, neun zusätzliche Bildinklusionen | Eindeutigkeit auf der ganzen aktuellen alten Projektionsbox | Für jedes gehaltene Parameter-Tupel genau eine reduzierte Lösung; die reduzierte Jacobi-Matrix ist auf der ganzen benannten alten Box mit diesen Parametern regulär. |
| `archived_pairs`, übrige 23 Fälle | Eindeutigkeit und Regularität im kompatiblen Hebungsbereich | Die rekonstruierte neue Lösung muss in der ursprünglichen neuen Vollbox liegen. Die fehlende weitergehende Einschließung beweist keine Mehrdeutigkeit. |

Die neun Fälle mit vollständiger Bildinklusion sind N25 heavy/light für m=26,27 sowie N26 heavy/light für m=26,27 und zusätzlich N26 heavy für m=25. Die übrigen 23 Fälle behalten ihre uniforme reduzierte Existenz. Alle 32 zertifizierten reduzierten Lösungen sind regulär.

Das gemeinsame Gegenzeugnis des reinen Kerns besitzt die nach außen gewählte rationale Schranke

\[
-0{,}83783563\le F^{\rm pure}_{w_{21}}\le-0{,}66489095<0.
\]

Es wird unmittelbar aus den alten Originalkoeffizienten geprüft; die Elimination des neuen Blocks verändert diese alte Gewichtsgleichung nicht. Die positiven Resultate des modifizierten Kerns stammen aus vollständigen Kontraktionszertifikaten, nicht aus nullhaltigen Residuenintervallen. Ihre geprüften radiusgewichteten Schranken erfüllen `q ≤ 0.007420014988593859 < 1` und `b ≤ 0.045820289989903262 < 1`.

Die sechs alten Geräte-/Linkänderungen bleiben ausdrücklich benannte Modellannahmen. Der frühere negative Kernelidentitätsbefund bleibt erhalten. Weder ihre erfolgreichen Zertifikate noch die übereinstimmenden neuen Blockdifferenzen erklären `archived_pairs` zum physikalisch richtigen CST-Kern oder übertragen dessen alte Lösungen auf `pure_BD`.

## 2. Unveränderte Artefakte und geprüfte Herkunft

| Artefakt | Bytes | SHA-256 |
| --- | ---: | --- |
| Original-Prüfpaket, 69 Archivmitglieder | 1320136 | `3f929faf15ebae201b9cf9b259a29e9077b00225cc68d79b0415a11676805dc1` |
| Eigenständiger HTML-Bericht | 42336 | `a20ae07e0e5ab7abe6cb138ad3a371df1adc4528e6e660f31b78f5c3ffece9b2` |
| Validierungsregister | 6857 | `8d8596353c3c43c8bb3c65a1611bff80fc4da19021d2dabd8d2fa2ec70981a36` |

Die Publikationsprüfung bestätigt ZIP-CRC, eindeutige Mitgliedschaft und alle Inhaltsbytes. Die 69 Archivmitglieder sind mit dem Studienverzeichnis bytegleich; sämtliche **68 Einträge** in `SHA256SUMS` stimmen. Die sieben direkten Vorstudienquellen, 28 Herkunftsquellen und die ausschließlich zur Darstellung verwendete Rendererquelle wurden gegen ihre tatsächlichen Git-Objekte im Ausgangscommit geprüft: **36 von 36 stimmen bytegenau überein**. Auch alle 18 im Validierungsregister verzeichneten Artefakthashes stimmen.

`LICENSE`, `NOTICE`, Prüfplan, Herkunftsbelege und ursprüngliche Ergebnisregister bleiben erhalten. Der interne Prüfplan entstand nach der ersten Quellensichtung; er wird nicht als blinde oder externe Präregistrierung ausgegeben. Das ZIP und dieser Publikationshinweis liegen außerhalb des versiegelten Studienverzeichnisses, dessen gewöhnlicher Prüfer ein vollständiges, genau festgelegtes Dateiinventar verlangt.

## 3. Tatsächlich ausgeführte Reproduktion

Vor der Publikation wurde zuerst der vollständige Erzeugungslauf mit `python3 -B alles_pruefen.py --write-summary` ausgeführt. Anschließend wurde eine frisch entpackte Kopie des Original-ZIP mit **Python 3.12.16, SymPy 1.14.0 und mpmath 1.3.0**, bei aktiven Assertions, vollständig lesend reproduziert:

```sh
python3 -B alles_pruefen.py
```

Vom Repository-Stamm aus lautet der entsprechende Aufruf nach Installation der im Paket benannten Abhängigkeiten:

```sh
python3 -B research/rax_cqg/dust_collapse/native_reduzierte_verklebung_v0_1/alles_pruefen.py
```

Beide Läufe endeten erfolgreich. Der frische ZIP-Replay benötigte **34,501 Sekunden** und endete mit **Exit 0**. Die Inhaltsbytes und Änderungszeitstempel sämtlicher 69 Dateien waren danach unverändert. Der Standardaufruf ist lesend und prüft das vollständige Paketmanifest vor und nach der Reproduktion.

Reproduziert wurden die vollständigen Wirkungs- und Reduktionsidentitäten, die tatsächlichen Schur-Komplemente, die rationalen Intervallregister aller 64 Fälle, alle 32 ursprünglichen Vollzertifikate und die 45 bereits archivierten Bildschnitt-Schritte der neun engeren Fälle. Die Integration bestätigt die neun vollständigen Bildinklusionen anhand von 96 neuen Komponentenvergleichen, 832 alten freien Koordinatenvergleichen und 640 gehaltenen Parameteridentitäten. Neue Nullstellen, neue physikalische Parameter und neue Intervallunterteilungen wurden dabei nicht gewählt.

Die wissenschaftlichen Implementierungen und ihre Herkunftsquellen sind im Paket getrennt dokumentiert. Die Publikationsprüfung ist **keine externe Replikation**, kein Blindtest und kein physischer Kollapsversuch. Inhalt, Struktur, Anker und lokale Begleitlinks des HTML-Berichts wurden geprüft; eine zusätzliche visuelle Browserprüfung wurde nicht ausgeführt. Das Validierungsregister kennzeichnet dies als `OFFLINE_STRUCTURAL_CHECKS_ONLY` und `NOT_RUN_UNAVAILABLE`.

Die hier dokumentierten lokalen Reproduktionen und die GitHub-Prüfungen der Repository-Integration sind getrennte Nachweise. Dieser Hinweis nimmt keinen Erfolg späterer CI-Läufe vorweg; deren Status ist am zugehörigen Pull Request gesondert zu prüfen.

## 4. Gemeinsame Randwerte und physikalische Grenzen

Innerhalb jeder heavy-/light-Familie teilen alle 16 Fälle dieselben gehaltenen alten Parameterintervalle. Die uniformen Zertifikate gelten deshalb punktweise auch für ein gemeinsam gewähltes Parameter-Tupel dieser Familie. Die vollständigen freien alten Lösungen dürfen zwischen den Fällen verschieden sein.

Der gehaltene Kragen enthält frühe und späte Daten. Nur `{0,1,2,3}` bildet das frühe Anfangsideal; der gesamte gehaltene Uhrkragen `{0,1,2,3,7,8,9,10}` ist keines. Die nachgewiesenen stationären Randwertsätze liefern deshalb noch keine ausschließlich aus frühen Daten bestimmte retardierte Entwicklung. Eine gemeinsame vollständige physikalische Anfangspräparation, physikalischer Materietransfer und ein physikalischer Randimpuls bleiben nicht hergeleitet.

**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.** Die getrennten alten Kernelverträge, das feste Nullstratum und sämtliche bisherigen freien Uhrgleichungen bleiben erhalten.

## 5. Genau begrenzter Anschluss

Der neue [Anschlussvertrag](../native_reduzierte_verklebung_v0_1/Anschlussvertrag.md) betrifft die **frühen mathematischen Randkovektoren der vollständig stationären Geschichten**. Er fragt, ob N25 und N26 bei demselben gehaltenen alten Randkragen und demselben Terminalgewicht neben ihren frühen Koordinaten auch diese konjugierten mathematischen Randdaten teilen.

Der Folgeauftrag enthält ein endliches Budget, die vollständige Normierungs- und Randrollenprüfung, vier frühe Gewichtsidentitäten und die Uhrverschiebungsbilanz. Sein Status bleibt **NEXT_CONTRACT_NOT_RUN**. Weder die dafür vorgesehenen zusätzlichen Bildschnitte noch der neue Kovektorvergleich sind Teil der hier veröffentlichten Ergebnisse.

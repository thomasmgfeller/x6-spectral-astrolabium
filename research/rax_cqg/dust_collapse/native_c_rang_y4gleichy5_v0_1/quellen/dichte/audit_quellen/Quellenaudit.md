# Früher Quellen- und Eingabegateaudit: Dichtegleichungen und δ45

**PASS für die gebundenen Eingaben. Keine wissenschaftliche Konstruktion oder neue Boxbewertung ausgeführt.**

Der vollständige Anschlussvertrag `quellen/delta45/Anschlussvertrag.md` wurde gelesen. Er ist durch SHA-256 `b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba` gebunden. Die zulässigen nächsten wissenschaftlichen Schritte sind darin vorbestimmt; dieser Audit führt keinen davon aus. Er prüft Quellbytes, bestehende Nachweise, Namen, Indizes, Originalslots und Fallherkunft, bevor der neue Plan versiegelt wird.

## 1. Unveränderte wissenschaftliche Quellen

Unter `quellen/delta45` liegen genau **369 Dateien** der veröffentlichten stationären Differenzgleichungsstudie. Ihr vollständiges Manifest hat SHA-256 `797f12b520411c21007689b10c2b2c22bfe4f63d00f12535e27565d2ab4c4920` und umfasst 368 Einträge plus die Manifestdatei selbst. Alle **acht** verschachtelten vollständigen Manifeste bestehen einschliesslich der Mitgliedschaftsprüfung. Alle **zehn** im neuen Vertrag genannten Dateihashes stimmen mit den Quellen und mit der Vertragstabelle überein. Die vier Siegel der Vorstudie und das Inventar ihrer 310 Faktorzeugen-Quelldateien stimmen ebenfalls vollständig.

Die wissenschaftliche Quelle ist PR **471** mit Mergecommit `bf51cabad93f304cd58778ef061b40206838c30c` und Git-Baum `6bd7eed3f65303ae6e36d7a6b167b8033bcbdff2`. Jede der 369 lokalen Dateien wurde gegen ihren Git-Blob im bereits abgerufenen veröffentlichten Main-Baum verglichen; zusätzlich sind ihre SHA-256-Werte gespeichert. Der Rootprozess bestätigte den gebundenen Mainstand live für den neuen Auftrag. Der portable Prüfer selbst braucht kein Netz und keinen Git-Checkout. Er prüft die einzeln gebundenen lokalen Bytes gegen den archivierten Baumbeleg und die getrennten Mergebelege.

Modell, Kernel, Normierung, Residuenfolge, Heldaten und Nullgewichte bleiben durch diesen vollständigen Dateivergleich erhalten. Der Audit ersetzt keine Quelle durch einen späteren Veröffentlichungstext. Die historischen Publikations- und Replay-Vorbehalte im eingefrorenen Paket bleiben unverändert; die späteren tatsächlichen Belege werden separat zugeordnet.

## 2. Feste Originalzeilen und aktive Variablen

| Ordnung | D4 | D5 | Terme je Zeile | Aktive Variablen |
| --- | --- | --- | ---: | ---: |
| N25 | `density_w4`, G-Index 0 | `density_w5`, G-Index 1 | 9 | 46 |
| N26 | `density_w4`, G-Index 0 | `density_w5`, G-Index 1 | 9 | 48 |

Die nullbasierten Indizes stimmen mit beiden gespeicherten F-/G-Labelregistern und dem Familienregister überein. Die ausgewählten F- und G-Zeilen sind als gespeicherte Termstrukturen identisch. Alle rationalen Koeffizienten, Vorzeichen, Namen und positiven ganzzahligen Exponenten werden in ihrer ursprünglichen Darstellung geprüft. Die vorhandenen Monome sind eindeutig. Ihre Variablen sind der vollständigen aktiven Quellenmenge zugeordnet; die Zeilen sind pbar-frei. Die lexikographische Folge stimmt mit beiden Vorstudienregistern überein. Es entstehen keine pbar-Intervalle und keine Ersatzzeilen.

Der Audit speichert nur die Hashes und die Metadaten der vorhandenen Zeilen. Er konstruiert weder Sρ oder Hρ noch K oder E, führt keine monische Division aus und prüft keine vermutete Austausch-Symmetrie.

## 3. Vollständige Herkunft derselben 32 Archivfälle

Fallfolge bleibt N25/N26, jeweils heavy/light, jeweils m=20,…,27. Die bisherige bewährte reine Quellenprüfroutine wird nach Kontrolle ihres gebundenen Codehashes erneut ausgeführt; ihr Ergebnis muss bytegenau dem archivierten Quellenaudit entsprechen. Sie importiert keinen wissenschaftlichen Rechenkern.

Bestätigt sind **32 vollständige final_state-Hashketten**, **32 vollständige historische Fallhashes**, **1632 Zustandsintervallpaare**, **1504 aktive Variablenintervalle**, **576 gehaltene Parameterpaare** und **128 feste Nullgewichte**. Die fünf bereits archivierten Verengungsschritte je Fall werden ausschliesslich als gespeicherte Herkunftskette gelesen und auf deren bestehenden Einschluss-/Endpunktbeziehungen geprüft. Es wird keine neue Kontraktion oder Wurzelberechnung durchgeführt.

Das neue Gate bindet die full-final_state-Hashes zusätzlich an beide A/R-Intervallregister und das Integrationsregister der unmittelbaren Vorstudie. Die Originalslots bleiben injektiv: y4 und y5 sind die ursprünglichen Uhrplätze 4 und 5; tau/W bezeichnen die jeweiligen Terminalplätze 24 bzw. 25. Die w15-, w17-, w20- und w22-Intervalle bleiben [0,0], ohne die zugehörigen freien Uhren zu entfernen. Alle gehaltenen Intervalle sind unverändert.

Die A/R- und Faktorintervalle werden nur gelesen und miteinander verglichen. Die Vorstudie liefert weiterhin 32 positive A-Untergrenzen, 32 strikt nullhaltige R-Intervalle, je acht formale R-Terme und 32 UNDECIDED / Rang OPEN. Diese vorhandenen Daten sind Konsistenzvoraussetzungen; sie werden in diesem Gate nicht neu ausgewertet.

## 4. Existenz und M-Regularität getrennt

**Stationäre Existenz:** Für jeden Fall wird der ursprüngliche vollständige Existenz-/Eindeutigkeitsnachweis einschliesslich Archivwurzel-Erhaltung und unverändertem final_state zugeordnet. Im Gate-JSON steht je Fall `inherited_existence_status: PASS`, mit ursprünglichem Zertifikatszeiger und Hash des vollständigen Zertifikatsdatensatzes. Der vollständige historische Fallhash bleibt `original_source_case_sha256`; der Zustandsinhalt bleibt durch `source_final_state_sha256` gebunden.

**M-Regularität:** Das vorhandene Register `quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Integrationsregister.json` weist für alle 32 stationären Fälle `REGULAR_BY_EXACT_SCHUR_FACTORIZATION` aus. Seine genaue Faktorisierung lautet im gespeicherten Nachweis `det(G_u)=det(J)*det(B)`. Die dafür bereits zertifizierten Voraussetzungen werden separat gelesen:

- Die ursprüngliche Innen-J-Regularität ist durch die gespeicherte Schranke `0 ≤ original_q < 1` und ihren unveränderten Herkunftszertifikatswert gebunden.
- Bei **24 Fällen** ist der vierdimensionale Antwortblock durch sein ursprüngliches nullfreies Determinantenintervall zertifiziert (`ORIGINAL_FIXED_LEIBNIZ_INTERVAL`).
- Bei **acht Fällen** liefert der bereits ausgeführte feste Blocknormtest `r4 < 1` das Zertifikat `UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM`.

Die Fallmenge, Theorieprämissen, Antwortzertifikate, Quellhashes und gespeicherten Mischkartenstatus stimmen überein. Das Gate berechnet weder J, B oder M neu noch eine neue Norm, Determinante oder inverse Matrix. Die geerbte Aussage betrifft die vorhandenen stationären Lösungen und zertifizierten Bereiche. Eine Rangübertragung von C auf D_q u darf sich auf diese ausdrücklich benannte geerbte M-Regularität beziehen; sie folgt nicht allein aus dem Existenzstatus.

## 5. Tatsächliche Ausführungsbelege als getrenntes Material

`audit_quellen/Vorstudie_Validierung.json` ist die unveränderte veröffentlichte tatsächliche Validierung der Vorstudie, SHA-256 `97f8de21d2a3c7c79c1b18ad772c6a92df8b1a83938184db19fac71f74d79803`. Sie liegt ausserhalb der 369 wissenschaftlichen Quelldateien. Der Gateprüfer kontrolliert darin beide beobachteten Schlussreplays: jeweils zwölf Stufen, Exitcode null, kein Timeout, leere Fehlerausgabe und byteidentisches stdout. Alle 369 Vorher-/Nachher-Einträge bleiben innerhalb jedes damaligen Laufs in Mitgliedschaft, Bytes, Änderungszeiten und Modi erhalten. Ihre Dateihashes passen vollständig zu den jetzigen Quellen.

Die eingebetteten Erstlaufrecords entsprechen den archivierten Originaldateien. Der Beobachter-Codehash passt zu beiden Laufrecords. Der ursprüngliche ZIP-Hash `461600007fe48c851c452d45ab92431ccf9d69d8d2f5dc1c1302f212a43e7bca` ist gegen den veröffentlichten Artefaktbeleg gebunden. Das alte ZIP wird nicht nochmals kopiert oder ausgeführt; die vollständigen entpackten Quellen sind vorhanden. Ein Veröffentlichungshinweis ersetzt weder die Quelle noch diese tatsächlichen Prozessbelege.

## 6. Reproduktion des Eingabegates

Im neuen Studienroot:

```bash
python -B audit_quellen/quellen_pruefen.py --check
```

Ohne Optionen gilt dieselbe schreibfreie Prüfung gegen `audit_quellen/Quellenaudit.json`. `--emit-json` erzeugt denselben deterministischen Bericht ausschliesslich auf stdout; der Prüfer besitzt keinen Schreibmodus. Er benötigt nur die Python-Standardbibliothek und die gebundenen Dateien im Paket. Absolute Hostpfade aus alten Laufrecords werden als historische Daten behandelt und nicht geöffnet oder ausgeführt.

Der tatsächlich beobachtete Check ist unter `Gate_Check_Prozess.json` dokumentiert: Exitcode **0**, leeres stderr, **375 überwachte Quellen-/Gate-Dateien** in Mitgliedschaft, Bytes, Änderungszeiten und Modi unverändert. Die beobachtete Dauer war 0.987753804 Sekunden. Codehash: `5a8521cbc5e03d1103897e8ee899c71f19a71cb8bfb531cb19f92de765219a74`. Gate-JSON-Hash: `29cea1fc914286ed4f840c3c4e4a6f40f5fec7407016b5eef0a41e64a6b477e7`.

**Gatefreigabe:** Quellen und vorhandene Nachweise bestehen. Neue wissenschaftliche Konstruktionen und Polynomintervallbewertungen bleiben in diesem Audit jeweils **0**. Die wissenschaftlichen Erstläufe benötigen weiterhin den vorab gebundenen Plan und die vorgesehenen Phasensiegel. P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Die bestehenden physikalischen NOT_DERIVED-/NOT_PROVED-Grenzen bleiben erhalten.

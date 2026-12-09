# Publikationsnachweis: stationäre Differenzgleichung für δ45

Stand: 9. Dezember 2026, Europe/Zurich.

Diese Publikation übernimmt das abgeschlossene Paket
[native_delta45_stationaer_v0_1](../native_delta45_stationaer_v0_1/README.md),
sein unverändertes
[Reproduktionsarchiv](../packages/CST_DUST_Stationaere_Differenzgleichung_Reproduktion.zip)
und den getrennt gespeicherten
[tatsächlichen Ausführungsnachweis](CST_DUST_Stationaere_Differenzgleichung_Validierung.json).
Die 369 wissenschaftlichen Paketdateien werden byteidentisch übernommen.
Die Hauptübersicht und die Staubballübersicht erhalten aktuelle Verweise;
die bereits versiegelten Ergebnisse und historischen Verträge bleiben erhalten.
Es werden keine zusätzlichen wissenschaftlichen Versuche mitpubliziert.

## 1. Herkunft und Gegenstand

Die unmittelbare Quelle ist die Faktorzeugen-Studie aus
[PR #470](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/470),
die bereits auf `main` zusammengeführt wurde. Der gebundene Mergecommit ist
[`def792efef5c3beec985bde72b56cfb244fdf294`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/def792efef5c3beec985bde72b56cfb244fdf294).
Ihre vollständigen 310 Dateien liegen unverändert unter
`native_delta45_stationaer_v0_1/quellen/faktorzeugen/`.

Die Vorstudie hatte für zwei festgelegte Rangzeugen die exakten Wertebereiche
auf sämtlichen vollständigen kartesischen Archivboxen bestimmt. In allen
32 Fällen enthielt allein der Faktor `y4-y5` null. Die neue Studie untersucht
deshalb die zusätzliche Information zweier ursprünglicher stationärer
Gleichungen über diese Differenz. Die Auswahl bleibt N25/N26 × heavy/light ×
m=20,…,27. Weder Zustandsboxen noch gehaltene Daten, Slotabbildungen oder
Nullgewichte werden verändert.

Gelesen werden genau `flow_y4` und `flow_y5`, G-Zeilen 12/13 für N25 und
13/14 für N26, jeweils zusätzlich gegen die Quelllabels geprüft. Die
lexikographisch geordneten aktiven Variablenlisten enthalten 46 beziehungsweise
48 Namen. Die ausgewählten und abgeleiteten Polynome sind frei von pbar.

## 2. Wissenschaftlicher Befund

Für `S_N=F4_N+F5_N` und `H_N=F4_N-F5_N` ist die eindeutige monische
Restidentität exakt geprüft:

```
H_N = A_N (y4-y5) + R_N,
R_N unabhängig von y4,
R_N = H_N|y4=y5.
```

Die beiden ursprünglichen Gleichungen bleiben durch
`F4=(S+H)/2` und `F5=(S-H)/2` erhalten. Eine Austausch-Symmetrie des gesamten
Modells wird nicht vorausgesetzt. Die Restsubstitution ist eine algebraische
Definition und setzt keine Gleichheit der beiden Uhrvariablen in die
Zustandsboxen ein. Die Hauptrechnung verwendet die festgelegte Monomregel;
die unabhängige Fraction-Implementierung verwendet eine eigene sparse
Langdivision und prüft sämtliche Koeffizientenzellen von sechs Identitäten.

A besitzt sechs beziehungsweise sieben Terme. Die beiden Restpolynome
besitzen jeweils acht nichtverschwindende Terme. Auf allen 32 Archivboxen
ist die gespeicherte A-Untergrenze strikt positiv. Sämtliche R-Intervalle
enthalten null strikt im Innern; keines ist `[0,0]` und keines ist nullfrei.
Daher greift keine der beiden vorab festgelegten Entscheidungsregeln:
**32 Entscheidungen bleiben UNDECIDED, alle 32 Rangstatus bleiben OPEN.**

Ein formal nichtverschwindendes R-Polynom beweist keinen nichtverschwindenden
Restwert auf der stationären Lösungsmenge. Ein nullhaltiges Intervall
beweist dort auch keinen Nullpunkt. Die neuen A/R-Intervalle sind gültige
Einschliessungen; exakte Ganzboxbilder werden für sie nicht behauptet.
Ein gegebenenfalls verschwindender einzelner Minor würde noch keinen
Rangabfall der gesamten Matrix beweisen. Die bestehenden generischen
Rangsechs- und Regularitätsaussagen bleiben getrennte Befunde.

## 3. Umfang der Gegenrechnung

Haupt- und Gegenimplementierung lesen dieselben unveränderten Rohquellen,
erzeugen aber getrennte Symbol- und Intervallregister vor deren Vergleich.
Die Gegenrechnung importiert keinen Hauptrechenkern. Diese interne Trennung
ist weder eine externe Replikation noch ein externer Review oder ein
Beweisassistenz-Nachweis.

| Gespeicherter und vollständig verglichener Umfang | Anzahl |
| --- | ---: |
| Nichtverschwindende Koeffizientenzellen | 194 |
| A/R-Polynomintervallbewertungen je Implementierung | 64 |
| Monomdatensätze je Implementierung | 464 |
| Variablenpotenzschritte je Implementierung | 720 |
| Intervallfeld-Vorkommen | 4336 |
| Endpunktvorkommen | 8672 |
| Abweichungen | 0 |

Die Feld- und Endpunktzähler enthalten wiederholte Werte in den Rechenspuren;
sie sind keine zusätzlichen wissenschaftlichen Fälle. Das Plansiegel bindet
334 Dateien vor der ersten Konstruktion. Weitere Siegel binden beide
Symbolergebnisse vor ihrem Vergleich, die geprüften Identitäten vor der
Intervallphase und beide Intervallergebnisse vor deren Vergleich.
Interne Zeitstempel dokumentieren diese Folge, ersetzen aber keine externe
Präregistrierung. Der
[unabhängige Ergebnis-Nachaudit](../native_delta45_stationaer_v0_1/audit_unabhaengig/NACHAUDIT.md)
bestätigt die Zähler und Schlussregeln ausschliesslich anhand gespeicherter
Records, ohne neue Konstruktion oder Boxbewertung.

## 4. Tatsächlich abgeschlossene Gesamtreplays

Der externe Ausführungsnachweis dokumentiert zwei reale abschliessende Läufe
des vollständigen lesenden Prüfers, einschliesslich sämtlicher übernommenen
Vorstudien:

| Getesteter Bestand | Beobachtete Dauer | Ergebnis |
| --- | ---: | --- |
| Versiegeltes Originalpaket | 143,454270733 s | 12 von 12 Stufen PASS; Exitcode 0 |
| Frisch aus dem finalen ZIP extrahierte Kopie | 143,412052294 s | 12 von 12 Stufen PASS; Exitcode 0 |

Beide Läufe haben keinen Timeout und leere Fehlerausgaben. Alle 369 Dateien,
darunter die 310 Quelldateien, bleiben innerhalb jedes Laufs in Mitgliedschaft,
Bytes, Änderungszeiten und Dateimodi unverändert. Die vollständigen
stdout-Ausgaben beider Gesamtreplays sind byteidentisch. Zusätzlich sind
ZIP-CRC und sämtliche enthaltenen Dateibytes geprüft.

Der [Validierungsnachweis](CST_DUST_Stationaere_Differenzgleichung_Validierung.json)
enthält tatsächliche Befehle, Prozesszeiten, Exitcodes, Originalausgaben,
Vorher-/Nachher-Snapshots, Quellcode des Beobachters sowie die getrennten
fachlichen Audits. Er behauptet keine visuelle Browserprüfung; die
Berichtsprüfung ist eine deterministische Text-, Daten- und Linkprüfung.

## 5. Historische Statusfelder bleiben unverändert

Der versiegelte Bericht entstand vor den abschliessenden Gesamtreplays.
Er erklärt deshalb ausdrücklich, dass deren Erfolg erst separat zu belegen
ist. Diese zeitlich korrekte Aussage bleibt im HTML und im Paket-README
erhalten: Eine nachträgliche Umschreibung würde genau die Bytes ändern,
an denen die finalen Replays ausgeführt wurden. Der nun mitpublizierte
externe Validierungsnachweis liefert die tatsächlichen späteren Laufbelege.

Entsprechend beschreibt das archivierte Feld
`SCIENTIFIC_PACKAGE_COMPLETE; NOT_YET_PUBLISHED_TO_GITHUB` den Zeitpunkt
seiner Erstellung vor diesem Publikationsauftrag. Auch solche Felder werden
nicht rückwirkend verändert. Der neue GitHub-Commit und sein zugehöriger
Pull Request dokumentieren den Publikationsvorgang; der alte Quell-PR #470
belegt ausschliesslich die Herkunft der Vorstudie.

Die beiden unversiegelten Übersichts-READMEs stellen den aktuellen Anschluss
her: Der frühere δ45-Auftrag ist abgeschlossen. Sein ursprünglicher Vertrag
bleibt als historische Vorgabe erhalten. Der neue, unten verlinkte Vertrag
ist dagegen weiterhin nicht ausgeführt. Diese Trennung erhält die
Nachvollziehbarkeit von Plan, Versuch, Abschluss und Publikation.

## 6. Exakte Auslieferungshashes

Die folgenden Hashes wurden an den tatsächlichen Auslieferungsdateien
bestimmt. Das HTML innerhalb der Studie entspricht der ausgelieferten
Berichtsdatei.

| Datei | Bytes | SHA-256 |
| --- | ---: | --- |
| [HTML-Bericht](../native_delta45_stationaer_v0_1/CST_DUST_Stationaere_Differenzgleichung.html) | 72169 | `d6ef107a708269457177bead3e0e860c630e7bf46ea76b446de6740e6d9007d7` |
| [Reproduktionsarchiv](../packages/CST_DUST_Stationaere_Differenzgleichung_Reproduktion.zip) | 6548319 | `461600007fe48c851c452d45ab92431ccf9d69d8d2f5dc1c1302f212a43e7bca` |
| [Beobachtete Validierung](CST_DUST_Stationaere_Differenzgleichung_Validierung.json) | 554853 | `97f8de21d2a3c7c79c1b18ad772c6a92df8b1a83938184db19fac71f74d79803` |

Das interne Paketmanifest `SHA256SUMS` hat den SHA-256
`797f12b520411c21007689b10c2b2c22bfe4f63d00f12535e27565d2ab4c4920`.
Der nächste Vertrag ist durch
`b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba`
gebunden. Diese Publikationsnotiz liegt ausserhalb des versiegelten Pakets.

## 7. Reproduktion und nächste Grenze

Im entpackten Studienverzeichnis reproduziert der folgende Aufruf die
zwölf Stufen schreibfrei; die dokumentierte Umgebung der übernommenen
Vorstudien ist beizubehalten:

```bash
python -B alles_pruefen.py
```

Der [nächste feste Vertrag](../native_delta45_stationaer_v0_1/Anschlussvertrag.md)
betrifft die ursprünglichen G-Zeilen `density_w4` und `density_w5`,
Indizes 0/1 in beiden Ordnungen, auf denselben 32 Fällen. Sein Status bleibt
**NEXT_CONTRACT_NOT_RUN**. Die Veröffentlichung führt keine neue
Restfaktorisierung, Quotientenrechnung, Kontraktion oder Minorenwahl aus.

**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation und
gemeinsame N25-/N26-Bildüberlappung bleiben NOT_PROVED.

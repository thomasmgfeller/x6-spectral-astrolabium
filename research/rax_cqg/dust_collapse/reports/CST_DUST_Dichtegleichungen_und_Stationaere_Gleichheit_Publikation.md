# Publikationsnachweis: Dichtegleichungen und stationäre Gleichheit

Stand: 9. Dezember 2026, Europe/Zurich.

Diese Publikation übernimmt die abgeschlossene
[Dichtegleichungsstudie](../native_dichtegleichungen_delta45_v0_1/README.md),
ihr unverändertes
[Reproduktionsarchiv](../packages/CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Reproduktion.zip)
und den getrennten
[tatsächlichen Ausführungsnachweis](CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Validierung.json).
Alle 423 wissenschaftlichen Paketdateien werden byteidentisch übernommen.
Die beiden übergeordneten READMEs stellen den aktuellen Forschungsanschluss
her; versiegelte Quellen, Ergebnisse und historische Verträge bleiben
unverändert. Die Veröffentlichung führt keine zusätzliche wissenschaftliche
Rechnung aus.

## 1. Herkunft und feste Auswahl

Die unmittelbare Vorstudie ist der ursprüngliche Flow-Differenztest aus
[PR #471](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/471),
bereits auf `main` zusammengeführt mit Commit
[`bf51cabad93f304cd58778ef061b40206838c30c`](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/bf51cabad93f304cd58778ef061b40206838c30c).
Ihre vollständigen 369 Dateien liegen unverändert unter
`native_dichtegleichungen_delta45_v0_1/quellen/delta45/`.

Der neue Auftrag verwendet genau N25/N26 × heavy/light × m=20,…,27.
Die ursprünglichen vollständigen `final_state`-Boxen, gehaltenen Intervalle,
Slotabbildungen und Nullgewichte w15,w17,w20,w22 bleiben erhalten.
Aus den vorhandenen G-Gleichungen werden ausschliesslich `density_w4`
und `density_w5` gelesen: nullbasierte Zeilen 0/1 in beiden Ordnungen,
jeweils gegen beide Labelregister und genau neun Quellterme geprüft.
Die vollständigen aktiven Variablenlisten enthalten 46 beziehungsweise
48 Namen; Quellzeilen und abgeleitete Polynome sind pbar-frei.

## 2. Das neue stationäre Ergebnis

Für Sρ=D4+D5 und Hρ=D4−D5 liefern die vorgegebene Monomkonstruktion und
eine unabhängige monische Langdivision exakt:

```
Hrho_N = K_N (y4-y5) + E_N,
K_25 = K_26 = 16 y0 - 32 y1 + 18 y2 - 2 y3,
E_25 = E_26 = 0 als Polynome.
```

Die Rückidentitäten D4=(Sρ+Hρ)/2 und D5=(Sρ−Hρ)/2 erhalten die
ursprünglichen Gleichungen genau. Die E-Nullpolynome sind als leere
Termlisten gespeichert und durch vollständige Identitäten geprüft;
sie sind keine numerisch kleinen Restwerte. Auf allen 32 vollständigen
Archivboxen sind die gespeicherten K-Intervalle strikt negativ.

Auf der ursprünglichen stationären Lösungsmenge gilt Hρ=0. Nullfreiheit
von K und E≡0 erzwingen daher **δ45=y4−y5=0 in allen 32 Fällen**.
Der bisherige feste Minor enthält diesen Faktor und verschwindet dort.
Der Schluss benötigt keine Intervalldivision, neue Wurzel, Teilbox oder
Kontraktion. Die K/E-Intervalle werden als gültige Einschliessungen
verwendet; ein zusätzlicher Nachweis ihrer exakten Ganzboxbilder wurde
nicht ausgeführt.

Auch die alte stationäre Flow-Identität H=Aδ45+R=0 gilt auf denselben
Lösungsmengen. Daraus folgt jetzt dort logisch R=0. Das alte R bleibt
als formales Achtterm-Polynom nichtverschwindend; seine ursprünglichen
Boxintervalle bleiben unverändert echt nullhaltig. Es gibt keine neue
R-Bewertung oder Faktorisierung. Die früheren 32 UNDECIDED-Records
beschreiben weiterhin korrekt den damaligen Flow-Einzeltest. Erst der
zusätzliche, nun abgeschlossene Dichtegleichungstest entscheidet δ45.

**Ein stationärer Nullminor beweist keinen Gesamtrangabfall.** Alle 32
Rangstatus der vollständigen C-Matrix bleiben OPEN; kein exakter Rang
für C oder Dq u wird angegeben. Eine Gleichheit w4=w5 wurde nicht
untersucht. Der Auftrag beweist weder eine physikalische
Austausch-Symmetrie noch eine gemeinsame physikalische Anfangspräparation.

## 3. Gegenrechnung, Siegel und Erstprozesse

Die unabhängige Implementierung verwendet eigene Standardbibliotheks-
Fraction-Arithmetik und importiert keinen Hauptrechenkern. Beide
Implementierungen lesen dieselben unveränderten Rohquellen, erzeugen
aber getrennte Symbol- und Intervallregister vor ihrem Vergleich.

| Geprüfter Umfang | Anzahl |
| --- | ---: |
| Gemeinsame nichtverschwindende Polynomkoeffizientenzellen | 86 |
| Unabhängige Identitätszell-Vorkommen | 94 |
| K/E-Polynomintervallbewertungen je Implementierung | 64 |
| Monomdatensätze / Potenzschritte je Implementierung | 128 / 128 |
| Vergleichene Intervallfeld-Vorkommen | 960 |
| Entsprechende Endpunktvorkommen | 1920 |
| Abweichungen | 0 |

Die 86 Koeffizientenzellen gehören zu den sechs gespeicherten
Ergebnispolynomen beider Ordnungen; die 94 Vorkommen gehören zu den
sechs unabhängigen Identitätsprüfungen. Diese Zähler und wiederholte
Intervallfelder sind keine zusätzlichen wissenschaftlichen Fälle.

Das Plansiegel bindet **395 Dateien vor der ersten Konstruktion**.
Vier gestufte Siegel binden Plan und Codes, beide Symbolergebnisse vor
dem Vergleich, die geprüften Identitäten vor der Intervallphase und
beide Intervallergebnisse vor dem Vollvergleich. Die sechs tatsächlichen
Erstprozesse haben Exitcode 0, keinen Timeout und leere Fehlerausgaben.
Quellen-, Theorie- und Ergebnis-Nachaudits bestätigen die gespeicherten
Nachweise und ihre Grenzen. Interne Zeitstempel sind keine externe
Präregistrierung; eine externe Replikation, ein externer Review oder
formale Beweisassistenz werden nicht behauptet.

## 4. Tatsächlich ausgeführte abschliessende Replays

Der externe Ausführungsnachweis enthält zwei reale abschliessende Läufe
des vollständigen lesenden Prüfers einschliesslich aller Vorstudien:

| Getesteter Bestand | Gespeicherte beobachtete Dauer | Ergebnis |
| --- | ---: | --- |
| Versiegeltes Originalpaket | 141,8302858729985 s | 12 von 12 Stufen PASS; Exitcode 0 |
| Frische Extraktion des finalen ZIP | 142,36401531999945 s | 12 von 12 Stufen PASS; Exitcode 0 |

Alle **423 Dateien**, darunter **369 Quelldateien**, bleiben innerhalb
jedes Laufs in Mitgliedschaft, Bytes, Änderungszeiten und Dateimodi
unverändert. Beide Läufe haben keinen Timeout und leere Fehlerausgaben.
Die vollständigen stdout-Ausgaben sind byteidentisch. Sämtliche
423 extrahierten Dateiinhalte stimmen mit dem Original überein.

Der [tatsächliche Validierungsnachweis](CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Validierung.json)
enthält Befehle, Start und Ende, gemessene Prozesszeiten, Exitcodes,
Originalausgaben, Vorher-/Nachher-Snapshots sowie den Beobachterquellcode.
Die HTML-Prüfung bestätigt Struktur, lokale Verweise und 32 exakte
Fallabschnitte. Eine gerenderte Browserprüfung wurde mangels verfügbarer
Browser-Binärdatei nicht durchgeführt und wird nicht behauptet.

## 5. Historische Referenzen werden nicht umgeschrieben

HTML, Paket-README und interne `Validierung.json` entstanden vor den
abschliessenden Gesamtreplays. Ihre entsprechenden Pending-Felder bleiben
zeitlich korrekt erhalten. Die interne Referenz weist ausdrücklich
`is_actual_final_execution_evidence=false` aus. Der separate externe
Ausführungsnachweis dokumentiert die später tatsächlich abgeschlossenen
Läufe, ohne die getesteten Eingabebytes nachträglich zu verändern.

Auch dessen Feld `SCIENTIFIC_PACKAGE_COMPLETE; NOT_YET_PUBLISHED_TO_GITHUB`
beschreibt seinen Erstellungszeitpunkt vor dem Publikationsauftrag.
Es bleibt unverändert. Der neue GitHub-Commit und sein zugehöriger Pull
Request dokumentieren die Veröffentlichung. Der alte PR #471 belegt
ausschliesslich die Herkunft der Vorstudie. Die aktuellen Übersichten
kennzeichnen deren Dichte-Anschluss jetzt als abgeschlossen; der alte
Vertrag und seine damaligen Ergebnisrecords bleiben archiviert.

## 6. Exakte Auslieferungshashes

Die Hashes wurden an den tatsächlichen Auslieferungsdateien gelesen.
Die Berichtsdatei innerhalb der Studie ist mit dem ausgelieferten HTML
identisch. Diese Publikationsnotiz liegt ausserhalb des versiegelten Pakets.

| Datei | Bytes | SHA-256 |
| --- | ---: | --- |
| [HTML-Bericht](../native_dichtegleichungen_delta45_v0_1/CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit.html) | 59562 | `ab08627eb8f1aa6f2ed9c442249400a907848f6b7af3cbfd1caa40a0de7f6e3a` |
| [Original-Reproduktionsarchiv](../packages/CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Reproduktion.zip) | 6951810 | `2a775d51ce70505a30ee487c3556e3076b3bc7322988cadd90efe6f55d6494b1` |
| [Tatsächliche Validierung](CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Validierung.json) | 667751 | `164c20bfafab0b049743da00e8d42e8a356649be8afcf4a179e9289a63cf54fb` |

Das interne `SHA256SUMS`-Manifest hat den SHA-256
`7f931db32234c549dff7b817d67dc620721e6719e839747b04d62998e456e1a3`.
Der nächste Vertrag ist gebunden durch
`3b8ce518a3d0f78b3ec4d8544afbef62e14ffbf11eee77e77d0dd21d21c8a98c`.

## 7. Reproduktion und nächster Auftrag

Die [neue Laufumgebung](../native_dichtegleichungen_delta45_v0_1/Laufumgebung.json)
dokumentiert Python 3.12.16 und Fraction mit Standardbibliotheken.
Der vollständige Replay benötigt ausserdem die Vorstudien-Abhängigkeiten
SymPy 1.14.0 und mpmath 1.3.0 aus der
[übernommenen Laufumgebung](../native_dichtegleichungen_delta45_v0_1/quellen/delta45/Laufumgebung.json).
Im Studienverzeichnis lautet der lesende Aufruf:

```bash
python -B alles_pruefen.py
```

Der [nächste feste Vertrag](../native_dichtegleichungen_delta45_v0_1/Anschlussvertrag.md)
untersucht direkt die vollständige ursprüngliche C-Matrix unter der
bewiesenen stationären Relation y4=y5, ohne gleiche Gewichte vorauszusetzen.
Er bleibt **NEXT_CONTRACT_NOT_RUN**.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.

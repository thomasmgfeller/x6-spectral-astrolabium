# X6-SCALE · Rückstellung und zweiter Einsatz von Adresse 18

20. Dezember 2026 · Interne Modellprüfung 1.0 · P3 HOLD

Die mechanische Erweiterung von Variante A aus [#586](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/586) legt den ersten Störzustand in drei Archivachsen ab. Bei s = 5 sind die drei Arbeitsachsen für die neue Aufgabe vorbereitet. Die beiden unabhängigen Störfenster sind [1,3] und [6,8], mit absolutem Impulsbudget je 1/2. Nach s = 8 braucht der Abschluss bis s = 9 nochmals Ruhe. Das Archiv bleibt belegt.

## Lesen und prüfen

Die HTML-Fassung enthält einen offline nutzbaren Verlauf des Belastungslaufs. Die PDF enthält denselben Bericht mit einer statischen Darstellung. Die Beweise, Einschränkungen und Quellenverweise stehen auch in Forschungsbericht.md. Dort ist die Abbildung in der HTML- und PDF-Ausgabe durch die Markierung VERSUCH lokalisiert.

Das ZIP vollständig entpacken. Im Paketordner mit Python 3.12 und Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der Standardlauf kontrolliert die Prüfsummen und die Dateiübersicht, prüft das fest eingebettete Archiv von #586 in einem temporären Verzeichnis und führt dessen Standardlauf einschliesslich der verketteten Vorarbeiten aus. Die sechs aktuellen Dateien in daten/ werden im Speicher neu gebildet und byteweise verglichen. Optimierung mit -O deaktiviert die Assertions und wird abgewiesen. Mit --kurz entfällt nur der Standardlauf des Vorarchivs. Prüfsummen und die sechs neuen Berechnungen bleiben aktiv. Eine reine Integritätsprüfung ist mit `sha256sum -c SHA256SUMS` möglich. Alle Aufrufe erfolgen offline.

## Was genau wird berechnet?

| Programm | Methode und Ergebnis |
| --- | --- |
| grenzen.py | Rekonstruiert aus den Rohdaten von #579 die 22 S1- und 30 zugelassenen A7-Boxen mit den Radien aus #582. Der ausgeschlossene A7-Ast bei 8,45 bleibt ausgeschlossen. Die vier Anschlüsse aus #582 werden vorausgesetzt. Eigene Schichtzählung und rationale Nullstelleneinschliessung an beiden Geburten. Liefert Faelle.csv und Grenzen.json. |
| rang.py | Berechnet beide Determinanten durch direkte Intervallentwicklung und die faktorisierten Formeln. Machin-Identität und alternierende Reihen mit Restglied für π und sin(7). Zwei absichtlich abhängige Spaltensätze müssen Rang verlieren. Der alternative algebraische Nachweis steht im Bericht. Liefert Rang.json. |
| mechanik.py | Führt den Wechsel in die äusseren Koordinaten und unabhängig die Rückrechnung aus. Differenziert die reduzierte Nachkontaktwirkung mit rationalen Hyperdualzahlen einschliesslich der Geschwindigkeitskopplung. 82 lokale Differentialzustände, 738 Gleichungen, 68 Impulssprünge und drei absichtliche Auslassungen. Liefert Variation.json. |
| verlauf.py | Integriert mit klassischem Runge-Kutta-Verfahren vier Belastungsmuster in den separierten Koordinaten. Die Sprünge erfolgen exakt an Schrittgrenzen. Vergleicht zwei Schrittweiten für die volle Folge. Berechnet Belastung.json und Verlauf.csv. |
| rechnung.py | Verknüpft die Berechnungen und definiert die Ausgabeformate. |
| verify.py | Prüft Manifest, Herkunft, Standardlauf und Ergebnisgleichheit. |

## Spalten der Daten

Faelle.csv verwendet Semikolon als Trennzeichen. Je Zeile stehen Box, Erweiterungsmenge, Lasten und nach aussen gerundete Grenzen der Kernlagen. Die S1-Nummern bezeichnen die Reihenfolge in Zeugen.json. Die A7-Kennungen stammen aus Zentren_neu.json. Ursprüngliche Boxen und Auswahl der zugelassenen Fortsetzungen werden aus den Vorarbeiten übernommen.

Verlauf.csv verwendet Kommas. Die 513 Zeilen zwischen s = 1 und 9 liegen je 1/64 auseinander. Werte an Impulsen gelten unmittelbar nach dem Sprung. Die Spalten sind Schalter, Lagefehler, beide Energieänderungen gegenüber dem jeweiligen Zeigergrundwert und die Lagen in den entkoppelten Rechenkoordinaten. Die letzten drei Spalten Y_minus_C, D und R_minus_s beschreiben den vorbereiteten Arbeitsblock erst ab Stellung 4. Zuvor stehen dort Platzhalter null. Die Energiebuchung vor 4 zählt nur den bereits laufenden zweiten Zeiger zum neuen Block. Alle CSV-Werte der Bahn sind für die Anzeige auf acht Dezimalstellen gerundet. Die numerische Bahn ist eine Illustration mit Mittelpunktsdaten. Für die analytischen Aussagen gelten die Einschliessungen.

## Herkunft und Grenzen

[GitHub-Stand 4ede16b](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4ede16ba98599eff77a4659baa485afd4068809e/research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0). SHA-256 des eingebetteten Vorarchivs

```
0aa4c65b2c400543447c6406a9c79f6599dd2ca6ba9faffe2c26af195a1f7c30
```

Die mathematische Aussage betrifft einen fest terminierten, differenzierbar reversiblen Ablauf im angegebenen erweiterten System. Es gibt keine Behauptung über eine minimale Anzahl neu einzubauender Achsen in anderen Modellen. Die Masse, Kopplungen und Zeitskala sind Modellannahmen. Der Versuch erzeugt keine dritte Geburt. Der Pflichtlauf umfasst keine optionalen Fremdsysteme, keine externe Replikation und keine vollständige Lean-Formalisierung. Lizenz und Herkunft siehe LICENSE und NOTICE.


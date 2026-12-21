# X6-SCALE · Schalterfehler und begrenzte Kräfte

Interne Modellprüfung v1.0 vom 21. Dezember 2026, Arbeitsblock W an Adresse 18. **P3 bleibt auf HOLD.** Die Studie betrachtet zwei Einsätze, eine frei weiterlaufende Schalterachse und für jeden Einsatz eine frisch vorbereitete Zusatzachse. Der Anflug ist in den im Bericht angegebenen Bereichen R+ und L unbekannt.

## Ergebnis

Für die vier ersten Fehler und beide neuen Achsenfehler genügt je ein Betrag von höchstens 1/16’384. Beide Übergaben liegen vollständig im Zeitfenster. Die zentrierte Vorzone mit geändertem Drehpunkt und angepasster Auslese reicht bei einer Grenze von 42’523 je geprüfter Kraftkomponente aus. Die konservative Schranke ist in normierten Einheiten angegeben. Das Kopieren lässt Restfehler zu. Ein dritter vollständiger Kontakt ist bei gleicher Vorbereitung bereits nicht mehr allgemein gesichert.

Der Forschungsbericht liegt als PDF, eigenständiges HTML mit interaktivem Prüfraster, Markdown und LaTeX vor. Im HTML ist der siebte Abschnitt interaktiv. Alle Daten sind lokal eingebettet. Die Grafik und der Text bleiben ohne JavaScript verfügbar.

## Offline nachrechnen

Nach dem Entpacken im Verzeichnis dieses Dokuments mit CPython 3.12 und Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der Standardlauf verifiziert SHA256SUMS und die unveränderte [Vorarbeit #591](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/591), führt deren Standardlauf aus und rechnet alle neun neuen Ergebnisdateien im Speicher nach. Er vergleicht sie Byte für Byte. Ein Fehler führt zum Abbruch. Der Lauf benötigt ein beschreibbares temporäres Verzeichnis und einige Minuten. Abweichende Python-Versionen oder Mathematikbibliotheken können die letzte gerundete Dezimalstelle beeinflussen. Die schnelle Variante `python3 -IBS verify.py --kurz` überspringt die verketteten Standardläufe der Vorarbeiten. Die neue Rechnung läuft vollständig. Es werden keine Netzdienste benötigt.

Die Basis ist unter `basis/X6_SCALE_Flugrobustheit_Pruefpaket.zip` beigelegt. Ihr SHA-256-Wert ist `c0391d26e2a957873e8aa42ad20f23f00762168560fcab962997e5ae2fd7d0e8`. Lizenz und Herkunft sind in LICENSE und NOTICE dokumentiert.

## Prüfweg und Daten

| Programm | Methode und zugehörige Dateien in daten/ |
|---|---|
| anlauf.py | Frei reagierende Schalter- und Zusatzachse, Vorwärts- und Rücklauf mit Runge-Kutta vierter Ordnung in der Schalterstellung. |
| beweis.py | Nichtlineare Einschliessung auf 4’096 Zellen, gerichtete ganzzahlige Rundung, Intervallzeugen für verfehlte Zeitfenster in Schranken.json. |
| kraftgrenze.py | Rationale Extremwertschranken der Vorzone und des Hauptkontakts sowie Gegenrechnung direkt über zweite Ableitungen in Kraefte.json. |
| pruefpunkte.py | Exakte erste Variationen mit rationalen Zahlen, Kontrolle der Impulse, Energien und Ränge in Variation.json. |
| haupt.py | Eigendynamik beim Abschalten für neun Phasenfehler in 16 kanonischen Variablen in Abschaltung.json. |
| last.py | Glatte Lastpulse, verrichtete Arbeit und Umkehr in Glatte_Last.json. |
| kette.py | Acht Zweierfolgen mit zwei Schrittweiten in Kette.json und Kette.csv. Die Funktion rueckweg prüft alle sechs Gerätefehler allein aus dem zweiten Auslauf und dem lokalen Endzustand bei bekannten Zeit- und Lastdaten. |
| auswertung.py | Raster.json und Raster.csv sowie Zusammenstellung aller Ergebnisse. |

Die CSV-Dateien verwenden Semikolon als Trenner und Dezimalpunkte. Für Raster.csv ergeben die vier Indizes geteilt durch zwei hoch (Exponent + 1) die Startfehler σ, α, ρ, β. Beim zweiten Einsatz läuft der Schalter weiter, die Zusatzachse wiederholt hier die Vorbereitungsfehler der ersten. Die unabhängige zweite Vorbereitung wird in Schranken.json abgedeckt. `Voll=0` bedeutet, dass die freie Fortsetzung vor der Trennung die Schaltgrenze erreicht. Die Werte bei u = 1 sind dann lediglich extrapoliert. Das HTML blendet sie aus. Das Raster ergibt keine Wahrscheinlichkeiten. Der Energierest in dieser Datei betrifft die Rampe.

Kette.csv hat eine Zeile je Kontakt. Die Spalten für Eingang, Ausgang und Arbeit summieren die in Abschnitt 12 beschriebenen veränderlichen Anteile, die Arbeit ist vorzeichenbehaftet. Für die Gerätegesamtenergie kommt auf beiden Seiten der gleiche Sockel 392/25 − 4 hinzu. Die mechanische Last ist Teil der Bilanz. Die Präparation, der Zeitbezug des Lesers sowie das Einsammeln und Zurücksetzen der auslaufenden Speicher sind keine modellierten Prozesse. Das offene Rangargument in Abschnitt 13 ist von den einzelnen Lastversuchen getrennt zu lesen.

Die Schranken sind analytische bzw. intervallgestützte Aussagen unter Modellannahmen. Die integrierten Durchläufe und Gegenrechnungen sind interne numerische Kontrollen. Eine externe Replikation und ein physischer Aufbau stehen aus.

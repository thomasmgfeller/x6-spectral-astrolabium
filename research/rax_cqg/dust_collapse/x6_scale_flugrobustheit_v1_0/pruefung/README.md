# X6-SCALE · Synchronisieren bei unbekannter Fluggeschwindigkeit

Interne Modellprüfung v1.0 vom 21. Dezember 2026. Fortsetzung der [Studie #590](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/2560f8c4db0ae2957c205986053986267cf9713c/research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0) zur gleichzeitigen Korrektur von Zeigerstand und Zeigertempo. Der ankommende Träger hat jetzt auch unbekanntes Flugtempo c. Der zusätzliche Ortsversatz ε wird sowohl auf null gesetzt als auch unabhängig variiert. Die Zeigerphase ist eine reelle Lage. Alle Angaben sind normierte Modellwerte. P3 bleibt auf HOLD.

## Befund

- In F und Z aus #590 wird die vorgegebene Sollbahn bei verändertem Flugtempo verletzt. In der Geometrie R erfüllen 663 von 1’089 Anflügen die Bedingungen für beide Kontakte. Der langsamste und späteste geprüfte Anflug kehrt den laufenden Schalter in einer numerischen W0-Gegenprobe vor dem Kopierbeginn um.
- R+ verändert die Ortsmaske und beide Kontaktzonen. Für 7/8 ≤ c ≤ 9/8 und |ε| ≤ 1/16 gelten die fünf Zeitbedingungen mit positiver Reserve für das gesamte Rechteck. Alle endlichen reellen Zeigerlagen und Zeigertempi sind auf der vorbereiteten Familie zulässig. Eine technische Obergrenze für Weg, Kraft und Impuls fehlt. Der vorbereitete Vorrat beträgt zwei Einheiten.
- L lädt die zunächst ruhende Zusatzachse aus dem Flug und dem ankommenden Zeiger. Bewiesen ist der kleinere Bereich 31/32 ≤ c ≤ 33/32, 127/128 ≤ v ≤ 129/128 und |δ|, |ε| ≤ 1/64. Der Anfangsvorrat ist null.
- Beide Varianten betreffen die Synchronisierung des Zeigers mit dem Gerät. Die Fluggeschwindigkeit wird in R+ beibehalten und in L verringert. Die Schalterbewegung, die Startlage der Zusatzachse und ihr Nullimpuls sind vorbereitet. Fünf veränderliche auslaufende Lage-Impuls-Paare reichen aus und sind unter den Voraussetzungen des Berichts minimal.

Die Energie umfasst die Arbeit am Anschluss, den Schalter, die Flugbahn, die Speicher und die Kopplungen bis zum freien Auslauf. Die technische Herstellung und Wiederverwendung der Träger, Messrückwirkung, Rauschen und eine externe Replikation bleiben offen.

## Lesen und ausprobieren

Der Bericht liegt als PDF, eigenständige HTML-Datei mit interaktivem Versuch, Markdown und LaTeX vor. Die Regler im HTML-Bericht verwenden JavaScript und arbeiten offline. Die Darstellung wertet die analytischen Formeln und die ausgewählten Lastarbeiten aus. Der markierte Bereich einer Zeitgarantie ist keine empirische Wahrscheinlichkeit. Links zu GitHub dokumentieren die Vorarbeiten.

## Reproduktion

Im entpackten Ordner mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Standardlauf prüft SHA256SUMS, die eingebetteten Originalarchive und die Standardläufe der Vorgänger. Er erzeugt alle zwölf neuen Datendateien im Speicher und vergleicht sie byteweise. Die Option `--kurz` lässt nur die früheren Rechenläufe aus. Die Prüfungen benötigen aktive Assertions. Ein separater Integritätsvergleich ist unter Linux mit `sha256sum -c SHA256SUMS` möglich.

Das Original in `basis/X6_SCALE_Phase_und_Tempo_Pruefpaket.zip` hat SHA-256 `e77a32101dacff51c6cdcc4c470b0adf27297cecf96e0c396155d27ca2731ba0`. Der Prüfer entnimmt ihm sowie den verschachtelten Originalen aus #589, #588 und #587 die alten Rechenfunktionen in einem temporären Ordner. Der Einstieg für die aktuellen Daten ist reproduktion.py.

| Ergebnisse in `daten/` | Durchführung |
|---|---|
| Fenster.json, Raster.csv | fenster.py prüft fünf affine Bedingungen, die Ränge, die Flächenrechnung und die Gegenproben zu F und Z. |
| Vorstufe.json | vorstufe.py prüft die ersten Variationen von R und R+ mit rationaler Arithmetik. Das dortige 3-mal-3-Raster erfasst nur die Vorzone. |
| Fehlkontakt.json | fehlkontakt.py integriert den alten 16-dimensionalen W0-Kontakt ab der Abschaltrampe mit beweglichem Schalter. |
| Ladung.json | ladung.py prüft L an lokalen Zuständen einschliesslich zweier gleichzeitig aktiver Gradienten. Diese Testzustände sind keine behaupteten realen Trajektorien. |
| L_Bahnen.json | lastflug.py integriert fünf Ladungen mit zwei Schrittweiten. Referenz über eingeschlossene Energieintegrale mit Simpson-Restglied. |
| Leser.json, Leser.csv | leser.py kontrolliert die kontinuierlichen Schranken für L, 18 Zeitintegrale über monotone Summen, 13’122 Rückrechnungen und die Fehlerfortpflanzung bei R+. |
| Kontakt.json, R_Kontakt.csv, L_Kontakt.csv, Kette.csv | folge.py und reproduktion.py integrieren 35 neue R+-Kontakte, 21 L-Kontakte und vier aufeinanderfolgende W-Übergaben in R+. Die Strahlkennungen L− und L+ in R_Kontakt.csv und Kette.csv stehen für die langsamen Flüge von R+. |

Für L setzt der Hauptkontakt auf dem analytischen Ausgang der Vorzone mit den effektiven Parametern w, η, d, ν auf. Die dabei eingesetzte Ersatzenergie w²/2 + 2 + 2ν² ist identisch mit c²/2 + 2v². Die Stufen und die Rückleseformeln für die ursprünglichen Daten werden zusätzlich separat geprüft. Die CSV-Dateien trennen die Spalten durch Semikolon und verwenden Dezimalpunkte beziehungsweise Brüche. Fehlerschranken beziehen sich auf Werte vor der Rundung.

Die vorgelagerten Beweise, Lizenzen und Quellen stehen im eingebetteten Archiv. Neue Inhalte gemäss LICENSE und NOTICE.

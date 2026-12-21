# X6-SCALE · Rückstellung von Schalterphase und Schaltertempo

CST-DUST, Adresse 18, Version 1.0 vom 21. Dezember 2026. Interne mechanische Modellprüfung. **P3 bleibt auf HOLD.**

Die Studie erweitert [#592](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/592) um einen zweiten Kontakt mit dem auslaufenden Träger. Ein vorhandener Zeitbezug und eine neue, auf dem Träger mitgeführte Reserve erlauben eine exakte Rückstellung des Schalters bei idealer Vorbereitung. Der zyklische Tausch dämpft kleine Gangfehler des Archivs. Ein gemeinsamer Phasenfehler bleibt bestehen. Fehler der Reserve können die Wiederholung gefährden.

Der Bericht liegt als Markdown, LaTeX, PDF und eigenständiges HTML vor. In Abschnitt 9 des HTML lassen sich zehn Varianten mit 56 berechneten Einsätzen vergleichen. Die Daten sind eingebettet. Es werden keine Netzdienste aufgerufen.

## Reproduktion

Im entpackten Verzeichnis mit CPython 3.12 ohne Optimierung starten. Die Rechnung verwendet nur die Standardbibliothek, einen beschreibbaren temporären Ordner und einige Minuten Rechenzeit.

~~~sh
python3 -IBS verify.py
~~~

Die Prüfung verifiziert SHA256SUMS und das unveränderte Originalpaket von #592, führt die Standardläufe der Vorarbeiten aus und vergleicht alle zehn neuen Ergebnisse byteweise. Die Option `--kurz` überspringt die verketteten Standardläufe der Vorarbeiten bei vollständiger neuer Rechnung. Letzte gerundete Stellen können auf anderen Plattformen abweichen. Die Prüfung verwendet Assertions und verweigert den optimierten Python-Modus.

Das Archiv `basis/X6_SCALE_Schalter_und_Kraefte_Pruefpaket.zip` hat den SHA-256-Wert `6d463ebc119a74353aee6675d5bc8c199f03f7bcebe214625311b7e419d2215e`. Hinweise zur Lizenz stehen in LICENSE und NOTICE.

## Inhalt

| Programm | Ergebnisse in daten/ | Methode |
|---|---|---|
| vertrag.py | Vertrag.json | Nach aussen gerundete nichtlineare Schranken, Invarianz, Gegenbeispiele. Die Gitterrechnung stammt aus beweis.py in #592. |
| archiv.py | Archiv.json | Rationale Variation und Maskenränder beim Laden der Reserve. |
| variationen.py | Variation.json | Rationale Kontrolle von Zweiertausch, W0-Variante und kanonischer Abbildung. |
| zyklus.py | Zyklus.json | Rationale Kontrolle des zyklischen Tauschs, der Impulse und Kräfte. |
| krafttakt.py | Kraefte.json | Rationale Bernstein-Einschliessungen für den Zweiertausch. |
| tausch.py | Hamilton.json | Vorwärts- und Rückwärtsintegration in den physischen Messachsen. |
| vergleich.py | Vergleich.json und Vergleich.csv | Zehn unbelastete W0-Verläufe im langsamen R+-Fall. |
| folgen.py | Folgen.json und Folgen.csv | Vier laufende Folgen mit Hauptkontakt, neuer Rückstellung, Auslese, Last und Rückrechnung. |
| ergebnisse.py | alle zehn Dateien | Deterministische Serialisierung. |

## Wie die Tabellen zu lesen sind

Die CSV-Dateien verwenden Dezimalpunkte und Semikolon als Trenner. In Vergleich.csv stehen die freien Achsenabschnitte relativ zum jeweiligen T = 0. Der Vorlauf wird bei T = 19/28 extrapoliert. Bei `Voll=0` endet der Vergleich, alle Nachwerte sind leer. Die W0-Variante mit dem alten Zeiger ist auf drei Einsätze begrenzt. Einträge für das Archiv sind nur bei aktiver Archivkopplung relevant. Die Reihengrenzen sind keine Wahrscheinlichkeiten.

In Folgen.csv bezeichnet `Letzte_Last` die Last zwischen der vorherigen und der aktuellen Übergabe. Der Leser liegt bei z = 19/8. Die Reserveenergien sind Teil von E_ein und E_aus. Der unveränderte Gerätesockel 392/25 − 6 kann für die absolute Modellenergie beidseitig addiert werden. Die Tabelle enthält gerundete Werte. Die Fehlerkontrolle in Folgen.json verwendet die ungerundeten Zustände. Die inverse Rechnung setzt bekannte Lastzeiten, den Lastverlauf und die mechanische Durchgangszeit voraus.

Zur Bilanz gehören die vorhandene Archivuhr, der Schalter, W, sämtliche beteiligten Trägerachsen, Kopplungen und die Portarbeit bis zum freien Auslauf. Vorbereiten, Einsammeln und Löschen sowie ein realer Leser mit Rückwirkung sind keine beschriebenen dynamischen Prozesse. Die verwendeten Kraftgrenzen sind normierte Modellwerte je Komponente. Ein Hardwareversuch und eine unabhängige Replikation stehen aus.

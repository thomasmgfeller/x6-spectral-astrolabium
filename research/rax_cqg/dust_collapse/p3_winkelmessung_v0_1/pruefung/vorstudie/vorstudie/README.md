# X6 · Bleibende Impulsübergabe bei wiederverwendbarem Schalter

**17. Dezember 2026 · CST-DUST · Anschluss an [#556](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/556) · P3 offen**

Der zusätzliche Empfänger ist ein frei drehender Rotor am laufenden Schnitt. Eine einseitige Reibkupplung überträgt während eines Teils des Schaltwegs Impuls von Kanal 10 auf diesen Rotor. Die Differenz der momentanen Winkelgeschwindigkeiten bestimmt das Drehmoment. Bei gelöster Kupplung bleibt die Beladung erhalten. Die drei neuen Felder kehren in ihren freien Zustand zurück. Frühere Ereignisse ändern sich nie.

**Ergebnis im erweiterten Modell.** Derselbe Schalter durchläuft zwei vollständige Perioden an derselben noch offenen Zelle. Nach jeder Periode sind alle Kopplungsprofile wieder null. Derselbe Empfänger nimmt beim zweiten Mal weiteren negativen Impuls auf. Es werden weder Rotoren getauscht noch Vorrat oder Wärme zurückgesetzt. Die Addition eines mechanischen Empfängers und das Reibgesetz sind Modellannahmen. Aus der bisherigen X6-Wirkung allein folgen sie nicht.

| Nach zwei Perioden | Λ = H | Λ = 4H |
|---|---:|---:|
| Bereiche mit bleibender Teilübergabe | 276 von 276 | 276 von 276 |
| Entlastung von Kanal 10 über alle geordneten Fälle | 16,91–24,70 % | 20,53–38,74 % |
| Vorrat grösser als vor dem Start | 276 | 248 |
| Vollständig entladener Kanal 10 | 0 | 0 |
| Beide Perioden passen bei gleich langen Zeiteinheiten | 252 | 224 |
| Zeit reicht und Vorrat wächst bei dieser Annahme | 252 | 224 |

Vier weitere Bereiche verletzen bereits die Zeitordnung und werden vorab gesperrt. Die Zeiteinheiten sind nicht unabhängig geeicht. Die ersten vier Ergebniszeilen prüfen die Mechanik unter der Voraussetzung ausreichender Laufzeit. H = κm bezeichnet die Materialsteifigkeit des Kontakts, Λ gewichtet den Feldanteil der Zusatzwirkung. Ein Bereich umfasst drei unabhängig veränderliche Lasten an 8, 9 und 10.

Die stärkere Feldgewichtung führt bei N26 mit den Vorgängern 10 und 25 zu einem strikten Defizit. Sogar vor den Schaltkosten stehen weniger als 0,135 Energieeinheiten zur Verfügung. Eine Periode kostet schon 0,25 Einheiten zuzüglich Federwärme. Stärkere Reibung oder längeres Kuppeln allein lösen das Problem nicht.

**Grenze.** Der Empfänger behält Drehimpuls, bis ein weiteres Drehmoment auf ihn wirkt. Das Gerät hat endliche Kapazität. Wiederverwendbar ist das Schaltprofil, während der Empfänger voller und der Wärmespeicher wärmer wird. Eine autonome Wahl der Kontaktgelegenheit, die dauerhafte Entleerung aller Speicher, die Entstehungsenergie der Zelle sowie der gemeinsame Nachweis von Masse, Eigenzeit und Arealradius bleiben offen.

## Reproduktion

Das ZIP vollständig entpacken. Im Ordner X6_Uebergabe mit CPython 3.12 und Standardbibliothek ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Ohne --with-base wird die neue Studie vollständig nachgerechnet und der eingebettete Stand von #556 per SHA-256 geprüft. Mit der Option werden zusätzlich die Vorstudien bis #549 nachgerechnet. --hash-only kontrolliert die äussere Liste. Externe Pakete und Netzzugang sind für die Nachrechnung entbehrlich. Protokolle ausserhalb des entpackten Ordners ablegen.

| Datei | Inhalt |
|---|---|
| Nachweis.md | Gleichungen, Kausalitätsbedingungen, Energiebilanz, Schranken und Grenzen |
| Plan.json und Versuchsvorgabe.sha256 | Vor der neuen Serienrechnung lokal festgelegte Parameter, ohne externes Zeitsiegel |
| uebergabe.py | Fortsetzung aller drei Feldgleichungen, Bewegungs- und Wärmeintegrale, zwei Perioden |
| probe.py | Unabhängige numerische Integration aus den Drehmomenten mit Runge-Kutta vierter Ordnung |
| kontrollen.py | Zeitprüfung, Sperren, Endbilanzen, Nullversuch und Arbeitsgrenzen |
| daten/Perioden.json | Vollständiger Datensatz einschliesslich aller Zeitdiagnosen |
| Prueflauf.txt, SHA256SUMS | Nachrechnungsprotokoll und Prüfsummen |
| vorstudie/ | 426 unveränderte Dateien des Archivs aus #556, einschliesslich der früheren Eingaben |

## Datensatz lesen

26_2042/Quelle/10-25 bedeutet N26, Präparation 2042, feste Quelle und direkte Vorgänger 10 und 25. Die Schlüssel 1 und 4 bezeichnen Λ/H. Zahlenpaare sind nach aussen gerundete Intervallgrenzen in Einheiten von 10⁻²⁴. Lip24 ist eine obere Lipschitzschranke in derselben Skalierung. N zählt die Teilintervalle je Feldrampe. Perioden enthält die Werte nach einer und nach zwei vollständigen Perioden. Neu und DeltaV sind Zuwächse in der jeweiligen Periode. I ist der kumulierte übertragene Betrag, der Empfängerimpuls ist −I. Netto ist die kumulierte Vorratsänderung seit dem Start. Q umfasst alle neu erzeugte Wärme. Der frühere Wärmestand steht separat unter start. Zeitband enthält die Spannweite der vorläufigen Abstände zum letzten Vorgänger. Schwelle ist der endgültige Abstand geteilt durch die mechanische Dauer. Die Zeitschranke für laufende Zwischenzustände wird getrennt geprüft.

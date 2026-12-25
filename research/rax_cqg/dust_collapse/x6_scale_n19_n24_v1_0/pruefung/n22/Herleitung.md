# N22 · Welche Zeit misst die Randspur?

Hier bezeichnet N22 den Arbeitsschritt zur Eigenzeit. Die früheren Gegenbeispiele für ein System mit 22 Ereignissen bleiben unberührt.

**Die Ordnung liefert auf den geometrischen Spuren vier aufeinanderfolgende Schritte. Selbst eine vorgegebene Gesamtdauer und ein geeichter erster Schritt lassen die Zwischenzeit offen.** Der Transport aus [N20](../n20/Herleitung.md) zwingt uns, diese Rechnung auf bedingte Trägerbahnen zu beschränken. Die selektive Weiterleitung der Probe wäre eine zusätzliche Annahme.

## Was die Ordnung genau festlegt

Beide Randdefinitionen verwenden dieselben 168 Saaten. Für jede eindeutige vollständige Verfolgung bilden die tatsächlichen Kinder der Randkanten eine Kette von Höhe eins bis fünf. Ihr erstes Ereignis x erhält Rang null. Im kausalen Intervall von x bis zum beobachteten Ereignis y setzen wir

    h(y) = 1 + max h(z) über x ≤ z < y.

Der Rang nutzt nur die Vergangenheit bis y. Jeder direkte Trägerübergang erhöht die Schichthöhe um eins. Keine Kette zwischen erstem und letztem Träger kann mehr als vier Übergänge enthalten, da jede strikte Relation die Höhe erhöht. Die Spur selbst erreicht diese Schranke. Damit ist ihre Rangfolge (0, 1, 2, 3, 4) unabhängig von der Nummerierung. Die Identifikation der Randkanten verwendet wie in N20 die jeweiligen Schichtpräfixe. Der Rang auf einer gegebenen Spur braucht lediglich den kausalen Vergangenheitsbereich.

| Innen | Defekte mit Spur | Ausfälle | Leere Kreise | Einzelspuren | Schritte je Spur |
|---|---:|---:|---:|---:|---:|
| Grad ≠ 2 | 129 | 35 | 4 | 516 | 4 |
| Grad > 2 | 132 | 32 | 4 | 396 | 4 |

Die beiden Mengen zählen teilweise dieselben Bahnen. Die Rechnung erzeugt keine Dauer für einen fehlenden Rand. Eine einzelne unvollständige Spur in einer gescheiterten Geschichte gilt hier ebenfalls nicht als vollständiger Rand.

## Eichung und scharfe Schranke

Für eine stationär angenommene Dauer u pro Schritt ist τ = uh. Mit u = 1 und u = 2 erhält man dieselbe Ordnung und Gesamtdauern vier und acht. Eine externe Festlegung von u würde diese Skalenfreiheit beseitigen. Sie würde die Konstanz des Takts voraussetzen.

Nun räumen wir als stärkere Kontrollannahmen τ₀ = 0, τ₁ = 1, τ₄ = 4 ein. Wir erlauben positive Dauern im Band [1/2, 3/2] pro Schritt. Diese Zahlen sind ein Beispiel in Einheiten des ersten Schritts. Für beliebiges festes a zwischen −1/2 und 1/2 wähle die Dauern (1, 1+a, 1−a, 1) nach dem jeweiligen Rang. Diese Wahl ist am Start formulierbar, benötigt keine Zielbewegung und ist unter Umbenennung invariant.

| Rang | Einheitstakt | a = −1/2 | a = +1/2 |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 1,5 | 2,5 |
| 3 | 3 | 3 | 3 |
| 4 | 4 | 4 | 4 |

Jeder Schätzer aus denselben Ordnungs- und Eichdaten muss für Rang zwei dieselbe Zahl liefern. Die beiden zulässigen Extremwerte sind um eins getrennt. Der maximale absolute Fehler beträgt daher mindestens 1/2. Wegen τ₁ = 1 und des Tickbands liegt τ₂ für **jede** zugelassene Uhr in [1,5, 2,5]. Die Anzeige 2 erreicht die Schranke. Selbst eine weitere Eichung τ₃ = 3 beseitigt dieses Beispiel nicht.

Davon zu trennen ist ein Ereignis unbekannter Phase zwischen zwei vollständig geeichten Ticks. Bei Dauer Δ liegt der beste Schätzwert in der Mitte, sein supremaler Fehler beträgt Δ/2. Beim Einheitstakt sind das 1/2 und bei der längsten Dauer beider Wechseluhren 3/4. Diese Auflösungsgrenze setzt voraus, dass keine weitere Phaseninformation vorliegt. Sie ist kein experimentell bestimmtes Fehlerband.

## Reichweite und Prüfung

Das Beispiel bestimmt eine Grenze des hier zugelassenen Uhrenmodells. Ob eine physikalische Idealuhr auf derselben materiellen Bahn durch zusätzliche Dynamik ein bestimmtes Zeitmass erhält, bleibt offen. Es wurden weder Flächenradien noch Zielbeschleunigungen zur Eichung benutzt.

[Plan](Plan.md) · [Programm](test.py) · [Daten und Laufprotokoll](Lauf.txt)

Aufruf im Studienpaket mit Python 3.12 und der Standardbibliothek über `python3 -IBS n22/test.py`. Das Programm rekonstruiert die Träger aus N20, prüft jede direkte Vorgängerschaft, berechnet längste Ketten bis zu jedem Träger auch nach Umbenennung und vergleicht die Uhren exakt. PASS bezeichnet die interne Gegenrechnung. P3 bleibt auf HOLD.

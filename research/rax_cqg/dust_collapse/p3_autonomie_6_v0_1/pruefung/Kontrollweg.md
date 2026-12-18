# Unabhängige Nachrechnung der Zeitbereiche und Trennzertifikate

Der Kontrollweg für **Autonomie 5, offene Variante A** verwendet die Quelldaten und veröffentlichten Multiplikatoren. Beide Python-Dateien sind neu implementiert. Es wird kein Prüfprogramm aus der untersuchten Studie importiert oder ausgeführt. Die Nachrechnung ist intern. Eine externe Replikation und eine neue physikalische Prüfung bleiben offen.

## Ausführen

Beide Python-Dateien im selben Verzeichnis belassen. Python ab 3.11 mit der Standardbibliothek genügt. Der vollständige Test schliesst die Zeitprüfung ein und läuft offline.

~~~sh
python3 -IBS kontrolle.py X6_Anfangsreaktionen_Pruefpaket.zip
~~~

Als Argument ist auch das entpackte Verzeichnis mit Modell.json, Zertifikate.json, Grenzen.csv und Bilanz.json möglich. Die Zeitprüfung allein läuft mit `python3 -IBS zeiten.py X6_Anfangsreaktionen_Pruefpaket.zip`. Die Prüfungen müssen aktiviert sein.

Für den geprüften Stand hat das Archiv die SHA-256-Summe `299a6467a866db5e50ebf7407d716b514597c4d175e04512169a9e0728f13515`. Die Modellfassung wird unabhängig vom Archiv anhand ihres eigenen Hashwerts geprüft. Der Rechenweg liest die Daten direkt und erzeugt keine Ergebnisdateien.

## Zeitprüfung

Die quadrierte Relationsmatrix zählt die strikten Zwischenereignisse. Daraus entstehen die Koeffizienten einschliesslich der sechs Änderungen des Modells. Alle Zeitgrenzen liegen auf einem nach aussen gerundeten Raster mit Nenner 6·10⁴⁰.

Für eine feste Teststelle x berechnet der Prüfer aus dem ursprünglichen Polynom Fⱼ(x) eine untere und obere Grenze. Der Beitrag (x−tᵢ)² nimmt sein Maximum an einem Intervallende an. Das Minimum ist null, falls x im Intervall liegt, andernfalls ist es der kleinere Randwert. Die Vorzeichen der Kopplungen werden einzeln berücksichtigt. Die Hilfsfunktion `stelle` schlägt nur Teststellen vor.

- Ein strikter Vorzeichenwechsel für alle zulässigen Vorgängerwerte sichert eine Nullstelle zwischen den Teststellen. Beide Teststellen liegen nach sämtlichen Vorgängern.
- Bei einem quadratischen Polynom mit nur einer zeitlich zulässigen Wurzel hat Fⱼ am grössten unteren Vorgängerwert das entgegengesetzte Vorzeichen des Leitkoeffizienten. Eine weitere Wurzel liegt somit früher als mindestens ein Vorgänger. Bei einem linearen Polynom genügt der strikte Vorzeichenwechsel.
- Bei 18 und 21 werden zunächst je zwei disjunkte Intervalle durch Vorzeichenwechsel nachgewiesen. Die Schranken für die Zweigentscheidung werden mit beiden Möglichkeiten geprüft. Die erzwungenen Vorzeichen von G₂₁ und G₁₈ folgen aus den Bilanzidentitäten in Abschnitt 2 des ursprünglichen Nachweises. Die betreffenden Kanten, geordneten Zeiten, Koeffizienten und numerischen Abschätzungen kontrolliert das Programm erneut.

Für jede der 76 Tabellenzeilen wird das grobe Intervall 3,165 ≤ t₃ ≤ 3,169 in acht geschlossene Teile zerlegt. Für die positive Seite der Stellergleichung bei 3 bleibt der negative Beitrag −G₃/8 erhalten. Bei der negativen Seite wird w₂₃ < 1/2000 verwendet, bei N26 ebenso w₂₄ < 1/2000. Die beiden geprüften Ungleichungen lauten

    3(t₄−t₃) + 16(t₁₁−t₃) − G₃/8 < 24,
    8(t₁₃−t₃) + 16(t₂₃−t₃)/2000 + G₃/8 < 24.

Damit gilt |J₃| < 24. Innerhalb jeder Stellwortzelle [a,b] genügt folglich der Abschnitt von 19/6 + (a−2048−24)/2²¹ bis 19/6 + (b−2048+24)/2²¹. Auf diesem Abschnitt werden die ursprünglichen Gleichungen direkt eingeschlossen. Bei Bedarf wird das Intervall in zwei geschlossene Hälften geteilt. Die Rechnung endet erfolgreich erst, wenn jede so ermittelte Box in der gespeicherten Box liegt. Dieses Verfahren kommt ohne Monotonie der Zeiten als Funktionen von t₃ aus. Insgesamt wurden 23’654 enge Teilintervalle geprüft.

Die Hilfswerte an den vier offenen Ausgängen sind lediglich untere Grenzen. Die zweite Prüfung weist nach, dass ein Anstieg dieser Zeiten den trennenden Ausdruck bei positiven Gewichten erhöht.

## Reaktionsprüfung und Befund

Für festgehaltene Zeiten wird jede ursprüngliche Reaktionszeile als lineare Abbildung der Gewichte aufgebaut. Die aus den festen Gewichten folgenden Reaktionen werden zusätzlich direkt berechnet, einschliesslich der verschwindenden Summe. Nach Kombination mit den Multiplikatoren und der Differenzidentität an 17 und 20 wird jeweils eine Zeit, ein Impuls, das Stellwort oder der Wert d/K von der unteren zur oberen Grenze verschoben. Weil der Ausdruck bei festem Gewicht gemeinsam affin in diesen Variablen ist, ergibt die Summe aller negativen Änderungen zusammen mit dem Anfangswert das exakte Minimum auf dem jeweiligen Quader. Änderungen gemeinsamer Variablen werden vor dieser Auswahl über beide Ordnungen addiert.

Die Kontrolle umfasst 1’408 geschlossene Stellwortintervalle, 2’816 Zeitquader, 43’648 freie Gewichtskoeffizienten und 11’264 Ausgangssteigungen. Alle Zahlen in Grenzen.csv und die zugehörigen Kennzahlen in Bilanz.json stimmen mit der Nachrechnung überein.

| Voraussetzungen für ein vorhandenes Lösungspaar | Strikte Untergrenze |
|---|---|
| Gleiche Reihe, k, W, K und p | ‖J²⁵−J²⁶‖∞ > 0,000189622082120051 |
| Gleiches Anfangstripel, gleiche Reihe, k und W, getrennte K und p | d₂₅−d₂₆ > 0,000001767918631930 |
| Wie zuvor, jedoch getrennte W in derselben Zelle | d₂₅−d₂₆ > 0,000000992550679770 |

Die Schranken werden abgerundet. Die erste gilt für beliebige vorhandene Lösungspaare mit denselben Eingaben. Je nach Paar kann eine andere Komponente den Abstand tragen. Die Prüfung beweist weder eine optimale Distanz noch die Existenz von Lösungen für sämtliche Eingaben. Die beiden Referenzlösungen des Originalpakets sind Gegenstand einer eigenen Existenzprüfung. Aus der Trennung stationärer Reaktionen folgt keine lokal messbare Auswahlregel.

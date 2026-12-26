# N50 · Die Wirkung nach einer zusätzlichen Einsetzung

Die vor der Auswertung fixierte Aussage steht in ../Plan_49_50.md. Sie betrifft den ganzzahligen geometrischen Anteil D aus N46. Je Versuch wird die unveränderte 34er-Ordnung genau einmal um einen hypothetischen maximalen Ort z erweitert. Seine unmittelbaren Vorgänger sind r ausgewählte Kinder der Endschicht. Für r=0 ist z isoliert. Jede Wahl definiert eine andere Erweiterung, keine Versuchskette.

## Herleitung

Zwischen alten Orten ändert sich kein Intervall. Die r Kinder tragen je 1 zur Koeffizientensumme der neuen Spalte bei. Arm a sei mit dₐ ausgewählten Kindern verbunden. Für dₐ > 0 liegen zwischen seiner Spitze und z genau dₐ Kinder. Die drei tieferen Orte sehen dₐ+1, dₐ+2 und dₐ+3 Zwischenorte. Daher liefert der Arm zur negativen Spaltensumme für dₐ=1 den Wert −(−9+16−8)=1, für 2 den Wert −(16−8)=−8 und für 3 den Wert 8. Ein unbeteiligter Arm trägt null bei. Die Wurzel hat entweder keinen Anschluss oder mehr als drei Zwischenorte. Damit

    ΔD = 1 − r + Σₐ f(dₐ),      f(0,1,2,3) als Werteliste (0,1,−8,8).

Bei r=3 ist Σ dₐ=6. Der Wert −26 verlangt drei Zweiergrade. Jede andere Verteilung hat höchstens zwei und damit einen grösseren Wert. Ohne Schleifen erzwingen drei Zweiergrade auf drei Armen ein Dreieck, auch bei zugelassenen Wiederholungen. Gezählt werden Kinder, nicht verschiedene Namen für dieselbe Auswahl. Bei r=9 haben alle Arme Grad drei und ΔD=40. Der vollständige Zusammenschluss verbirgt hier den Unterschied.

## Ausführung und Kontrollen

test.py liest die neun fest hinterlegten Vertreter aus der Gegenrechnung als Armpaare. Für jede Teilmenge bildet es die gesamte Vergangenheitstabelle einschliesslich der Wurzel und zählt alle strikten Zwischenorte neu. Alle 9 × 512 Differenzen stimmen mit der Spaltenformel überein. Zusätzlich erzeugen sämtliche Armpermutationen 760 verschiedene Matrizen, gruppiert in disjunkte Bahnen. Die Kurzformel reproduziert auf allen dieselben Histogramme je Klasse. Die Vertreter stammen aus der getrennten Zählung, die Zielwerte für die einfachen Klassen aus dem Prüfplan.

Für K₃,₃ und Prisma stimmen die Histogramme bei r=0,1,2,7,8,9 überein. Bei r=3,4,5,6 ist der Abstand in totaler Variation unter gleichverteilter Teilmengenauswahl 2/21, 4/21, 4/21 und 2/21. Bei jeder Grösse überschneiden sich die Wertebereiche. Eine einzelne Einsetzung garantiert daher für kein r eine Trennung allein über ΔD. Die Wahrscheinlichkeiten 1/49 und 1/84 des Werts −26 für eine zufällige Dreierprobe unter den zwei N48-Gesetzen gelten nur bedingt auf die einfache Familie und die Gleichverteilung der Auswahl.

## Nachträgliche Auswertung

Die Zahl der durch vollständige Histogramme getrennten Gruppen bei r=0 bis 9 ist 1,1,6,9,9,9,9,6,1,1. Schon die Tabelle aller 84 Dreierproben trennt die neun unbenannten Klassen der geprüften Familie. Der einzelne Trefferzähler für −26 tut das nicht. Vertreter 7 und 8 liefern beispielsweise beide zwei Treffer. Die vollständigen Tabellen stehen im Protokoll. Die Zusatzfrage war explorativ. Weder ein allgemeiner Rekonstruktionssatz noch eine im Labor implementierte Messung liegen vor.

## Grenze und nächste Prüfung

ΔD ist eine Differenz der geometrischen Funktion, keine gemessene Energie. Für g=0 trägt sie zur Wirkung gar nicht bei. Der neue Ort hat keine gelöste Uhr, kein stationäres Gewicht und keine hergeleitete Auswahl seiner Vergangenheit. Seine Rückwirkung auf bisherige Kinder kann die Anschlussbedingungen verletzen. Der nächste Test muss für denselben Satz von Tripeln die neuen freien Gleichungen und die Reaktionen an allen früheren Orten mit einer vorab fixierten Randregel gemeinsam lösen. Erst danach ist zu prüfen, ob zulässige Auswahlen aus der Vergangenheit erzeugt und unterschieden werden können. Eine autonome Materie- oder Radiusprognose entfällt.

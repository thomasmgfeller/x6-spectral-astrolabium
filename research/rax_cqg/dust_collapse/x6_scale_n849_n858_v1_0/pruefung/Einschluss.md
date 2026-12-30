# N852 · Zehn Schritte mit Fehlerkontrolle

[Prüfplan](Pruefplan.md) · [Gleichungen](Algebra.md) · [Rechnung](zeit.py) · [Daten](zeit.json)

Die Stammvorlage in kern.py ist bytegleich mit PR #688. Sie prüft die Vorzeichen auf den Flächen des Stammrechtecks und schliesst die weiteren Wurzeln durch Halbierung ein. Die Aussage gilt für jede gemeinsame Stammlösung innerhalb dieser Schranken. Eindeutigkeit der Bewegung wird jeweils bei festem Stamm behauptet. Die Stammgleichungen sichern die exakten Zielnullen. Der numerische Nulleinschluss allein würde dafür nicht genügen.

## Rechenweg

Zwei Matrixzeilen werden auf alle Arten mit Summe drei belegt. Die letzte Zeile folgt aus den Spaltensummen. Zu jedem der neun X speichert die Rechnung das Paar seiner direkten Eltern. Für jede der 84 Dreiermengen je Matrix werden die tatsächlich belegten Zweige gezählt. Ein C-Treffer scheidet wegen der direkten Elternvorgabe aus. Die sortierten positiven Häufigkeiten mit zwei angehängten Nullen für die C-Enden bestimmen die Schichten von Z. Dieselbe Summenformel bildet alle Spalten. Erst nach der Bewegung und der Lastprüfung wird der Schnitt der drei Elternmengen mit dem Vorzeichen verglichen.

Die Reduktion auf h und d = D−1/2 folgt aus Eindeutigkeit. Für einen Schritt der Länge δ = 1/1000 stehen zunächst Intervalle für beide Orte y und ihre Geschwindigkeiten v zur Verfügung. Um das jeweilige Ortsintervall wird beidseitig 0,0005 für h bzw. 0,004 für d ergänzt. Die Polynome liefern auf dieser Box ein Beschleunigungsintervall B. Mit |I| als grösstem Betrag im Intervall prüft der Code je Koordinate

    |v| δ + |B| δ²/2 < Ergänzung.

Bei einem ersten Austritt müsste diese Schranke verletzt sein. Die Geschwindigkeiten bleiben ebenfalls beschränkt. Damit gilt auf dem ganzen Schritt für 0 ≤ τ ≤ δ

    y(τ) ∈ y(0) + τ v(0) + (τ²/2) B
    v(τ) ∈ v(0) + τ B.

Dies folgt exakt durch Integration mit nichtnegativem Kern. Ein unbehandelter Taylorrest tritt nicht auf. Die Intervalle für τ = δ dienen dem Folgeschritt. Für den gesamten Schritt wird τ durch [0,δ] ersetzt. Die Hülle der Schritte 6 bis 10 enthält das ganze geschlossene Messfenster. Die Schrittweiten und Boxradien sind Hilfen für den Beweis und ändern den Test nicht. Der Kern rundet nach aussen auf 10⁻⁵², die Ausgabe der Intervallpaare erneut nach aussen auf 10⁻⁹.

## Kontrolle am Graphen

Die Hüllen aller zehn Schritte gehen für jede der 296 Eingaben in einen neuen Graphaufbau ab identischer Stammvorlage ein. Die Rechnung zählt die offenen Intervalle für alle neun X und Z direkt, prüft die strikte Ordnung an jeder direkten Kante und alle Gewichte und Reaktionen. Die alten 4 282 Relationen bleiben erhalten. Keine späte wirksame Spalte berührt einen frühen Ort, keine X- oder Z-Spalte die Ziele. Beide p bleiben unverändert. Der maximale Betrag liegt am geschützten A6 beider Stämme, gerundet 22 324,012998. Die gesamte Gewichtshülle bleibt in [0,008042813 / 0,380010985].

Jede der 72 Umbenennungen transportiert die Zweige, Stämme, Kopien und Zusatzleitungen. Gleiche Kopien sind untereinander frei vertauschbar, da sie vor dem Anschluss keine Nachfolger und identische Eltern und Startdaten besitzen. Ihre Rolle als gelesen oder ungelesen wird mittransportiert. Im Feld matrices steht je Matrix in Zeilenschreibweise ein Wort zu den lexikographischen Dreiermengen der neun X in Zellenreihenfolge. Ein Strich bedeutet unanwendbar. Die Ziffer ist die erst nachträglich geprüfte Schnittgrösse. In steps gibt end_milli_lambda das rechte Schrittende in Tausendsteln der Hilfszeit an. delta und h umfassen den ganzen Schritt, delta_end und speed_end nur dessen Ende.

[abgleich.py](abgleich.py) vergleicht alle Masken mit einer getrennten Schnittprüfung, die Häufigkeiten mit der [rationalen Gegenrechnung](Kontrolle.md) und die Fenstergrenzen beider Beweise. Es handelt sich um zwei interne Rechenwege bei gemeinsamen Modellvoraussetzungen.

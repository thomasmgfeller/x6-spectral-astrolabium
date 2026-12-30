# N862 · Zwei Beweise für ein kleines Differenzsignal

[Prüfplan](Pruefplan.md) · [Algebra](Algebra.md) · [Hauptrechnung](kanal.py) · [Daten](kanal.json) · [Gegenrechnung](Kontrolle.md) · [Referenz](Fachpruefung.md)

## Rechnung mit getrenntem Differenzwert

Für jeden Schritt verwenden wir die fünf Verschiebungen h der gewählten X, d von Z, y von W, r der W-Referenz und e = y−r, jeweils relativ zum eigenen Start. Hier sind y und r Verschiebungen, in Algebra.md bezeichnet y die absolute W-Uhr. Für die Algebra von W seien m und F die aktuellen Spaltenwerte, F₀ der entsprechende Ausdruck für die Referenz und g, g₀ die beiden W-Z-Abstände. Aus der Differenz zweier Quadrate folgt

    m−m₀ = (F+F₀)e + 8(g+g₀)d
    e″ = (5m−(F+F₀)F₀)e − (8m+8(g+g₀)F₀)d.

Diese Identität erhält die gemeinsamen Beiträge, die beim direkten Subtrahieren breiter Ortsintervalle verloren gingen. Die Gleichung für e ist mit der Differenz der W-Lösungen exakt verträglich und hat eindeutige Anfangsdaten. Für b = 0 ist e identisch null. Das prüft die geschlossene Differentialgleichung unabhängig vom Zeitintegrator.

## Einschluss jedes ganzen Schritts

Ab Start in Ruhe bis 1/100 verwenden wir 40 Schritte der Breite δ = 1/4000. Die Anfangsintervalle der Positionen werden für eine erste Box beidseitig um (0,002 / 0,001 / 0,0002 / 0,0002 / 0,00001) erweitert. Für jede Komponente mit Anfangsposition x, Geschwindigkeit v und Beschleunigungsintervall B auf dieser Box prüfen wir

    |v| δ + |B| δ²/2 < zugehörige Erweiterung.

Die Beträge meinen jeweils den maximalen Betrag. Bis zum ersten Austritt gilt durch Integration mit nichtnegativem Kern für 0 ≤ τ ≤ δ

    x(τ) ∈ x + v τ + B τ²/2,    v(τ) ∈ v + B τ.

Die strenge Schranke verhindert den Austritt. Die polynomialen Gleichungen haben auf der Box beschränkte Beschleunigungen und lassen sich somit bis zum Schrittende eindeutig fortsetzen. Wir setzen zweimal das bereits bewiesene engere Ortsintervall in das Feld ein und integrieren jeweils ab denselben Schrittanfangsdaten erneut. Dieses Vorgehen verringert die Überschätzung, die bei alleiniger Verwendung der ersten groben Box keine Entscheidung erlaubte. Weder Modell- noch Testparameter wurden dafür verändert. Die Formel bei τ = δ liefert die neuen Anfangsintervalle. Mit τ im gesamten Schritt liefert sie die Bewegungshülle. Die letzten 20 Schritte decken das vorgegebene geschlossene Fenster einschliesslich der linken Grenze ab. Alle Rechnungen verwenden die nach aussen rundende Arithmetik des unveränderten Kerns auf dem Raster 10⁻⁵².

## Graphprüfung und Daten

Die Zweigbelegungen bestimmen die Spalten von Z und U. Erst nach der Rechnung dient die Anzahl gemeinsamer Eltern als Sollwert. Auf jeder der 296 Ordnungen werden die Hüllen über alle Schritte und alle fünf Steuerfälle gemeinsam eingesetzt. Der vollständige Graphaufbau prüft die Lasten, Gewichte, Deckungskanten und Abschirmung einschliesslich der 4 282 strikten Relationen des 207er-Ausgangskerns. Die geschützten Reaktionen bleiben strukturell unverändert. Die Stammgleichungen sichern die exakten Zielnullen. Ein numerischer Nulleinschluss allein würde das nicht leisten. Die Existenz einer Stammlösung im Referenzrechteck wird durch die Flächentests des Kerns gestützt. Die zeitliche Eindeutigkeit gilt bei festem Stamm.

In matrices steht für jede Matrix in Zeilenfolge eine Folge aus 84 Zeichen in lexikographischer Reihenfolge der Dreiermengen. Die neun X stehen in Zellenfolge einschliesslich Kopien. Ein Strich kennzeichnet die unanwendbare Maske, eine Ziffer die Schnittgrösse. profiles folgt der Reihenfolge 0, 1, 2. Ein numerischer Schlüssel ist der vorgegebene b-Wert, C bezeichnet die freie Kopplung. window enthält die Hüllen von (h,d,y,r,e), frames die Werte derselben Grössen an den Schritten 10, 20, 30 und 40. loads gibt die Stützkraft je U, die externe Z-Kraft und RZ über die ganze Laufzeit an. Alle Intervallausgaben sind nach aussen gerundet. peak nennt einen Ort mit maximaler Last und deren gerundeten Betrag.

[abgleich.py](abgleich.py) rekonstruiert die Masken und verlangt von beiden Beweisen die vollständige Trennung sowie verträgliche Einschlüsse. Die enge untere und die enge obere Schranke können aus verschiedenen Verfahren stammen. Die Gleichheit in A folgt aus der Algebra, unabhängig vom numerischen Vergleich. Die Programme teilen Modellvorgaben und Referenzintervalle. Es handelt sich um interne Gegenprüfungen.

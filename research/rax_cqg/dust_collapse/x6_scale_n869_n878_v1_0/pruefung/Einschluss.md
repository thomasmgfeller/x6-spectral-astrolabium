# N872 · Von 4620 Tripeln zum Zeitsignal

[Herleitung](Algebra.md) · [Programm](schieber.py) · [Messbereiche](schieber.json) · [Unabhängige Kontrolle](Kontrolle.md) · [Referenz](Fachpruefung.md)

## Zeitrechnung

Die Hauptrechnung erweitert das Verfahren von N862. Der unveränderte Kern kern.py schliesst die Ausgangswerte wie zuvor auf einem dezimalen Gitter mit 52 Nachkommastellen ein. Die Eingangsdaten der 198 festen Orte und die Existenz ihrer Präparation werden aus der vorangegangenen Arbeit übernommen. Die Eindeutigkeit der Bewegung bezieht sich auf fest gewählte Startdaten. Die neun Komponenten in window und frames sind der Reihe nach die Verschiebungen von gewähltem X, Z, W, Referenz-W, die Differenz e, die Verschiebungen von v, u, Referenz-u und die Differenz q der Ausgänge. frames enthält die Schrittenden 10, 20, 30 und 40. loads enthält je Schieberkraft, Ausgangskraft, Z-Steuerkraft, innere Z-Kraft und zum Vergleich die alte Eingangskraft am bewegten u. Das letzte Feld wirkt nicht mit.

Schreibe s=y−u, g=y−z und bezeichne mit Index 0 die mitgerechnete Nullbahn. d ist die Z-Verschiebung. Die exakten Differenzgleichungen vermeiden den Verlust der kleinen Differenz bei direkter Subtraktion zweier breiter Intervalle.

    δm = 3(s+s₀)(e−q) − 8(g+g₀)(e−d)
    e″ = m_W(5e+3q−8d) − δm F₀
    q″ = m_W(e−q) + δm s₀

Nullstart und Eindeutigkeit sichern die Identität mit den Differenzen. Für b=0 bleiben beide exakt null. Für δ=1/4000 erweitern wir jeweils das Anfangsintervall des Schritts um die in enclose angegebenen Radien ρ. Mit Beschleunigungseinschluss B auf der erweiterten Box und Startgeschwindigkeit a wird komponentenweise |a|δ + |B|δ²/2 < ρ geprüft. Bis zum ersten Austritt gilt für 0 ≤ τ ≤ δ durch Integration mit positivem Kern

    x(τ) ∈ x(0)+aτ+Bτ²/2,   x′(τ) ∈ a+Bτ.

Die strikte Schranke verhindert den Austritt. Zweimaliges Wiedereinsetzen der bereits bewiesenen Röhre schärft B. Der ganze Schritt und das Schrittende werden getrennt eingeschlossen. Die letzten 20 Schritte überdecken das geschlossene Fenster. Die Hülle aller 40 Schritte über alle fünf Versuche dient der Graphprüfung.

## Vollständigkeit

Die 55 Matrizen sind nichtnegative 3×3-Ganzzahlmatrizen mit Zeilen- und Spaltensumme drei. Für jede Matrix in Zeilenfolge enthält matrices alle 84 lexikographischen Tripel der neun Kontakte einschliesslich Kopien. Die Zusatzanschlüsse an beiden C-Zweigen müssen direkt bleiben. Ein Strich bezeichnet einen Treffer auf diese ausgeschlossenen Enden, sonst steht die Zahl gemeinsamer Eltern. Die Ordnung der Profile ist 0, 1, 2. Die zeitliche Rechnung nutzt die Multiplizitäten der Vorgänger als Spaltenargumente. Erst danach wird der Sollwert geprüft. Alle 72 Vertauschungen der Zweige und Seiten transportieren die Enden mit. Freie Vertauschungen innerhalb identischer Zellen erhalten die Multiplizitäten. Die Schieber werden jeweils mit ihrem U umbenannt.

replay baut jede der 296 Ordnungen auf. Die Eingangsspalten werden bei v gebildet und ihre Reaktionen dort verbucht. Erst für W liest das Programm u. Die drei Schieberreaktionen zählen in der Impulskontrolle separat. Ein zweiter Aufbau bis vor W bei u prüft die Vergleichsgewichte und Differenzkräfte an den Vorgängern. Der Schutz der 118 frühen Orte, 36 Zielreaktionen und beider p folgt aus ausbleibenden neuen Beiträgen. Das gilt unabhängig von der Breite der Intervalle. Die Zielnullen selbst beruhen auf der übernommenen Stammpräparation. Das Feld peak zeigt einen gerundeten Wert, die Schranken werden intern vor der Ausgabe geprüft.

abgleich.py vergleicht alle Masken, die beiden Signaleinschlüsse, die Referenzkoeffizienten und den Fehlerrahmen. Das sind interne Gegenprüfungen mit gemeinsamem Modell und unabhängig programmierten Rechenwegen.

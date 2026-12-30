# N912 · Unabhängige Prüfung der 220 Spalten

[Spaltenrechnung](spalten.py) · [Ergebnis je Häufigkeitsliste](spalten.json) · [Bewegungshüllen](integral.json) · [Integralverfahren](Integral.md)

Die Rechnung konstruiert den Graphen wie in N882 aus den Elternmengen und verwendet rationale Intervallgrenzen. Sie importiert keinen Rechenkern der Taylorprüfung. Für jedes Paar i vor j ergibt sich die Zahl der Zwischenorte aus dem Schnitt von Zukunft von i und Vergangenheit von j, jeweils einschliesslich des Orts selbst, abzüglich zwei. So entstehen direkt die vier relevanten Schichtkoeffizienten 1, −9, 16 und −8. Die Berechnung von Z und den drei geteilten Anschlussgruppen erfolgt nach Aufbau aller 220 Orte.

## Warum 16 Listen reichen

Jede der 55 Matrizen liefert neun Kontaktkopien zwischen zwei Gruppen von je drei Enden. Drei Kontakte werden unter Berücksichtigung ihres Kopienindex gewählt. Sobald ein gesperrtes Ende vorkommt, entfällt die Eingabe. Bei den übrigen 296 Tripeln zählen wir die Vorkommen der sechs Enden. Diese sechs Ziffern bilden den Schlüssel in den Ergebnisdaten.

Die drei gewählten Kontakte stehen bei der Prüfung vorn. Jeder hat dieselben zwei Stammgeometrien an den Enden. Eine Spalte X wirkt auf die betreffenden Stammzweige additiv, und alle drei ausgewählten X erhalten dieselbe Intervallhülle. An jedem Ende kommen insgesamt drei Kontakte an. Die Anzahl der übrigen X ist also dort ebenfalls festgelegt. Jeder nicht gewählte Kontakt bleibt in der eigenen Hülle T ± 0,000002. Dafür prüft die Rechnung die strikte Bewegungsschranke 0,0000011 + max |F| · 0,010²/2 < 0,000002. Diese Kontakte besitzen keine Nachfolger.

Für gemeinsame Stammvorgänger zählen in den späteren Spalten die gewählten Kontakte, die über sie laufen. Auf den zwei getrennten Seiten erreicht jeder Kontakt genau einen Zweig pro Seite. Ein gemeinsamer Vorgänger sieht somit die Summe der Ziffern seiner Zweige. Die konkrete Paarung ändert bei gleicher Liste weder diese Zwischenortzahlen noch die Intervallsummen für die Einzelreaktionen. Es verbleiben 16 Listen für die Spaltenprüfung und drei aufsteigend sortierte Multiplizitätsprofile für die Bewegung. Die Kontrollzählung ergibt 232, 48 und 16 Fälle.

## Sicherheitsnachweis

Für jede Spalte mit Nennabständen aᵢ, Koeffizienten cᵢ und Verschiebungen dⱼ, dᵢ wird die Masse mit den Nennanteilen zusammengefasst berechnet.

    mⱼ = 68,5 + Σ cᵢ aᵢ² + 2 dⱼ Σ cᵢ aᵢ + dⱼ² Σ cᵢ
         + Σ cᵢ (dᵢ² − 2(aᵢ+dⱼ)dᵢ)

Die Spalte erzeugt am Vorgänger den Beitrag mⱼ cᵢ (aᵢ+dⱼ−dᵢ), am eigenen Ort den Gegenzug. Die vier festen Gewichte jedes Stamms bleiben 1/8. Für jeden der neun geteilten Anschlüsse berechnet das Programm zusätzlich die ungeteilte Variante am freien Ausgang, prüft beide Gewichte und die Reaktionsänderungen. Im geteilten Modell nimmt der Schieber die eigene Spaltenreaktion auf. Die folgenden Spalten sehen den freien Ausgang. Die Rechnung prüft strikte Elternabstände für beide Lagen sowie die Summe aller inneren Reaktionen einschliesslich der Schieber auf Verträglichkeit mit null.

Neue Spalten greifen auf keinen der 118 geschützten alten Orte, 36 Zielorte und zwei Abschlussorte direkt zu. Deren Reaktionsintervalle bleiben unverändert. An den Zielorten enthalten die Intervalle null bei Betrag unter 10⁻¹³. Diese Kontrolle setzt die Stammpräparation voraus. Die Steuerung bei Z und beide Beiträge an Y gehen in die zusätzliche Lastprüfung ein.

Über alle 16 Listen liegen die normierten Gewichte zwischen 0,008042813217552 und 0,380010984363358. Die Lastspitze ist durch 22 324,012999 nach oben begrenzt. Das vollständige Nachrechnen erfolgt mit `python3 -IBS spalten.py` nach Erzeugung von `integral.json`.

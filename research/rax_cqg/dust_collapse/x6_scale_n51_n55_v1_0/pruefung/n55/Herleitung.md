# N55 · Der erste Schritt nach der Freigabe der neun Kinder

Der vor Auswertung veröffentlichte Plan steht in Commit 768fdec985a64a9d9135171ff7d79c3b476dd638. Mit d=144/35 benutzen wir die Verhältnisse x=(u₄−64)/d und y=(u₅−64)/d. Die ersten drei Verhältnisse lauten 1,2,3. Nur diese vier Orte haben noch nichtverschwindende Kopplung zum fünften. Die fünf ursprünglichen Kinder liegen jeweils vier Zwischenorte zurück. Deshalb bleiben ihre Uhren frei.

## Herleitung aus dem Rand

Die normierte Ableitung am ersten Ort bei seiner Entstehung war null. Bei der Freigabe nach drei folgenden Spalten steht am ersten Ort p₁/d = P = w₂ −18w₃ + 16(x−1)w₄. Am fünften Ort gilt mit K=H d²

    w₅(y) = a y + b₅,
    a = −2K(x−3)/4096,   b₅ = [531 + K(x²−25)]/4096.
    8(y−1)(a y + b₅) = P.

Das folgt aus den vier Koeffizienten (−8,16,−9,1), ihrer Summe null und den Momenten x−3 und x²−25. Der Uhrwert ist allein aus den vier offenen Zeiten und p₁ zu berechnen. Jede Lösung verlangt y>x und 0<w₅<1. Die Gewichtsvariation ist enthalten. Die neue Uhr selbst ist weiter offen. Der Geometrieanteil hat bei fester Ordnung keine Uhrableitung.

Der Prüfer berechnet die beiden Einschliessungen aus N53 erneut. Bruchintervalle und ganzzahlige Quadratwurzeln umschliessen die zwei Lösungen der quadratischen Gleichung je Zweig. Er wertet zusätzlich das ungekürzte Gewicht, die Freigabegleichung sowie die Verschiebungs- und Momentbilanz der neuen Spalte aus. Für die Gesamtordnung gilt additiv die N53-Bilanz. Der nachträgliche Test in ../kontrolle überprüft sie direkt. Die Ausgabegrenzen werden nach aussen gerundet.

## Ergebnis

Für x≈5,2642987 liegt die früheste zulässige Lösung bei y≈5,965078033, also u₅≈88,542035336 und w₅≈0,129097829. Damit ist das vorab gesetzte Fenster 5,3 < y < 7 getroffen. Die weitere zulässige Wurzel y≈1281,858802 liegt weit ausserhalb. Der Wechsel auf x≈10,0146491 macht y≈6,764509 zu früh. Nur y≈414,790214 bleibt zulässig. Ein absichtliches Plus von 0,1 in y liefert auch nach erneuter Gewichtsberechnung auf dem Hauptzweig einen Rest von rund −0,42324. Die unveränderte Fortsetzung ist also prüfbar, die Zweigwahl nicht durch Eindeutigkeit gerechtfertigt.

Der Test prüft eine Konsequenz einer ergänzten Regel in einem einzigen lokalen Zustand. Das fünfte Ereignis je Strang ist durch die Kettenannahme strukturell vorgegeben. Die Prognose betrifft die Existenz und Zeit des nächsten zulässigen Schritts. Es gibt keine 465 unabhängigen Vorhersagen, keinen Vergleich mit Beobachtungsdaten und keinen Stabilitätsnachweis.

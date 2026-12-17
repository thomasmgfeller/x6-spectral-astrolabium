# Gegenpaare für den Zusatzleser aus #541

Die vier Parametersätze sind gezielte Konstruktionen im unveränderten **stationären** Modell aus #541. Sie dienen als Existenzzeugen. Die 31 früheren Versuche bleiben unverändert. Aus den neuen Paaren folgt keine Häufigkeit in einer Grundgesamtheit.

## Konstruktion

Das Raster für jede Kraft hat Schrittweite 10⁻¹³, das für w₄ hat Schrittweite 10⁻⁹. In Rasterschritten sei der Auszug aus den Messungen gleich

    y = (P₁₅⁻, P₁₇⁻, P₂₂⁻, P₂₂⁺, w₄⁻).

Dabei gilt W⁻ = 2042 und W⁺ = 2054. Für jede Ordnung wurden nahe einem Vorzeichenwechsel des Ziels zwei Eingaben der Form y = y₀ + s (0, 0.71, −1, 1, 1) mit s = ±0.499 gewählt. Die Richtung nutzt die grossen lokalen Beiträge von w₄ und den beiden P₂₂ zum Zielgradienten in diesen Koordinaten. Die Änderung von P₁₇⁻ begrenzt die Verschiebung der nicht angepassten Kräfte. Durch diskrete Verschiebungen der beiden P₂₂-Einträge des Mittelpunkts wurde der Zielwert nahe null und die Rundung der vier übrigen Kräfte paarweise gleich gehalten. Die Mittelpunkte stehen in construct.py. Eine Optimalaussage über die Richtung oder die Wahl der Messzelle ist damit nicht verbunden.

Die fünf zugehörigen Parameter κ, m, a, b, c bestimmt construct.py per Newton aus fünf Signalen. Der Ausgangspunkt (105,4) mit Kalibrierung dient als Startwert. Die endgültigen Parameter erfüllen ausschliesslich die Freiheiten aus #541, ohne zusätzliche Kalibrierbedingung im Fit. Ihre Dezimaldarstellungen mit 50 Nachkommastellen in params.json sind für die Prüfung als exakte rationale Werte definiert. Dieselben fünf Parameter eines Falls gelten für alle vier W-Werte. Die Konstruktion setzt Kenntnis des Zielverhaltens voraus und ist kein Blindversuch.

## Prüfung ab den exakten Eingaben

certify.py berechnet alle 16 Zustände erneut. Wie in #541 prüft zertifikat.one mit rationaler Arithmetik eine Kontraktion im Radius ρ = 10⁻⁷⁰ der Maximumsnorm mit lokaler Existenz, Eindeutigkeit, zulässigen Zeiten und Gewichten. Die linearen Messfunktionen haben entsprechende Fehlerschranken. Für Kräfte reicht 2Kρ wegen der Zeilensumme 7K/5 bei K = 2²¹. Für w₄ reicht ρ und für D = w₉−w₈ reichen 2ρ. Der Prüfer schliesst |P| ≥ 10⁻⁷ bei allen vier W-Werten aus.

Für jeden der neun Messwerte mit Zentrum y, Fehlerschranke e und Schrittweite h wird rational geprüft

    1/2 − |y/h − round(y/h)| − e/h > 0.000999.

Damit betreffen die Rundungen jeweils auch die eingeschlossenen Lösungen. Die gerundeten Ganzzahlen in packet listen P₁₅, P₁₇, P₂₀, P₂₂ für W⁻ und W⁺ in dieser Reihenfolge und anschliessend w₄⁻. Zusätzlich wird w₄⁻ mit acht Nachkommastellen direkt aus dem ungerundeten Zentrum geprüft. Die Vorzeichen der Ziele bei W = 2051 sind paarweise verschieden mit |D| > 2.378·10⁻¹¹. Das gilt bei bekanntem N bereits getrennt für jede Ordnung.

Ein immer entscheidender Leser mit genau diesen Eingaben muss auf jedem Paar mindestens einmal irren. Ein Leser mit Enthaltung kann beide Fälle offenlassen. Jede reelle Schätzung von D, die nur von den neun Rundungen und N abhängt, hat auf mindestens einem Fall des jeweiligen Paares einen absoluten Fehler grösser als 2.378·10⁻¹¹, da der Abstand der Ziele mehr als das Doppelte beträgt. Weder globale Mehrdeutigkeit bei exakten ungerundeten Signalen noch allgemeine Grenzen für andere Raster folgen daraus.

## Ausführung

Im Ordner pair neben den entpackten Quellen von #541 in ../old, Python 3.11+ und Standardbibliothek.

    python3 -I -B -S construct.py
    python3 -I -B -S certify.py

Der erste Lauf rekonstruiert die Eingabeparameter, der zweite prüft die endlichen Parameter unabhängig von der Suche und vergleicht Ergebnisdateien byteweise. witness.json enthält die vollständigen Zentren in der Reihenfolge W = 2048, 2042, 2054, 2051. certificate.json enthält die Prüfwerte. Die Option --generate bei certify.py schreibt diese beiden Dateien neu.

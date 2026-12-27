# N139–143 · Was passiert nach dem ersten lokalen Stopp?

Der stetige Abgriff versorgt den gegensinnigen Impuls 49/500 über alle 32 Kontakte. Beim gleichsinnigen Impuls 1/5000 verweigert A den sechsten Auftrag. B kann beim ersten Kontakt nach der Nachricht anhalten. Bis dahin hat B drei weitere Paare beschleunigt.

[Plan](../Plan.md) · [Prüfer](test.py) · [Lauf](Lauf.txt) · [Vorserie auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/12bf3be9298b03dac37da037129de857cba58e83/research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/pruefung)

## N139 · Entnahme und Rückwirkung

Wir verwenden das Netz aus N130 in Einheiten von E₀. Jede Station hat einen Speicher z und einen leeren Tank. Anfangs ist nur der erste Platz der drei Plätze von B nach A mit eins besetzt. Die Gegenleitung hat ebenfalls drei Plätze. Mit ankommendem r, gewünschtem Befehl u und Ausgang y gilt

    h = (3z + 4r)/5,  y = (3r − 4z)/5,
    z' = h/(1 + 1024 u²),  g = (h² − z'²)/2.

Die Gutschrift g ist vor der Entscheidung verfügbar. Auch beim abgelehnten Auftrag bleibt sie im Tank. Der Koeffizient 1024 ist gesetzt. Für t = 1024 u² ≥ 0 gilt 0 ≤ 1 − (1+t)⁻² ≤ 2t. Somit ist 0 ≤ g ≤ 1024 h² u². Die Änderung am Speicher verschwindet stetig mit u. Die spätere Entscheidung über die Ausführung bleibt diskret. Die lokale Gleichung z²+r² = z'²+y²+2g folgt durch Ausmultiplizieren. Die entnommene Welle verändert über z' den nächsten Ausgang und nach drei weiteren Takten den Eingang der Gegenseite. Bei j=7 sind die ungedämpften h gleich −163752/390625 und −1188/3125. Die Kraftgrenze |u| ≤ 1 und die Bedingung Tank ≥ u² gelten je Arm.

Die Vorhersageregel der Vorserie arbeitet in einem reinen Sektor. Für w[j]=x[j+4] gilt D(s)w = 128(p+u) mit Einzelschrittverzögerung s. D hat acht Grade und spiegelgleiche Koeffizienten, beginnend mit den fünf Zahlen in rows im Prüfer. p ist nur bei j=0 ungleich null. Aus den acht Messwerten w[j−14] bis w[j−7] und sechs eigenen Befehlen prognostiziert der Regler die fehlenden sechs Werte ohne Fremdlast und setzt den nächsten prognostizierten Wert auf null. Die Strecke erhält den tatsächlichen Impuls. Die Vorgeschichte ruht. Für den gegensinnigen Sektor kehrt B das Vorzeichen um. Der Prüfer verwendet bis zum ersten Stopp die gemeinsame Sektorrechnung, danach nur noch den lokal verfügbaren Vorlauf.

| Sektor und Stärke | Exakt | Messraster 2⁻²⁰ |
|---|---|---|
| + 1/5000 | A bei 12, B Fernstopp 15 | beide bei 8 |
| − 49/500 | gedeckt | gedeckt |
| + 1/16384 | gedeckt | beide bei 9 |
| ± Ruhe | gedeckt | gedeckt |
| + 1/4096 | A bei 10, B Fernstopp 13 | beide bei 8 |
| − 1/4096 | gedeckt | gedeckt |

Die letzten zwei Zeilen sind Zusatzkontrollen. Gedeckt bedeutet 32 Kontakte je Arm. Alle lokalen Ablehnungen in dieser Tabelle sind Tankgrenzen. Bei +1/5000 exakt stehen A am Schnitt 12 rund 0,005356 E₀ zur Verfügung. Der Bedarf beträgt 0,011142 E₀. Das Scheitern des gegensinnigen Zeugen aus N138 überträgt sich hingegen nicht auf den neuen Abgriff. Bei endlicher Auflösung bedeutet Deckung noch keine Stabilität. Die 20-Bit-Messung liefert bei −49/500 bereits 25 statt acht ausgeführte Befehle je Arm. Wir runden zur nächsten Rasterstelle, bei Gleichstand zum geraden Index. Die übrige Rechnung ist exakt.

## N140 · Vom Hub zur Zeitgleichung

Jeder ausgeführte Nichtnullbefehl aktiviert zwei frische Massen m in Ruhe. In der Zeit τ wirken die Kräfte ±J₀u/τ. Größen in Einheiten m, τ, J₀τ/m für den Weg und E₀=J₀²/m für die Energie ergeben die Wege ±u/2 und die Geschwindigkeiten ±u. Der messbare relative Hub d ist u. Als zusätzliche Kopplung setzen wir den gemessenen Hub an Stelle des Befehls in D(s)w = 128(p+d) ein. Das erfordert eine Auslesung innerhalb des Takts und eine passende Skalierung.

Eine zusätzliche Lastprobe verwendet eine Feder zwischen den Massen mit dimensionsloser Steifigkeit k. Wir betrachten einen impliziten Mittelpunktschritt aus Ruhe. Bei Gegenkräften ∓kd/2 am Mittelpunkt ist die Endgeschwindigkeit der ersten Masse v=u−kd/2. Wegen d=v folgt

    d = u/(1+k/2),  W = ud = v² + kd²/2.

Für k=2 halbiert sich der Hub. Schon im ersten Nichtnullschritt verschiebt sich w gegenüber dem unbelasteten Soll um −64u/D(0). Um den Hub u zu erhalten, wären der doppelte Antrieb und die doppelte Arbeit nötig. Dies ist eine zusätzliche diskrete Belastungsprobe. Die Tabelle verwendet k=0.

Die Einwegkopplung lässt sich in diesen Koordinaten nicht einfach als gemeinsame glatte stationäre Wirkung lesen. Der Rest der Zeitgleichung enthält einen Term −128d. Der mechanische Rest (1+k/2)d−u hat bei unabhängig festgehaltenem Befehl keine Ableitung nach w. Als direkte partielle Ableitungen desselben zweimal stetig differenzierbaren Potentials müssten die gemischten Ableitungen übereinstimmen. Andere Variablen, dynamische Wandler oder modifizierte Gleichungen sind damit offen.

## N141 · Bilanzgrenze

Der Antrieb übt auf die Massen entgegengesetzte Kräfte aus. Die Reaktionskräfte am Antrieb sind jeweils entgegengesetzt zur Kraft auf die zugehörige Masse. Bei k=0 erhält jede Masse u²/2 an Energie. Der Gesamtimpuls des Paares verschwindet. Der ideale innere Antrieb liefert die Arbeit u² aus dem Tank. Der Prüfer kontrolliert nach jedem Kontakt

    (Summe aller acht Speicher- und Leitungsquadrate)/2
      + beide Tankstände + gesamte abgegebene Paararbeit = 1/2.

Als transportierte Ausgänge bleiben die Paare ausserhalb des Netzes. Die Modellrechnung schliesst die mechanische Arbeit am Paar ein. Für die ursprünglichen 28 Zeitstützen, vier Gewichtsreaktionen, die Betätigung der Entnahme, den Wandler zur Zeitgleichung, das Nachladen, die Uhr und den Rechner fehlen Kraft-Weg-Gesetze oder Leistungsdaten. Sie dürfen nicht als kostenlos gelten. Die vollständige physikalische Bilanz bleibt offen.

## N142 · Unabhängige Abschaltung

Die betroffene Station sperrt vor der Zahlung ihren Antrieb dauerhaft und sendet ein Stoppbit auf einer eigenen Leitung. Das andere Ende empfängt es nach drei Takten vor einer neuen Entscheidung und kann früher aus eigener Deckungsprüfung stoppen. Bei Stopp j kennt der andere Arm für j bis j+2 alle nötigen Messdaten bis höchstens w[j−5], gesendet spätestens bei j−1. Er verwendet seine eigenen früheren Befehle weiter unter der bisherigen Symmetrieannahme. Die ersatzweise eingetragenen Nullen im jüngsten Teil der Historie werden vor der Abschaltung nie als Prognosedaten gelesen. Ab der ersten Abweichung endet die Aussage zur Zeitantwort. Der Prüfer bilanziert den Auslauf der Befehle. Der gesperrte Speicher streut bis dahin mit u=0 weiter.

Der Messkanal der Vorserie sendet je aktivem Arm vor der lokalen Prüfung x[j] im Bereich ±1/16 in 18 Bits bei 20 Nachkommabits. Jeder Bitplatz trägt extern 2⁻²⁰ E₀, auch beim Alarm. Die drei Takte Flugzeit lassen sich mit empfangsseitiger Speicherung ohne erneute Gutschrift abrechnen. Bei +1/5000 mit Raster sind 326 Bitenergien gesendet, davon vor Eingang bei 9 noch 110 unterwegs und 216 angekommen. Nach Entleerung sind alle 326 angekommen. Exakte Messungen haben hier keine endliche Kodierung. Die Kanalzeile zählt dafür nur Alarme. Beim Fernstopp ist der Schnitt unmittelbar vor dessen Empfang protokolliert. Ohne Alarm wird nach 32 Kontakten bilanziert. Eine physikalische Archivierung aller verworfenen Rechnerzustände ist nicht konstruiert.

## N143 · Restzustand und Wiederanlauf

Bei +1/16384 exakt verbleiben nach 32 Kontakten rund 0,081961 E₀ im Netz sowie 0,163905 und 0,225500 E₀ in den Tanks. Für die Anfangsenergie fehlen 0,02863415626… E₀. Bei +1/5000 exakt fehlen nach dem Auslauf rund 0,281337 E₀. Ohne Rückgewinnung oder Zufluss kann kein internes Umverteilen diese Verluste ausgleichen. Auch bei Ruhe weichen die acht Netzwerte nach 32 Schritten von der Anfangsbelegung ab. Dies schliesst eine spätere Rückkehr bei Ruhe nicht aus. Stoppregister, Nachrichten, Positionen und Paarvorräte wären zusätzlich wiederherzustellen. Wegen des fehlenden Rückführungsmodells bleibt der physikalische Neustart NOT_RUN.

Im Protokoll stehen 0 und 20 für exakte bzw. gerasterte Messung, end für 32 Kontakte. floor12 gibt abgerundete Billionstel in der Reihenfolge Netz, Tank A, Tank B, abgegebene Arbeit A und B an. channel zählt gesendet, unterwegs und angekommen.

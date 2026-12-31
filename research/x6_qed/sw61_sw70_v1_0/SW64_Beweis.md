# SW64 · Kontinuierlicher Nachweis für den belasteten Knoten E

Unter [SW61](Pruefplan.md) erzwingt jede freigegebene Aufzeichnung dieselbe elektrische START- und Ereignisbelegung für alle mit ihr verträglichen Verläufe. Der Beweis benutzt als Zeitzeugen einen intakten H- oder W-Zweig und als Dauerzeugen **C oder B**. Diese Kombination existiert auch bei gemeinsamem stillen Ersatz von A und B. Der Prüfer muss sie nicht identifizieren.

## Unabhängige Spannungsgrenzen

Zeiten in ps, Pegel in mV. Setze G = 0,04023 S, U = 20/G, T = 11/G, P = 50. Knoten V und Puffer Y bleiben in [0,U]. Beim Abschalten aus Sättigung sind die Lösungen von T V′ = −V und P Y′ = V−Y

- V₀(t) = U exp(−t/T)
- Y₀(t) = U [T exp(−t/T) − P exp(−t/P)] / (T−P).

Die Positivität beider Filter macht diese Lösungen zu Obergrenzen bei Tief und ihre Komplemente bezüglich U zu Untergrenzen bei Hoch, unabhängig von der Vorgeschichte. [grenzen.py](grenzen.py) rechnet ohne Simulator mit Brüchen. Für x ≥ 0 teilt es x durch m = max(1,⌈x/2⌉). Für y = x/m begrenzen die Summe bis Grad 14 und diese Summe plus y¹⁵/(15! · (1−y/16)) die Funktion exp(y), da jedes weitere Termverhältnis höchstens y/16 beträgt. Die Potenz −m vertauscht die Schranken. [grenzen.json](grenzen.json) rundet nach aussen auf µV.

Nach 250 Hoch liegt V bei mindestens 297,892, nach 250 Tief bei höchstens 199,250. Das deckt alle festen Komparatorschwellen von 225 bis 275 und die Beobachtungsschwelle 250 ab.

## Zählung ohne Kenntnis der Impulse

Betrachte je Leitung die K maximal zusammenhängenden Hochphasen [s,e] der vereinigten Rechtecke mit L = e−s ≥ 3000. Jede Länge und jede positive Pause sind zugelassen. Wegen monotonen Anstiegs bzw. Abfalls gibt es pro Phase höchstens eine steigende Querung eines festen Komparators, gegebenenfalls in [s,s+250). Folglich speichert ein korrekter Zeitzeuge höchstens K Marken. Die Aufzeichnung enthält alle Anfänge samt Auslauf auch am Serienende.

**C intakt.** Jeder nominelle Probenpunkt in [s+300,e−50] liegt selbst nach ±50 Verschiebung sicher im Hoch. Die Länge von mindestens 2650 enthält auf dem 1000er Raster mindestens zwei aufeinanderfolgende Punkte. Die Gruppen verschiedener Phasen sind disjunkt. Ein erlaubter Lauf mit höchstens drei Einsen kann keine zwei Gruppen enthalten. Somit werden mindestens K Läufe benötigt, selbst bei unsicheren Entscheidungen an anderen Punkten. Ferner muss L < 4350 gelten, sonst enthält das sichere Intervall mindestens vier Punkte. Der kleinste Abstand realer Proben ist 900, ausreichend für die festgelegte Erholung.

**C defekt.** Dann ist B intakt. Jeder Abschnitt [s+250,e] liegt durchgehend über der B-Schwelle und übersteht die 300 Hochqualifikation. Er gehört zu einem Paar mit kompensiertem Anfang vor s+250 und Ende frühestens e. Ein kurzes Tief unter 500 kann ein Paar verlängern, bei längerer Pause ist B wieder bereit. Bei fehlendem Abschluss sperrt die Serie. Für jedes Paar beträgt der Breitenfehler höchstens 200 inklusive Rundung. Enthielte ein Paar zwei solche Abschnitte, wäre die gemessene Breite grösser als 6000−250−200 = 5550, unvereinbar mit höchstens 3500. Es werden mindestens K Paare benötigt und L < 3500+250+200 = 3950.

## Zuordnung

Bei Freigabe sind alle Anzahlen gleich und daher exakt K, einschliesslich K = 0. Jede Phase hat ihren eigenen Eintrag im korrekten Zeitzeugen. Zwei aufeinanderfolgende ungerundete Auslösungen liegen mindestens 8000 auseinander, die Phasenanfänge also mehr als 7750. Wegen L < 4350 ist die Pause **grösser als 3400**. Diese Aussage folgt aus Freigabe. Es gibt keine entsprechende Einschränkung am Eingang. Vor jeder Phase liegt V somit unter 225, auch vor der ersten aus Ruhe. Jede Phase erzeugt genau eine echte steigende Querung bei 250 mV.

Die echte Querung und die Auslösung liegen in demselben Intervall der Länge 250. Mit 500 Messfehler und 500 Rundung beträgt der Abstand von der korrekten Marke weniger als 1250. Die START-Marken 4000 bis 6000 erzwingen die Lage in [2000,8000), die Datenmarken 2000 bis 8000 den richtigen 10000er Takt. Beide Zeitlisten müssen je ID den einen START und je Port die gleiche chronologische Taktbelegung aufweisen. Nicht darstellbare Mehrfachbelegungen sperren. Damit ändert auch eine andere Wahl des defekten Zweigs bei derselben Aufzeichnung die Belegung nicht. Weitere Prüfungen einschliesslich Z, A, Abbruchregister und Bindung können nur sperren. Ein zusätzlicher Anstieg in der gemeinsamen Blindzeit erzwingt daher auch bei vollständig passenden falschen A/B-Daten eine Sperre.

## Nichtleere Klasse über das gesamte Toleranzband

Bei intakten Zweigen, gültigem Plan und Protokoll, Offset 5000 und mindestens 20000 Ruhe zwischen Einzelpulsen derselben Leitung gilt für jeden 3000er Puls ab seinem Anfang Folgendes.

- H und W runden auf Offset 5000 oder 6000. Z1 und Z2 zählen jeweils einmal. B beginnt gemessen zwischen −100 und 350 relativ zum Anfang und hat eine Breite zwischen 2550 und 3450. Alle Sperren sind vor dem nächsten Puls abgelaufen.
- C hat genau drei Einsen, nominell bei 750, 1750 und 2750. Selbst die späteste davon liegt vor Ende und die früheste nach sicherem Anstieg. Die benachbarten Proben liegen sicher tief. Die Anfangsprobe passt zu beiden Marken.
- Nach 2000 Ruhe liegen V und Y bei höchstens 0,406. Bis 300 bleibt Y unter 295 (Anstieg aus Ruhe plus höchstens dieser Rest). Von 600 bis 3000 liegt Y über 429, ab 3200 bis zum nächsten Puls unter 291. So bleiben bei ±20 Apertur und ±5 Pegelfehler genau fünf A-Proben hoch, nominell bei 750 bis 2750 im Abstand 500. Die erste passt zu beiden Marken. Die langen Pausen lassen den Erholungsalarm inaktiv, die Ruheproben haben Code 0 oder 1.

Damit bleiben diese zulässigen Kontrollen nutzbar. Der Nachweis betrifft den Modellvertrag mit intakter Referenz und Verwahrung. Er liefert weder exakte Querungszeiten noch die Zahl überlappender Quellanregungen und sagt nichts über Licht, Detektionswahrscheinlichkeit oder die Realisierung der Fehlertrennung aus.

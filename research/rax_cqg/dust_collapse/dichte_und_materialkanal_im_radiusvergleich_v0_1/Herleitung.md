# Vierervolumen, Radiusentscheidung und Überdeckung

## 1. Die beiden Kugelinnenräume

Setze c=(t−1/2)/8, w=−z−c, q=x²+y². Das frühe Fenster dauert T=1/16 und liegt symmetrisch um t=1/2. Es enthält zu jeder Zeit dieselbe Zylinderscheibe q≤4096 mit 0≤w≤1. Ihre z-Translation hat Jacobi-Determinante eins. Das flache Vierervolumen ist V=T·4096π=256π. Ein homogen erzeugtes Ereignis hat bedingt auf das Fenster unabhängig gleichverteilte Werte für t, q, den Azimut und w in den vereinbarten Bereichen. Für den Kugeltest gilt die Äquivalenz

    q + (R−c−w)² < (R−c)²   ⇔   q < 2(R−c)w−w².

Die rechte Schwelle bleibt im ganzen Zylinder zwischen 0 und 4096. Ihr Maximum erreicht sie bei w=1, R=2048 und c=−1/256 und beträgt 4095+1/128. Der Rand hat Mass null. Die bei gegebenem t,w zugehörige Innenfläche ist π mal Schwelle. Durch Mittelung mit E[w]=1/2, E[w²]=1/3 und E[c]=0 folgt

    f_R = (R−1/3)/4096,
    f_1024 = 3071/12288,      f_2048 = 6143/12288.

Die kleine Kugel ist im Beobachtungsfenster in der grossen enthalten. Der Anteil des Unterschieds ist exakt 1/4 und ΔV₄=64π. Für eine Poisson-Intensität ρ ist μ=ρV die erwartete Zahl zusätzlicher Ereignisse. Die Zahl D der abweichenden Meldungen eines gekoppelten Paars hat als Poissonzählung auf der Differenzmenge den Mittelwert ρΔV₄=μ/4 und P(D≥1)=1−exp(−μ/4). Die exakte 95-%-Paarschwelle ist μ≥4 ln 20≈11,983. Dieser Schluss verwendet beide Seitenmeldungen desselben Punkts in zwei hypothetischen Welten.

## 2. Eine unbekannte Welt

Bei festem Radius hat K bedingt auf N=n das Binomialgesetz mit Parametern n,f_R. Eine einzelne Messung verrät dem Leser nicht, welches ihrer Bits im anderen Modell gewechselt hätte. Als Referenz dienen unabhängige markierte Kalibrierwelten. Je Dichte wird pro Radius der über 512 Referenzläufe gepoolte Innenanteil gebildet. Ihr Mittel τ ist die Schwelle. Bei n>0 und k/n>τ ist die erzwungene Wahl 2048, sonst 1024. Bei n=0 gilt die im Vertrag festgelegte Gleichstandsregel. Die Klassifikation setzt gleich gewichtete Alternativen in der Auswertung voraus.

Zur nachträglichen Fehlerkontrolle kann man diese bereits festgelegte Schwelle verwenden. Bei R=1024 ist die bedingte Fehlerwahrscheinlichkeit P(K>⌊nτ⌋), bei R=2048 ist sie P(K≤⌊nτ⌋). Wird mit der Poissonwahrscheinlichkeit für n gemittelt, ergeben sich die bedingten Modellfehlerraten für die trainierte Schwelle. Die Auswertung in gegenrechnung.py begrenzt die Masse des abgeschnittenen oberen Schwanzes auf weniger als 1,1·10⁻¹⁴. Der Generator und der Leser verwenden diese analytische Nachrechnung nicht. Fehlerkontrolle.json enthält den Vergleich mit unabhängigen Testläufen.

## 3. Kandidatenmenge und exakte Monte-Carlo-Intervalle

Bei k/n oberhalb von τ ist nur der Score der kleinen Hypothese positiv, bei k/n unterhalb von τ nur derjenige der grossen. Beide sind bei n=0 null. Je wahrem Radius liefern 1023 eigenständige Kalibrierwelten einen Scorevektor. Die kritische Schwelle ist dessen 973. Wert in aufsteigender Sortierung, denn ceil(0,95·1024)=973. Jeder Kandidat, dessen Score die eigene Schwelle höchstens erreicht, bleibt in der Menge. Da mindestens ein Score null ist, kann die Menge nicht leer sein.

Durch Austauschbarkeit innerhalb einer Radiusklasse hat der Rang des neuen Scores unter den 1024 Scores nach zufälliger Auflösung eventueller Bindungen Gleichverteilung. Der Einschluss aller Bindungen an der Schwelle kann das Ergebnis nur konservativer machen. Die Überdeckung ist deshalb je Radius marginal mindestens 973/1024. Sie muss in einem einzelnen endlichen Testsatz nicht exakt 95 % betragen. Für die Vorabentscheidung wurden keinerlei Testlabels verwendet. Die ausgewiesenen Clopper-Pearson-Intervalle für einen Testanteil verwenden die unabhängigen Bernoulli-Fälle der jeweiligen Klasse bei fixierter Kalibrierung. Die ausgewiesenen 95-%-Intervalle sind punktweise. Die zusätzliche Kontrolle der vier Paarquoten verwendet exakte zweiseitige Binomialtests und verwirft bei p<0,01/4.

## 4. Grenzen des Schlusses

Dichte ändert die Stichprobengrösse in einer festen Raumzeitregion. Eine unmarkierte Sammlung bleibt unter demselben Generator radiusunabhängig, selbst wenn ihre gesamte Ordnung verarbeitet wird. Das Signal im neuen Kanal entsteht, weil die Innenanteile der beiden Kugeln im ausgerichteten Fenster verschieden sind. Eine ungünstige Fensterlage, ein anderer Detektor oder eine vom Material abhängige Ereignisrate würden die Übertragbarkeit der Kalibrierung verändern. Die nötige ausgedehnte, kalibrierte Materialapparatur und ihr später Sammler sind im frühen physischen N23-Archiv nicht verfügbar. Eine kontinuierliche Radiusrekonstruktion oder ein Kontinuumslimes der Causal Set Theory folgt aus diesem Versuch nicht.

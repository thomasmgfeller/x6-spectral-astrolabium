# X6 · Winkelregel und Radwechsel

## 1 · Fragestellung und Ausgangslage

Eine Modelluhr soll die Zeitspanne zwischen zwei Kontakten aus ihren Anzeigen bestimmen. Die Kontakte heissen 8, 9, 10 und anschliessend X₁ bis X₃₀. Ein Abgriff entzieht den Zeigern Geschwindigkeit. Im Versuch #564 kehrten sich bei unveränderter Kopplung K = 1/128 die Zeiger beim versuchten Abgriff an X₁₉ in 38 der 39 Präparationen um. In der übrigen Präparation lag diese Grenze bei X₂₀. Die alte Rechnung wurde bis zum untersagten Stoss in beiden Radvarianten wiederholt. Dieser Stoss gehört in keiner Reihe zu den Messdaten.

Der neue Leser darf nur frühere Anzeigen verwenden, um die Stärke des nächsten Winkelabgriffs festzulegen. Das Ziel des Hauptversuchs ist eine lückenlose Zeitmessung von 10 bis X₂₄ mit einer relativen Abweichung von höchstens 2 % bei Radkopplung η = 1/32768. Als Vergleiche dienen eine halbierte Radkopplung, ein einfacher fester Winkelabgriff und die Verlängerung bis X₃₀. Die Grenze X₃₀ ist der letzte Kontakt, den die verwendete Mechanik zulässt. Sie ist keine gemessene Ausfallstelle.

Die 39 Präparationen aus #564 waren bekannt. Hinzu kommen zwölf Kombinationen von W = 2052, κ ∈ {102, 110}, H/κ ∈ {63/16, 65/16} und U₇ ∈ {−1/40, 0, 1/64}. Die Verläufe sind gezielt ausgewählte Modellfälle. Die beiden Prüfraster der Mechanik und die zwölf Ergänzungen sind keine externen Replikationen. Plan und Zusatz sind intern dokumentiert. Der Einzelwechsel wurde nach Sichtung der Hauptdaten untersucht.

## 2 · Was der Regler wissen darf

Für jedes der beiden Paare gilt Jᵢ = Kᵢ Yᵢ mit Winkel Yᵢ, Messimpuls Jᵢ und Kᵢ = 1/Nᵢ. Start ist N₈ = 128. Bei 8 erfolgt nach dem Winkelabgriff eine einzige Geschwindigkeitsprobe P mit β = 1/16. Deshalb ist Ω₈⁺ = 32P. Der Impuls J₈ wird nicht ein zweites Mal abgezogen. Ab dann trifft die Paare keine weitere Differenzlast. Plus bezeichnet das Tempo nach dem Abgriff.

    Ωᵢ⁺ = 32P − 2 Σ₉≤ⱼ≤ᵢ Jⱼ
    Nᵢ₊₁ = d Nᵢ
    16 Jᵢ,oben ≤ d Ωᵢ,unten⁺

Für beide Paare zugleich wird der kleinste Faktor d aus 1, 2, 4, 8, … gewählt, der die Ungleichung erfüllt. In diese Entscheidung gehen nur die bisherigen quantisierten Impulse und das Starttempo ein. Die nächste Zeitspanne ist unbekannt. Der Faktor 16 ist eine gewählte Sicherheitsreserve. Das Modell berechnet die Rückwirkung jedes Abgriffs. Ein zusätzlicher Energieaufwand für die Umstellung selbst ist nicht angesetzt.

Für jede positive Folgespanne S wächst der Winkel um Ωᵢ⁺ S. Aus der Schaltregel folgt punktweise

    Jᵢ₊₁ = Jᵢ/d + Ωᵢ⁺ S/Nᵢ₊₁
    Ωᵢ₊₁⁺ ≥ (7/8 − 2S/Nᵢ₊₁) Ωᵢ⁺.

Bei Nᵢ₊₁ ≥ 128 genügt S < 56 für ein positives Resttempo, sofern die freie Mechanik und die Messung sonst zulässig sind. Im untersuchten Bereich bestätigt die Intervallrechnung S < 1/2 für jeden Kontakt. Die Winkelfolge schaltet an X₁₃ auf 1/256, an X₁₉ auf 1/512 und an X₂₄ oder X₂₅ auf 1/1024. Eine Umstellung gilt ab dem genannten Kontakt. Die Entscheidung fällt einen Kontakt früher.

## 3 · Verzweigungen, Fehler und Zeitmessung

Die Energie zu Beginn ist 64. Der Rand ist frei, die zusätzliche Trägheit null. Die Last jedes einzelnen Kontakts liegt unabhängig in [−10⁻⁶, 10⁻⁶]. Ein Messschritt ist δ = 10⁻¹¹. Zum Rundungsfehler von höchstens δ/2 kommt ein Leserintervall von ±δ hinzu. Setze h = 3δ/2. Für k Impulse seit 9 einschliesslich des aktuellen Impulses wird Ωᵢ⁺ um ±(32+2k)h erweitert, Jᵢ um ±h.

Für die gewählte Verzweigung muss die Ungleichung auch mit dem grössten J und dem kleinsten Ω beider Paare gelten. Bei d > 1 muss wenigstens ein Paar für d/2 bereits mit dem kleinsten J und dem grössten Ω scheitern. Daher führt der gesamte Lastbereich einschliesslich der Ableseunsicherheit jeweils zur selben Entscheidung. Dies wurde bei jeder verwendeten Verzweigung geprüft. Die Mechanik selbst liefert die Hüllen für diesen Nachweis. Der Regler erhält nur die Anzeigen.

Bei veränderlicher Kopplung werden die Impulse vor der Differenzbildung in Winkel umgerechnet. Das Tempo vor i ist das Resttempo des Vorgängers.

    Sᵢ = (Nᵢ Jᵢ − Nᵢ₋₁ Jᵢ₋₁) / Ωᵢ₋₁⁺
    Fehler des Zählers ≤ (Nᵢ + Nᵢ₋₁) h

Der Leser schneidet die Zeitintervalle der Paare A und B. Der gemeinsame Bereich muss vollständig oberhalb der aktiven Radzeit liegen. Wie in #564 werden aus sieben Radimpulsen je Kontakt die beiden äusseren Hübe über ihre gemeinsame Federenergie C und der mittlere Hub über die Impulsnorm im Quadrat geprüft. Die drei Krümmungen müssen strikt positiv bleiben. Die Formeln und Fehlerradien aus der Vorstudie sind im Paket enthalten. Hier bleiben C > 2,80·10⁻⁶, die mittlere Krümmung > 0,0485 und der Vorsprung vor der Radzeit > 0,0499 in allen vier Grundvarianten ab 9.

An 9 liefert A genau einmal den Gang ρ = (t₉ − t₈)/S₉,A. Ab 10 schätzt B jede bereits abgelaufene Spanne als ρ Sᵢ,B. Der Zielabstand tᵢ − tᵢ₋₁ wird erst bei der Kontrolle eingesetzt und um ±2h erweitert. Ein Intervall vollständig innerhalb von ±2 % besteht. Schneidet es nur die Grenze, bleibt der Nachweis offen. Liegt es vollständig ausserhalb, ist die Toleranz sicher verletzt. In einer Folge hat ein sicherer Verstoss Vorrang vor einem früheren offenen Ergebnis.

## 4 · Woran das Hauptziel scheitert

Bei η = 1/32768 erreichen mit der Regel alle 51 Fälle X₂₁. Bei X₂₂ sind zwei offen. Beim neuen Fall mit κ = 110, H/κ = 63/16 und U₇ = 1/64 liegt der rein mechanische Zeitfehler dort zwischen 1,9986 % und 1,9990 %. Die Anzeigehülle reicht von etwa 1,9919 % bis 2,0057 %. An X₂₃ liegt bereits die Untergrenze der Anzeige über 2,014 %. Eine feinere Auswertung der Anzeige allein würde den mechanischen Zeitfehler an X₂₃ nicht beseitigen.

Bis X₂₄ sind unter den 39 bekannten Fällen 34 bestätigt, drei sicher ausserhalb und zwei offen. Von den zwölf zusätzlichen Fällen sind acht bestätigt und vier sicher ausserhalb. Beide Zeigerpaare laufen weiter. An X₃₀ haben 25 der 51 Verläufe die Toleranz sicher verletzt. Bei η = 1/65536 erreichen alle 51 das Ende der getesteten Kette. Die höchste obere Fehlergrenze bleibt unter 1,92664 %.

## 5 · Was ein fester Abgriff leistet

Die Kontrolle verwendet ab 8 durchgehend K = 1/512 und erhält bei 9 eine eigene Eichung. Bei η = 1/65536 erreichen auch damit alle 51 Fälle X₃₀. Die grösste obere Fehlergrenze liegt unter 1,90338 %. Bis einschliesslich X₁₃ liefert die Regel in allen 51 Präparationen bei gleicher Radkopplung die kleinere obere Fehlergrenze. Von X₁₅ bis X₃₀ ist sie bei der festen Variante kleiner. Die direkten mechanischen Fehlerintervalle beider Varianten überlappen an allen verglichenen Kontakten. Eine grundsätzlich höhere mechanische Genauigkeit ist damit nicht belegt.

Eine feste Kopplung hat dennoch eine rechnerische Grenze. Falls dieselbe freie Kette mit positiver Dauer und unverändertem K über X₃₀ fortsetzbar ist, wächst J bei positivem Tempo streng. Für m weitere Abgriffe gilt bis zur ersten Umkehr

    Ω₃₀₊ₘ⁺ < Ω₃₀⁺ − 2m J₃₀
    Ω₃₀⁺/(2J₃₀) ≤ Ω₃₀,oben⁺ / (Ω₂₉,unten⁺ − Ω₃₀,oben⁺).

Die rechte Seite ist für beide festen Varianten und alle Paare kleiner als 11,811. Spätestens der zwölfte weitere Abgriff wäre daher bei konstantem K = 1/512 nicht mehr zulässig. Das entspricht X₄₂. Würde man die geregelte Kopplung nach X₃₀ auf ihrem dann erreichten Wert festhalten, wäre die entsprechende Grenze X₃₉. Für eine weiter regelnde Kopplung gilt dieses Argument nicht. Jenseits X₃₀ wurde kein Verlauf simuliert.

## 6 · Ein Wechsel ohne neue Eichung

Die Zusatzrechnung beginnt mit dem geregelten Hauptgerät. An einem vorgegebenen Kontakt X_b wird die Radkopplung von 1/32768 auf 1/65536 halbiert, einschliesslich aller sieben Abgriffe dieses Kontakts. Bis dorthin bleiben die bisherigen Messungen, die Eichung und die Rückwirkung erhalten. Von jedem der 51 Anfangszustände aus werden 30 mögliche Schaltorte gerechnet. Ausgewertet werden für jedes Ziel nur die Wechsel bis einschliesslich dieses Ziels.

Für X₂₄ ist X₁₈ der späteste Wechsel, der alle Fälle bestätigt. Die grösste obere Fehlergrenze beträgt rund 1,99404 %. Bei X₁₉ bleiben zwei Fälle offen. Ab X₂₁ liegt mindestens ein Fall sicher ausserhalb. Für X₃₀ ist X₇ der späteste bestätigte Wechsel mit höchstens 1,99573 %. Bei X₈ bleiben zwei Fälle offen. Ab X₁₄ tritt mindestens eine sichere Überschreitung auf. Diese Grenzen hängen von der gewählten Regel, der Messauflösung und den Lasten ab.

## 7 · Kontrollen und Reichweite des Befunds

Die Intervallrechnung rundet nach aussen mit der Einheit 10⁻⁷². Die gespeicherten Intervalle verwenden 10⁻²⁴. Für die 204 Grundverläufe und die vier Grenzläufe des Einzelwechsels prüft ein zweiter Rechenweg bei Nulllast neun mechanische Grössen pro Kontakt. Er verwendet dieselben Feldimpulse, Simpson-Integration und Runge-Kutta mit 128 und 256 Schritten. Die Toleranz liegt bei 10⁻⁸. Die Grenzläufe verwenden jeweils die Präparation mit der höchsten oberen Fehlergrenze am letzten bestätigten und am ersten offenen Schaltort.

Ein separater Prozess liest 6 448 Zeitschätzungen aus den Impulsen, ohne die Feldziele ab 10 zu erhalten. Hinzu kommen zehn absichtlich fehlerhafte Eingaben und elf verkürzte Folgen. Die Lastaussage beruht auf den Intervallrechnungen. Das Gerät, seine Kopplungen und die Eichung sind Modellannahmen. Der Versuch liefert keine unabhängig gemessene Eigenzeit eines kollabierenden Staubballs und keine Freigabe für P3.

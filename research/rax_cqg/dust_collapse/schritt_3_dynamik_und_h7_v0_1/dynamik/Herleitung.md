# Ein klassischer Übergang für markierte Staubhistorien

## Festgelegte Präparation

Zeit ist die Eigenzeit T des mitbewegten Staubs. Die Einheiten erfüllen G=c=1. Für die Sternoberfläche gelten R₀=10 und die separat vorgegebene Masse M. Das Randmass ist die Punktmasse auf diesem Anfangsradius, dieser Gesamtmasse, dem kollabierenden marginal gebundenen Zweig und einem leeren anfänglichen Markerregister. Eine konstante Dichte im mitbewegten Einheitsball B verteilt die konservierte Staubmasse nach dM=M·3 d³X/(4π). Die Masse innerhalb des mitbewegten Radius u ist M u³. Die Staubgrenze ist |X|=1. Der Übergang kennt die Orientierung des späteren Empfängers nicht.

Die marginal gebundene klassische Einstein-Staub-Gleichung (Ṙ)²=2M/R liefert auf dem kollabierenden Zweig Ṙ=−√(2M/R). Für eine innere Schale mit m(u)=Mu³ löst r(T,u)=R(T)u dieselbe Gleichung mit m(u). Die Anfangsableitung und der Radius zu T bestimmen hier die Fortsetzung bis zum klassischen Kollapszeitpunkt. Für zwei aufeinanderfolgende Zeitintervalle ist

    R(T+Δ)^{3/2} = R(T)^{3/2} − (3/2)√(2M) Δ.

Damit addieren sich Eigenzeitintervalle exakt. Die Rechnung endet bei x=7/16 mit x=T/T_end und T_end=5√5/3. Alle drei Oberflächen liegen dort bei R>2M. Die physikalische Annahme ist der flache homogene Staubinnenraum der klassischen Referenz. Der Ausdruck ist keine aus einer endlichen N23-Ordnung gewonnene Bewegungsgleichung.

## Zufällige Geburten und Randmass

Lokale Sender im Staub geben unabhängig voneinander ideale Nachrichten ab. Eine konstante Emissionsrate je Masseneinheit und Eigenzeit bestimmt den markierten Poissonprozess

    dΛ = ν dT dM,      ν=256 in den gewählten Modelleinheiten.

Die Rate ist als zusätzliche mikroskopische Annahme vorgegeben. Die entstandenen Ereignisse sind Aufzeichnungen passiver Materiemarker. Sie tragen keine zusätzliche gravitative Masse. Die Anzahl n in einem Intervall ist Poisson-verteilt mit Erwartung νMΔ. Bedingt auf n sind die Zeiten gleichverteilt im Intervall und die Raumorte unabhängig nach dM/M verteilt. Ein Zustand speichert die Materiepräparation, die Einbettungsdaten der bisherigen Emissionen und ihre Ordnung. Das ist ein expliziter klassischer stochastischer Übergang auf eingebetteten markierten Historien.

Für ungeordnete n-Tupel in Produktkoordinaten gilt das Gewicht exp(−Λ) ∏ dΛᵢ / n!. Bei zeitlich sortierten Geburten hebt die Wahl des geordneten Integrationsgebiets den Faktor 1/n! auf. Die Summe über alle n hat Norm eins. In zwei disjunkten Zeitsegmenten multiplizieren sich die Exponentialfaktoren. Die Summe über alle Verteilungen von n auf die beiden Segmente reduziert sich auf den binomischen Lehrsatz. Auf den archivierten rationalen Schnitten ist diese Identität für n=0,1,2,5,13,32 exakt nachgerechnet. Der allgemeine Schluss folgt aus der Potenzreihenidentität für beliebige nichtnegative Intensitäten. Der Ausdruck eines reinen Geburtszeitpunkts ist keine Quantenamplitude.

## Kausalordnung und Vorhersage des Randsignals

Im flachen Staubinneren ist ds²=−dT²+R(T)²dX². Zwei Emissionen sind zeitartig geordnet, wenn ΔT>0 und |ΔX|<Δη, wobei dη=dT/R(T). Die stationäre Nordpolmarke hat feste mitbewegte Koordinate X_b=(0,0,1). Ihre Reichweite für eine Emission zur Zeit T ist z=η(T_b)−η(T). Ein Marker trägt zum Randrecord bei, wenn |X−X_b|≤z. Die Verbindungsstrecke liegt im konvexen Materieball; gezählt werden Nachrichten, die bis T_b eingetroffen sein können. Im idealen Modell erreicht jede solche Nachricht den Empfänger. Die Auslese beinhaltet keine physische Photonenstatistik eines Punktdetektors mit endlichem Wirkungsquerschnitt.

Die Schnittmenge der Einheitskugel und der um ihren Nordpol liegenden Reichweitenkugel vom Radius z ist eine Linse. Ihre Schnittebene hat Abstand z²/2 vom Nordpol. Durch Addition zweier Kugelkappen mit Höhen z²/2 und z−z²/2 und mit Kappenvolumen π h²(r−h/3) ergibt sich für 0≤z≤2 der Anteil am gesamten Materieball

    F(z) = z³/2 − 3z⁴/16.

Die Reichweite bleibt hier unter 0,18. Der Erwartungswert empfangbarer Emissionen ist Λ_b=νM ∫ F(z(T))dT. Durch Einschränken des Poissonprozesses auf dieses Gebiet folgt P(mindestens ein Randrecord)=1−exp(−Λ_b). Für die analytische Integration setze a=√(2M)/2 und y_b=√R(T_b). Dann ist R(T)=(y_b+a z)² und dT=−R(T) dz. Somit ergibt sich ein Polynom-Integral

    Λ_b = νM ∫₀^{(√R₀−y_b)/a} (y_b+a z)² F(z) dz.

Die Prognosedatei wurde auf diesem Weg erzeugt und lokal mit SHA-256 festgeschrieben, bevor die getrennte numerische Referenz offengelegt wurde. Die Referenz integriert R und η per DOP853. Sie integriert an jeder Zeitstelle die zulässigen Ringhöhen in der Kugel mittels Quadratur. Die vollständig getrennte Monte-Carlo-Prüfung erzeugt für jede Historie die tatsächlichen Emissionsorte und -zeiten und entscheidet über deren direkten Abstand zum Empfänger.

## Was beim Schneiden einer Historie mitgeführt werden muss

Die Eingaben wurden gemeinsam umbenannt, neue Listen anders sortiert und die Station mit der Materie rotiert. Direkte Berechnung und segmentweise Fortsetzung reproduzieren die Zeitordnung einschliesslich aller über den Schnitt laufenden Relationen und der am Ende empfangbaren Nachrichten. Ein veränderter mittlerer Randradius wird bei der Verklebung verworfen. Zusätzlich wurde nach dem Prognoseabgleich das Empfangsmass für beide Emissionsregeln über die Emissionszeit vor und nach jedem Zwischenschnitt integriert. Beide Integrale beziehen sich auf denselben Endempfänger. Die beiden Nichtempfangswahrscheinlichkeiten multiplizieren sich zur direkten Endwahrscheinlichkeit für Nichtempfang. Für alle neun Schnitte ist der Beitrag aus früheren, zum Zwischenzeitpunkt noch unterwegs befindlichen Nachrichten positiv.

Ein Einpunktbeispiel zeigt die Grenze der Zustandsreduktion. Vergleiche eine einzige frühere Emission in Randnähe mit einer gleichzeitigen Emission im Zentrum. Ihre Orte werden so gewählt, dass bis zum Zwischenschnitt kein Empfang vorliegt. Auch vom Rand beim Start kann keiner der beiden Marker bereits eine Nachricht empfangen haben. Der Zustand aus bisheriger unmarkierter Einpunktordnung und bisherigem Randbit ist in beiden Fällen derselbe. Bis zum Endschnitt erreicht der nahe Marker die Station und der zentrale erreicht sie nicht. Bei ausbleibenden weiteren Geburten entstehen sicher verschiedene Endbits; dieses Ereignis hat im endlichen Versuch positive Wahrscheinlichkeit. Die Bedingung auf den eingebetteten Zustand lässt sich für diese Fortsetzungen deshalb nicht verlustfrei durch das alte Randbit mit der unmarkierten Einpunktordnung ersetzen.

## Welche Zusatzannahme die Vorhersage beeinflusst

Eine plausible alternative Intensität ist ν dT dM [1+(1−R(T)/R₀)]. Beide Regeln stimmen am Anfang überein und erhalten dieselbe Präparation und dieselbe klassische Geometrie. Auch die integrierte alternative Intensität ist über disjunkte Zeitintervalle additiv. Ihre zusätzliche Sensitivität auf die Kompression verändert jedoch die Empfangswahrscheinlichkeit. Bei M=4 liefert diese Regel etwa 69,21 % gegenüber 68,11 % für die konstante Rate. Eine Entscheidung zwischen diesen beiden Gesetzen benötigt unabhängige Emissionsdaten. Im physischen CST-DUST fehlt darüber hinaus eine Wirkung mit einem determinierten Historienmass und einer kalibrierten Materie-Randabbildung.

Das archivierte Präfix 1564 liefert ein eigenständiges endliches Hindernis. Zwei positive Erweiterungszeugen auf demselben N15-Träger erfüllen dieselben N13-Marginalen und die Austauschbedingungen. Trotzdem betragen die lokalen Gewichtsverhältnisse A:B einmal 1:1 und einmal 1:3. Die zehn lokalen Endtypkoeffizienten jedes Zeugen reproduzieren die zugehörige frühere Variante; die beiden Zeugen haben *untereinander* unterschiedliche A- und B-Koeffizienten. Die A- und B-Gesamtmasse beträgt bei beiden bedingt auf das Präfix 1/9. Bedingt auf A oder B liegt der A-Anteil für die beiden Zeugen bei 1/2 und 1/4. Wer aus den gemeinsamen Angaben nur einen einzigen Anteil meldet, hat daher auf mindestens einem dieser zwei Zeugen einen absoluten Fehler von mindestens 1/8. Diese Schranke gilt für diese lokale Zweigwahrscheinlichkeit. Sie ist keine Fehlerschranke für die hier simulierte Randstation.

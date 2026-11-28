# Geometrie der Zentrumsprüfung und Zeitformel für die Radarauslese

## 1. Voraussetzungen und Weglängen

Die Uhren und Gewichte stammen aus den zertifizierten N23-Zweigen im gesamten Rechteck der beiden Wirkungskoeffizienten mit Halbbreite 10⁻⁷. Besteht i≺j, ist der räumliche Abstand dᵢⱼ höchstens tⱼ−tᵢ. Bei einer Unvergleichbarkeit ist er mindestens |tⱼ−tᵢ|. Die Obergrenzen aller Kausalpaare liefern durch die Dreiecksungleichung Obergrenzen Dᵢⱼ für sämtliche Paare, auch für unvergleichbare. Alle Kantenlängen werden zuerst über die Uhrenintervalle nach oben eingeschlossen. Das Prüfprogramm berechnet die Wege einmal über Zwischenknoten und ein zweites Mal mittels Dijkstra von jedem Startknoten. Beide Verfahren liefern dieselben rationalen Schranken.

Für das zeitlich feste euklidische Zentrum C schreibe cᵢ=(tᵢ−1/2)/8. Das Modell verlangt für eine Innenmarke ‖Pᵢ−C‖ < R−cᵢ, für eine Aussenmarke > R−cᵢ und für alle geprüften Oberflächenradien Positivität. Innen sind die 19 positiven Gewichte. Die alten Nullmarken 15, 17 und 20 werden in dieser Kontrolle als aussen geführt. Für die Hauptaussagen wird kein physischer Messwert für die leere Sonde 22 eingesetzt.

## 2. Eine Radiusuntergrenze ohne Ortskoordinaten

Die Innenmarken 10 und 21 sind unvergleichbar. Daher gilt 2R > t₁₀−t₂₁+c₁₀+c₂₁. Dies liefert zuerst R>0,71353 für schwer und R>0,70989 für leicht.

Für die schärfere Grenze dienen die Innenmarken 1 und 18, die dazwischen liegende Aussenmarke 15 und die Uhr von 17. Aus 1∥17 und 17≺18 folgt

    d₁,₁₈ ≥ t₁₇−t₁−D₁₇,₁₈ = d.

Setze A=fP₁+(1−f)P₁₈, g=1−f und V=fg d². Die exakt gewählten Gewichte sind f=9/20 für schwer und f=23/50 für leicht. Die euklidische Quadratsummenidentität, angewandt einmal auf P₁₅ und einmal auf C, gibt

    ‖P₁₅−A‖² ≤ fD₁,₁₅² + gD₁₅,₁₈² − V = h²,
    ‖A−C‖² ≤ f(R−c₁)² + g(R−c₁₈)² − V.

Da 15 aussen liegt, gilt ‖A−C‖ > R−c₁₅−h. Mit z=c₁₅+h sichert bereits die erste Radiusuntergrenze R>z. Quadrieren und Kürzen von R² liefert

    R > (z² − f c₁² − g c₁₈² + V) / [2(z−f c₁−g c₁₈)].

Das Programm schliesst h nach oben ein und prüft den positiven Nenner und Zähler über die vollständigen Uhrenintervalle. Die erhaltenen Grenzen stehen im Ergebnisregister. Die zwei festen Gewichte wurden explorativ auf Aussagekraft geprüft. Eine optimale Untergrenze wird nicht beansprucht.

## 3. Welche Schwerpunkte ausgeschlossen sind

Sei S der nach den positiven Ereignisgewichten w gebildete Schwerpunkt. Dann gilt

    ‖P₁₅−S‖ ≤ Σᵢ wᵢ D₁₅,ᵢ / Σᵢ wᵢ = B,
    R < B + c₁₅ + ‖S−C‖.

Bei C=S widersprechen sich die Ober- und Untergrenzen. Getrennte Kontrollen mit den elf freien positiven Gewichten und den acht Randgewichten führen ebenfalls zum Widerspruch. Der Schwerpunkt an Ereignissen verschiedener Uhrzeiten ist ein algebraischer Kandidat. Ein räumlicher Schwerpunkt auf einer einzigen Uhrfläche erfordert eine andere Definition.

Der Strom der archivierten Uhrgleichung ist Jᵢⱼ=kᵢⱼ wⱼ(Yⱼ−Yᵢ) in den rohen Uhren. Auf einem Schnitt u werden die tatsächlich kreuzenden Wirkungskanten ausgewählt. Für eine geradlinige Verbindung liegt der Schnitt bei P=(1−f)Pᵢ+fPⱼ mit f=(u−tᵢ)/(tⱼ−tᵢ). Für die Referenzmarke b=17 gilt

    d(b,P) ≤ min{ D_bi + u−tᵢ, D_bj + tⱼ−u, (1−f)D_bi + f D_bj }.

Ein nichtnegativ gewichtetes Mittel dieser Schranken begrenzt den Abstand des jeweiligen Schnittschwerpunkts zu 17. Geprüft werden J⁺, (−J)⁺ und |J| als drei getrennte Vorschriften. Die frühen Uhrflächen zerfallen in drei Phasen mit den Wechseln bei 22 und 21. Jede Phase wird in 16 geschlossene Zellen unterteilt. An einem Wechsel sind beide einseitigen Werte eingeschlossen. Die Schranke gilt auch für konvexe Mischungen der einseitigen Schwerpunkte. Interpoliert wird entlang der Wirkungskanten des Modells, die auch Ereignisse jenseits der direkten Hasse-Nachbarn verbinden.

Bei 22 sind alle eingehenden J null. Von den fünf ausgehenden sind zwei positiv, drei negativ. Die freie Uhrgleichung erzwingt die signierte Bilanz null. Der positive Teil wächst beim Überqueren von 22 dennoch um mehr als 0,33086 für schwer und 0,02043 für leicht. Der Betragssprung ist genau doppelt so gross. Eine nichtnegative Umgewichtung mit weiterhin verschwindendem Eingang und strikt positivem Ausgang an diesem Ort kann die lokale Erhaltung nicht erfüllen.

Für die zehn archivierten Ortsrealisierungen wird auch der signierte Schwerpunkt bei Uhr 1/2 bestimmt. In jedem Fall liegt die Innenmarke 10 weiter davon entfernt als die Aussenmarke 15, obwohl ihr erlaubter Innenradius kleiner ist. In der schweren Realisierung mit konstantem Sondenbit ist in der ersten Phase sogar das Quadrat des Tempos dieses signierten Schwerpunkts grösser als 1,00032. Das bedeutet keine Überlichtgeschwindigkeit eines Teilchens. Der signierte Quotient ist kein positiver Teilchenmittelwert.

Eine zusätzliche Prüfung gilt für die konvexe Hülle sämtlicher 23 archivierten Orte. Zu zwei Innenmarken a,d und einer Aussenmarke b setzt sie v=fPₐ+(1−f)P_d−P_b und Bᵢ=‖Pᵢ‖²−cᵢ². Die Seitenbedingungen verlangen

    2 C·v > fBₐ+(1−f)B_d−B_b + 2R[fcₐ+(1−f)c_d−c_b].

Die Klammer ist in jedem Zeugen positiv. Das Maximum von 2P·v über der konvexen Hülle liegt an einem der 23 Orte. Die geprüfte Differenz zur rechten Seite gibt selbst nach Division durch eine Obergrenze von 2‖v‖ einen Abstand von mehr als 1,58 Modelleinheiten zur Hülle. Diese zusätzliche Aussage verwendet die zehn vorgegebenen Einbettungen. Der Ausschluss des 19er-Schwerpunkts in allen kompatiblen Einbettungen folgt bereits aus dem Wegbeweis.

## 4. Warum eine gegenüberliegende Sonde neue Anfangsdaten bräuchte

Für zwei Aussenmarken a,b mit Abstand zum Zentrum ρₐ,ρ_b und Winkel θ gilt

    sin²(θ/2) ≤ Dₐb² / [4(R−cₐ)(R−c_b)].

Die rechte Seite für 15 und 17 heisse q, berechnet mit der jeweiligen Radiusuntergrenze. Liegt eine neue äussere Marke X genau gegenüber 17, bildet sie zu 15 den Ergänzungswinkel. Daher

    d₁₅,X ≥ (ρ₁₅+ρ_X) cos(θ₁₅,₁₇/2)
           ≥ [2R−c₁₅−(u−1/2)/8] √(1−q).

Der erste Schritt folgt durch Quadrieren aus dem Kosinussatz und 4ρ₁₅ρ_X ≤ (ρ₁₅+ρ_X)². Der archivierte Knoten 0 liegt in der Vergangenheit jedes anderen alten Ereignisses. Soll irgendein altes Ereignis zur neuen Sonde senden können, so muss auch 0≺X gelten. Dies verlangt d₁₅,X ≤ D₁₅,₀+u−t₀. Im frühen Fenster ist die nötige Untergrenze grösser als 2,494 für schwer bzw. 2,502 für leicht. Die zulässige Obergrenze bleibt in beiden Fällen unter 2,136. Auflösen derselben Ungleichung nach der Uhr u gibt die notwendigen Zeitgrenzen im Bericht. Eine Ausdehnung bis zu diesen Zeiten allein garantiert keinen antipodalen Kontakt.

Auch eine weniger genaue Gegenrichtung ist eingeschränkt. Für eine im Fenster erreichbare Aussenmarke begrenzt D₁₅,₀+u−t₀ zunächst den Halbwinkel zu 15 durch eine zweite Schranke q₂ für sin². Die Dreiecksungleichung der Richtungswinkel liefert für den Halbwinkel zu 17 die Kosinusuntergrenze √[(1−q)(1−q₂)]−√(qq₂)>3/8. Das entspricht einem Winkel unter 136°. Für 22 ist eine solche Winkelaussage nur unter der zusätzlichen Annahme eines tatsächlichen Aussenbits eingetragen.

## 5. Radar mit zwei Echozeiten pro Lichtpuls

Die Station und das Zentrum ruhen relativ zueinander. Die Signalgeschwindigkeit ist eins. Für einen Puls mit Sendeuhr s, Strahlrichtung n und Stationsort als Ursprung schreibe C für den Vektor zum Zentrum, d=‖C‖ und A=R−v(s−1/2) für den Kugelradius zur Sendung. Die unbekannten Schnittzeiten mit der Kugel sind s+ℓ. Für ein instantanes Rücksignal vom Schnittort zur Station ist die Empfangsuhr T=s+2ℓ. Die Gleichung für den Schnitt lautet

    (1−v²)ℓ² − 2(n·C−vA)ℓ + d²−A² = 0.

Daraus folgt für die nahe und die ferne positive Wurzel das richtungsunabhängige Produkt p(s)=ℓ₋ℓ₊=(d²−A²)/(1−v²). Die stationäre Entfernung d muss zwischen den Pulsen dieselbe sein. Die Richtungen können verschieden und bei der Inversion unbekannt sein. Ein Durchgang durch die nahe Seite und prompt zurückgesandte, unterscheidbare Signale beider Schnittorte sind vorausgesetzt. Eine ausschliesslich spiegelnde Hülle gewährleistet dies bei schrägem Einfall nicht.

**Bekannte konstante Schrumpfrate.** Mit zwei Pulsen im Abstand h gilt

    A₀ = [(1−v²)(p₁−p₀) + v²h²]/(2vh),
    R = A₀ + v(s₀−1/2).

Bei nur einem Puls lassen sich andere Zentren konstruieren. Für einen alternativen Senderadius A' müssten d'²=A'²+(1−v²)p und n·C'=(1−v²)(ℓ₋+ℓ₊)/2+vA' gelten. Der Prüfer bestätigt für den doppelten Radius bei s₀=1/2 in allen sechs Fällen d'²−(n·C')²>0. Damit existiert ein räumlicher Vektor mit der nötigen Projektion und Länge.

**Unbekannte konstante Schrumpfrate.** Drei gleichabständige Sendungen bestimmen über die zweite Differenz

    k = (2p₁−p₀−p₂)/(2h²) = v²/(1−v²),
    v = √[k/(1+k)].

Die Rechnung prüft k>0 über das gesamte Messfehlerintervall. Die Zeitformel mit dem so bestimmten v ergibt R. Der vierte Puls liefert eine eigene Prüfung der quadratischen Abhängigkeit von s. Die Sollgleichung p₃=3p₂−3p₁+p₀ wird vor Verwendung des vierten Produkts gebildet. Im Störtest wird nur der vierte nahe Rücklauf verschoben. Die aus drei Pulsen bestimmten Parameter bleiben dadurch dieselben.

Die Simulation erzeugt die Kontakte aus der Kugelgleichung und prüft sie nochmals unmittelbar durch Einsetzen der 3D-Strahlorte. Die Auswertungsfunktionen erhalten ausschliesslich Zeitintervalle und beim Zwei-Puls-Versuch die festgelegte Schrumpfrate. Die numerischen Fehlerschranken stammen aus vollständiger rationaler Intervallfortpflanzung für alle Kombinationen von Fehlern bis ±0,001 je Empfangsuhr. Sendeuhren, Signalgeschwindigkeit und die Linearität der Kugelbewegung sind in diesem Versuch exakt. Die Konstruktion liefert ein geometrisches Messprinzip in normierten Einheiten, das künftig unabhängig bereitgestellte Laufzeiten braucht.

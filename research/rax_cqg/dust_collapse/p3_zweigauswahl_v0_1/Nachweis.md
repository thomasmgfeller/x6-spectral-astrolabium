# Mathematischer Nachweis · CST-DUST 2.4.3

## 1. Welche Wirkung verglichen wird

Betrachtet werden die endlichen N25- und N26-Ordnungen mit modifiziertem Paarkern. Es gilt c(22,21) = 1 + λ, c(22,7) = −81/8. Alle übrigen Kanten einschliesslich der vier kleinen Geräteänderungen stammen aus dem Eingabenregister. Die 18 gehaltenen Werte umfassen die Uhren und Gewichte 0 bis 3 und 7 bis 10 sowie die Enduhr und das Endgewicht. Fest auf null stehen die Gewichte 15, 17, 20 und 22. Im Archivvergleich werden je Paar die gleichen Randmitten benutzt.

Mit der Skala der Vorgängerstudie gilt

    Q = −38 S = Σ_j w_j D_j
    D_j = 19 + Σ_(i≺j) c_ij (y_j−y_i)².

S meint hier ausschliesslich die Wirkung. Das frühere Symbol für die Seitenbilanz ist davon unabhängig. Die Wirkung wird einschliesslich des gesamten frühen, späten und terminalen Randes berechnet. Sie beschreibt den modifizierten Staubanteil bei fester Ordnung. Ein zusätzlicher, nur von Ordnung und gehaltenen Daten abhängiger Summand würde sich in jedem gleich berandeten Paar aufheben. Andere Randdynamiken sind nicht erfasst.

Die freien Gewichte erzwingen D_j=0. Die Uhrgradienten von Q sind das −2-Fache der ausgehenden minus eingehenden Bilanz. Damit bleiben im stationären Wert nur die neun gehaltenen Gewichtsspalten übrig. paare.py prüft den Überlapp von Voll- und Randauswertung. Eine zweite Identität folgt aus dem kubischen Polynom q(t)=Q(A+t(B−A)). Da die Endpunkte bei gleichem Rand stationär sind, gilt q′(0)=q′(1)=0 und somit

    Q(B)−Q(A) = −½ Σ_(i≺j) c_ij Δw_j (Δy_j−Δy_i)².

Bei allen 224 Archivpaaren und 48 Transferpaaren liegt A im Fenster, B darüber. Es gilt Q(B)>Q(A), folglich S(B)<S(A). Die vier Unterschiede der frühen Randableitungen p_i=(∂Q/∂y_i)/38 haben die Vorzeichen (+,−,+,−). Dies liefert eine mathematische Unterscheidung bei gleichem frühem Koordinatensatz. Ein physikalisch geeichter Anfangsimpuls wurde damit nicht konstruiert.

## 2. Die eingeschränkte Zweitvariation

Im freien Sektor gibt es 16 bzw. 17 Uhren und 12 bzw. 13 Gewichte. Die stationären Lösungen liegen strikt im Innern aller geprüften Ordnungs-, Positivitäts- und Geräteungleichungen. Die vier fest verschwindenden Gewichte werden nicht variiert. H ist die Hesse-Matrix von Q/2 nach den 28 bzw. 30 freien Koordinaten. Sie hat Blöcke K, Bᵀ, B, 0 mit B gleich der halben Ableitung der freien Dichtebedingungen nach den freien Uhren. Der Ortsblock K enthält für jede Kante den Beitrag c_ij w_j (e_j−e_i)(e_j−e_i)ᵀ. In dieser Formel haben festgehaltene Uhren keinen freien Basisvektor.

Die Intervallrechnung auf dem nach aussen gerundeten Gitter 10⁻⁸⁰ führt simultane Zeilen- und Spaltenvertauschungen mit anschliessender symmetrischer Elimination durch. Kein Pivotintervall enthält null. Daher ist H regulär und B hat vollen Zeilenrang m. Bei Wahl einer Basis des Kerns von B plus eines Rechtsinversen von B bilden die m verbleibenden Querkoordinaten und die m Gewichtsschwankungen m hyperbolische Paare. Durch quadratische Ergänzung fallen ihre Kopplungen mit dem Kern weg. Die Trägheit auf dem vierdimensionalen Tangentialraum der Dichtebedingungen ist die Trägheit von H abzüglich (m,m,0). Hier ist K die relevante Lagrange-Hesse-Matrix, da die freien Gewichte die Dichtebedingungen multiplizieren.

| Punkt | Q auf der Tangente (+,−,0) | S auf der Tangente (+,−,0) | dy21/dλ |
|---|---|---|---|
| A im Archiv und Transfer | (3,1,0) | (1,3,0) | positiv |
| B im Archiv und Transfer | (2,2,0) | (2,2,0) | negativ |
| Obere Fenstergrenze | (3,1,0) | (1,3,0) | positiv |

Die Vorzeichen für S folgen durch Multiplikation mit einer negativen Konstanten. Es liegt kein lokales Minimum der eingeschränkten Wirkung vor. Über zeitliche Stabilität oder eine quantenmechanische Auswahlwahrscheinlichkeit folgt daraus nichts. Die Steigung folgt durch Lösung von H u = −∂λ∇(Q/2) bei festen Randdaten. Die rechte Seite ist nur an den beiden Uhren 21,22 und am Gewicht 21 belegt.

Als Kontrolle gewinnt gegenprobe.py eine Basis von ker B durch ganzzahlige Schnitte der linearen Dichtezeilen. Die direkte 4×4-Form aus den Kanten wird per Kongruenz diagonalisiert. Diese Rechnung betrifft die rationalen Zentren. Die Übertragung auf die exakten Wurzeln liefert die reguläre Intervallrechnung. Kontrolliert werden 448 Archivlösungen, 96 Transferlösungen, 64 Belastungslösungen und 64 lokale Gegenbeispiele.

## 3. Stetige Fortsetzung bei veränderlicher Kopplung

Für jedes der 32 Randtupel wird y19 als Parameter benutzt und λ als weitere Unbekannte behandelt. Es werden so viele Gleichungen wie Unbekannte gelöst. Die geprüfte Kurve reicht jeweils von der früheren bis zur späteren Lösung bei λ=50 und schliesst alle 448 zu Paaren gehörenden Rasterlösungen ein. Der Parameter λ darf unterwegs Werte ausserhalb des ursprünglichen Rasters annehmen. Das gilt insbesondere bei den schweren Präparationen. Die Fortsetzung ist keine Entwicklung in physikalischer Zeit.

In jedem Abschnitt ist y19 affin in t aus [−1,1]. Ein Polynom P vom Grad höchstens zehn liefert die anderen Koordinaten. Der Löser erzeugt nur Vorschläge. Für den Nachweis werden die Koeffizienten auf dem Gitter 10⁻⁴⁸ gespeichert und ganzzahlig verarbeitet. Der angepasste Gleichungsvektor F hat Grad höchstens drei. Mit einer festen Näherung M an die inverse partielle Jacobi-Matrix J und komponentenweisen Radien r prüft das Programm

    |M F(P(t))| + sup_{|u|≤r} |I−M J(P(t)+u)| r < r.

Beträge und Ungleichungen sind komponentenweise zu lesen. Die Polynome werden nach Potenzen von t gesammelt. Die Summe der Koeffizientenbeträge ist für |t|≤1 eine obere Schranke. Bei einem Produkt zweier Koordinaten in J wird die zusätzliche Unsicherheit mit ‖P_i‖₁r_j+‖P_j‖₁r_i+r_i r_j eingeschlossen. Die y19-Komponente und der konstante Platz erhalten Radius null und sind aus dem Unbekanntenvektor entfernt. Die strikte Ungleichung sichert in der mit r gewichteten Maximumsnorm sowohl Selbstabbildung als auch Kontraktion. Die Lösung ist eindeutig in dieser Röhre und lokal glatt. Die Zulässigkeitsbedingungen werden auf dem ganzen Abschnitt geprüft.

Für jeden Übergang wird die Kontraktion in einer vergrösserten Box geprüft, die am gemeinsamen Parameter beide Endboxen umfasst. Damit bezeichnen die Endlösungen dieselbe Wurzel. Für ein bekanntes Wurzelintervall wird zusätzlich die Parameterunsicherheit mittels der Summe der Beträge der abgeleiteten Polynomkoeffizienten erfasst. Die Einschliessung der gesamten bekannten Box am jeweiligen Parameter verbindet den früheren Nachweis mit der neuen Kurve. Es gibt 768 Abschnitte, 736 Übergänge und 608 eingebettete Wurzelbelege. Letztere bestehen aus 448 Rasterwurzeln, 32 Fensterschnitten, 32 Falten, 64 Belastungslösungen und 32 Ankern. Die grösste Verhältniszahl im Kontraktionstest ist kleiner als 0,999970. Es werden exakte rationale Ungleichungen geprüft.

Damit sind die beobachteten Lösungen paarweise bei veränderlicher Kopplung verbunden. Es wird weder die Vollständigkeit aller stationären Lösungen noch die Abwesenheit weiterer Falten oder Fensterdurchgänge behauptet. Die 32 zusätzlichen alten Einzellösungen bei λ=25 und die offenen Fälle des früheren Rasters gehören nicht zum Paarvergleich.

## 4. Fenster und Falten

Die normierte Zeit lautet T_i=(y_i−y3)/(y7−y3). Die historische Auswahl fordert T21 im geschlossenen Intervall [15/32,17/32], T19 darunter, die zusätzlichen Empfänger darüber und keinen unvergleichbaren Ort im Fenster. Das volle Kriterium wird separat geprüft. Der obere Grenzpunkt hat dλ/dy21>0 und reguläre Hesse-Matrix. Folglich gibt es bei gleichem Rand lokal Lösungen auf beiden Seiten der Fensterkante mit derselben Trägheit. Am separat nachgewiesenen strikten lokalen Maximum von λ entlang y19 liegt T21 bereits über 17/32. Die Faltenrechnung benutzt F=0, F_x v=0, v19=1, eine invertierbare Matrix nach Parameterwechsel und strikt negative zweite Ableitung. Die Vorstudie liefert 16 leichte Fälle. schwer.py ergänzt 16 schwere mit denselben Gleichungen. Der anschliessende Vergleich der beiden Kopplungen gilt je Randtupel.

Die Belastungsprobe setzt λ auf den auf acht Dezimalstellen gerundeten Mittelwert der beiden ausgewiesenen Kopplungen. Pro Tupel sind zwei verschiedene zulässige Lösungen oberhalb des Fensters nachgewiesen. Die Reihenfolge von Q, die Trägheiten und die Steigungsvorzeichen bleiben wie im ursprünglichen Paar. Eine Regel, die immer eine der beiden Lösungen als im Fenster liegend auswählt, scheitert hier. Weitere Wurzeln sind möglich.

## 5. Ein Gegenbeispiel für jede lokale Fensterregel aus acht Uhren

Der präzise Eingang ist das geordnete Hauptideal von 21, die Kopplung und die Uhrwerte bei 2,15,16,17,19,20,21,22. Zu diesem Hauptideal gehören ausserdem 0 und 1. Die Referenzorte 3 und 7 gehören nicht dazu. Die Aussage erlaubt Änderungen von y3 und w7 bis w10. Eine Aussage über identische vollständige Randdaten ist damit nicht verbunden.

Am exakten Fensterschnitt halten wir alle zehn Uhren des Hauptideals und λ fest. D16, D19 und D21 hängen ausschliesslich von festgehaltenen Uhren und Kopplungen ab. Diese drei Zeilen bleiben exakt erfüllt. Für die verbleibenden Gleichungen werden die sieben freien lokalen Uhren aus der Variablenliste entfernt und die vier Gewichte 7 bis 10 hinzugefügt. Der so entstandene quadratische Jacobi-Block hat die Grösse 25 bzw. 27. Intervall-Elimination sichert seinen vollen Rang in allen 32 Fällen. Der Satz über implizite Funktionen erlaubt daher, y3 geringfügig in beide Richtungen zu verändern. Bei festem y21 und y7 gilt ∂T21/∂y3=(y21−y7)/(y7−y3)²<0. Die übrigen Bedingungen sind strikt. Schon lokal gibt es bei identischen Eingaben zwei entgegengesetzte Fensterentscheidungen.

Zusätzlich werden endliche Verschiebungen belegt. Die auf acht Dezimalstellen gerundete Grenzkopplung liefert je eine neu zertifizierte Ankerwurzel mit Radius 10⁻⁴². Für die beiden Varianten wird exakt dieselbe unbekannte lokale Uhrbelegung dieser Wurzel verwendet. Bei y3±2⁻¹² und festem y7=2 dürfen w7 bis w10 und die übrigen freien Unbekannten neu gelöst werden. Eine uniforme Kontraktion mit Radius 10⁻²¹ für die übrigen Variablen schliesst die gesamte Unsicherheit der gemeinsamen Uhren ein. Die drei entfernten Zeilen gelten an der tatsächlichen gemeinsamen Ankerbelegung. Überlappende Rundungsintervalle allein wären dafür unzureichend.

Eine zweite Prüfung bildet die Gleichungen direkt aus dem archivierten Kantenregister, berechnet den Jacobian durch exakte zentrale Differenzen des quadratischen Systems und verwendet einen eigenen Vorkonditionierer. Alle 64 Varianten erfüllen die Kontraktion und die Zulässigkeit. Die Kopplung, die Ordnung und alle Uhren in der lokalen Vergangenheit sind jeweils exakt gleich. Die Fensterentscheidungen sind verschieden. Die Vorzeichenregel für die Seitenbilanz der Vorstudie wird hierdurch nicht widerlegt.

## 6. Grenzen des Transfers

Die 48 Fälle aus dem vorab festgehaltenen Produkt verändern W, y2 und y3 und benutzen λ=65 oder 95. Beide Startwerte stammen aus dem bekannten Archiv. Die Auswertung wählt anhand von Trägheit, Steigung, Wirkung und frühen Ableitungen, bevor die Referenzfenster verglichen werden. Ein zweiter Gleichungsprüfer verifiziert die 2 784 freien Gleichungen und die lokalen Kontraktionen. Die Fälle sind kontrollierte Varianten desselben Modells. Weder ein unabhängiges Experiment noch ein blinder Test einer neu erzeugten Zeitreferenz liegt vor. Die analytischen und numerischen Aussagen gelten allein für die angegebenen Systeme und Parameter.

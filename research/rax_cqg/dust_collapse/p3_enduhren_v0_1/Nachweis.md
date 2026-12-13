# Etappe 2.4.5 · Warum zwei Zeitmarken für den späteren Vergleich genügen

Stand 12. Dezember 2026. Alle Aussagen gelten für das endliche modifizierte Modell aus 2.4.4. Die Untersuchung trennt den ursprünglichen Prüfplan vom anschliessend gewählten Fortsetzungsversuch. Zeiten sind in Modell­einheiten angegeben. Die Benennung der Ereignisse folgt dem veröffentlichten Archiv.

## 1. Referenz und Beobachter

Sei T=N−1 und E die strikte Ordnung. Der Wert am Ereignis 21 ist an den Grenzen

    L = (17 y3 + 15 y7)/32          B = (15 y3 + 17 y7)/32

zu prüfen. Das Teilurteil ist die Konjunktion von y21≥L, y21≤B und y19<L. Das Vollurteil verlangt zusätzlich alle zu 21 unvergleichbaren Ereignisse ausserhalb des geschlossenen Intervalls und yj>B für 23≤j<T. Die Referenz benutzt immer y7. Alle geprüften Referenzboxen entscheiden die relevanten Ungleichungen strikt. Eine Meldung mit Überlappung bleibt offen, ausser eine andere Teilbedingung liefert ein sicheres Veto.

Bei Ersatz von y7 durch yT verschieben sich L und B um 15Δ/32 und 17Δ/32 mit Δ=yT−y7. Für einen reinen Anzeigefehler an T ist Δ hier der wirksame Versatz der Anzeige in Modellzeit. Bei neu gelösten Feldern ist die wahre Änderung des oberen Abstands dagegen

    Änderung von (B−y21) = (17/32) Änderung von y7 − Änderung von y21.

Die Uhr 3 bleibt beim Vergleich mit der jeweiligen Ausgangslösung fest. Die bei der reinen Anzeigeverschiebung geschätzte Umkehrschwelle der 64 Paarvarianten liegt im Minimum bei ungefähr 0,0002154182. Sie ist keine allgemeine Zulässigkeitsgrenze. Bei den 32 Ankern sind die Reserven wesentlich kleiner.

**Konkretes Gegenbeispiel.** N25_heavy_20, minus, T12+. Die echte obere Reserve beträgt rund −0,000114718413. Durch die Ersetzung kommen 17/131072 ≈ 0,000129699707 hinzu. Das Vorzeichen kippt. Die naive Kontrolle meldet innen, der abgesicherte Leser enthält sich, der Zwei-Marken-Vergleich meldet aussen. Die Bewegung von y21 selbst beträgt etwa +0,000000277495. Die Änderung des stationären Zustands ist kein Nachweis einer Informationsübertragung aus der Zukunft.

## 2. Abgleich ohne Gleichsetzung der Enduhren

Unterstellt werden zwei Instrumente A und B mit möglicherweise verschiedenen positiven Raten g und Nullpunkten o. Jedes protokolliert für eine Marke i einen vom Ursprungsereignis übertragenen Zeitstempel

    z(i) = g (yi−y0) + o + ε(i),        |ε(i)| ≤ 2.

Die Geräteparameter werden separat erzeugt. Dies simuliert getrennte affine Auslesegeräte am selben Zeitfeld. Es setzt die Existenz gemeinsamer physischer Ereignismarken und deren fehlerbegrenzte Übertragung voraus. Die Regulierung beträgt bis zu 1/4 Schritt Restfehler plus höchstens 1/2 Schritt Rundung und einen Jitterschritt. Eingerechnet wird auch die Feldbox. Die Prüfmarke 2 kontrolliert einen frühen Zeitpunkt. Sie schliesst spätere Drift nicht aus.

**Lemma.** Liegen zwei identifizierte Zeitmarken r und s beiden Berichten vor und gilt ys>yr, lassen sich alle affinen Fenstervergleiche extern unabhängig von den zwei Nullpunkten und Raten durchführen.

Im fehlerfreien Fall gilt in jedem Bericht

    (z(i)−z(r))/(z(s)−z(r)) = (yi−yr)/(ys−yr).

Die rechte Seite hat in beiden Berichten dasselbe Bezugssystem. Die Schwellen sind affine Kombinationen mit Koeffizientensumme eins. Die gemeinsame Transformation erhält die Ordnung und diese Kombinationen. Für den Fehlerfall seien u=z(i)−z(r) und v=z(s)−z(r) mit v>4. Die vier Quotienten (u±4)/(v±4) begrenzen den wahren Wert. Der Nenner bleibt positiv. Das Minimum und Maximum über dieses Rechteck liegen an seinen Ecken. Die beiden Bezugsmarken haben genau die Werte 0 und 1. Die Intervallrechnung lässt Abhängigkeiten zugunsten einer konservativen Einschliessung weg.

Für r=3 und s=19 ist y19>y3 auf allen ausgewerteten Boxen geprüft. Ereignis 3 und Ereignis 19 müssen dazu nicht zueinander geordnet sein. Abschnitt 3 zeigt die Übermittlungswege. Bericht A liefert den Wert von 7, B die Werte von 21 und den Nachläufern. Im neuen Bezug sind L und B gleich 15/32 und 17/32 des normierten Werts von 7. Die normierte Anzeige von 19 ist eins. Die Fensterentscheidung benötigt yT überhaupt nicht. Der Leser benutzt die Endanzeige von T zur Diagnose des Versatzes. Die separate Vergleichsrechnung mit r=0,s=1 schätzt zusätzlich das Intervall für Δ in Modellzeit. Das Protokoll fordert auch für den Abgleich über 3 und 19 einen gültigen Gerätecheck über 0,1,2. Die algebraische Identität allein liefert diesen Check nicht.

Als konservative Kontrolle wird in der normierten 0/1-Skala am Endort das Intervall für T beidseits um 2⁻¹² verbreitert. Die dazu nötige Schranke ist in diesem Versuch per Konstruktion erfüllt. Ohne vorab gesicherte Schranke liefert der betreffende Leser kein Urteil über y7. Die naive Kontrolle setzt die Breite dieser zusätzlichen Unsicherheit auf null.

## 3. Kausale Verfügbarkeit und Herkunft

In N25 und N26 gehen die positiven unmittelbaren Wege von 3 über 4,11,12,14 nach 7 und über 4,23 nach T. Von 19 gibt es den direkten Weg nach 7 und den Weg über 21,23 nach T. Die Vorbereitung läuft von 0 über 1 und 2 nach 3. Der Zusatzbericht an 7 prüft die zu 21 unvergleichbaren Ereignisse 4,5,6,11,12,13,14,18. Die übrigen werden durch die Lage von 3 und 7 sowie die Ordnung 7 vor 8,9,10 erfasst. Der Bericht an T enthält die Nachläufer vor T. Alle gewählten Kanten werden auf Unmittelbarkeit, zulässige Gewichte und Zeitabstände geprüft. In der Hauptreihe liegen die Abstände auf den späten Wegen über 0,17603 gegenüber der angenommenen Weitergabezeit von höchstens 2⁻¹⁰ je Link. Das sind rechnerische Reserven.

Für die frühe Meldung an 21 wird separat ein Plan mit Unsicherheit ±2⁻¹⁸ wie in 2.4.4 angenommen. Die Planinformation an 2 gelangt nur über ein Ereignis mit Gewicht null zu 21. Hier läuft der Weg über 15,16,19. Kein rein positiver unmittelbarer Weg verbindet 2 mit 21. Der frühe Versuch hat deshalb eine zusätzliche Speichervoraussetzung. Die Ereignisse 7 und 21 haben keinen gemeinsamen Nachfolger. Der Vergleich beider Berichte findet ausserhalb der Ordnung statt. Es gibt weder einen gemeinsamen Empfänger im Modell noch eine Rückmeldung an 21.

Die Versuchskennungen stehen vor den Lösungsläufen fest. Im Simulationsprotokoll werden sie entlang geprüfter Wege als unverändert angenommen. Die Übereinstimmung von Kennungen schützt gegen die getesteten Verwechslungen mit erhaltener Kennung. Werden falsche Daten mit der erwarteten Kennung versehen, kann die Prüfung versagen. Das nachträgliche Historienregister bindet Eingabe, Lösungsbox und Berichtspaar. Es ersetzt weder einen physisch erhaltenen Materialmarker noch eine unabhängige Uhr.

## 4. Feldgleichungen und zwei Nachweise

Für das im Archiv definierte Kantenfeld c, mit c(22,21)=1+λ, lautet die stationäre Funktion

    Q/2 = ½ Σj wj [19 + Σ(i≺j) cij (yj−yi)²].

Uhren und Gewichte an 0,1,2,3,7,8,9,10,T sind gehalten. Zusätzlich sind die Gewichte an 15,17,20,22 null. In den 28 bzw. 30 freien Koordinaten X verschwinden die Ableitungen. Ein Vorzeichenwechsel ganzer Uhrzeilen und die Multiplikation der Dichtezeilen mit zwei verändern die Nullstellen nicht. Jede neue Rechnung startet bei der entsprechenden Archivlösung. Die Varianten plus und minus haben vier unsichere gehaltene Randgewichte w7 bis w10. Deren Radius 10⁻²¹ bleibt erhalten. Geänderte Uhren werden als neue Dirichlet-Daten behandelt. Alle anderen Randdaten und die jeweilige Kopplung bleiben fest.

Zuerst berechnet der Archivlöser über Dezimalarithmetik Kandidaten. Die rationale Prüfung für die Randmitten benutzt die polynomiale Jacobi-Matrix. Die zweite Rechnung in feld.py bildet F direkt aus den ursprünglichen Kanten. Zentrale Differenzen geben die exakte Jacobi-Matrix J der quadratischen Gleichungen. Eine gerundete Inverse M ist lediglich ein Vorschlag. Mit der Maximumsnorm und dem Radius r genügt

    η = sup_p ‖M F(x₀,p)‖
    l = sup_{x,p} ‖I−M J(x,p)‖
    η + l r < r.

Dann ist die Abbildung x ↦ x−M F(x,p) für jedes zugelassene Randtupel p eine strikte Kontraktion mit Bild im Inneren. M ist invertierbar, da MJ invertierbar ist. Die Lösung ist innerhalb der Box eindeutig. Die freie Lösung kann von p abhängen. Für eine Kante i→j trägt ein unsicheres Randgewicht mit Radius e zur Uhrzeile höchstens |c| e |yj−yi| am Zentrum und zur Zeilensumme der Ableitungen höchstens |c| e a bei. Dabei zählt a die freien Enduhren der Kante. Die Änderungen durch freie Variablen betragen höchstens 2|c| a r bei freiem Zielgewicht und 2|c| a² r in der Dichtezeile. feld.py skaliert diese Schranken mit ganzen Zahlen. Die eingeschlossenen Felder erfüllen die strikte Ordnung, alle Gewichtsbedingungen, die vier Geräteabstände und den zusätzlichen Abstand 15–18 unter acht. Kein globales Eindeutigkeitsresultat folgt daraus.

## 5. Was die 186 offenen Rechnungen bedeuten

Die nachträgliche Untersuchung erfasst alle 192 Kombinationen aus 32 Konfigurationen, drei grenznahen Zuständen und zwei positiven Verschiebungsrichtungen. Die Erhöhung α wirkt auf 7 allein oder gleichzeitig auf 7 und T. Die Richtung ist fest, α wird unbekannt. Als Laufparameter benutzen wir

    y19 = m + 0,030 t,       −1 ≤ t ≤ 1,

mit m gleich der auf das Gitter 10⁻⁴⁸ gerundeten Ausgangszeit von 19 plus 0,025. Damit übernehmen α und die übrigen freien Koordinaten die Rolle der Unbekannten. Ein Polynom P vom Grad höchstens zehn approximiert diese Grössen. Für jedes t wird eine Box mit Komponentenradien r um P(t) geprüft. Der gespeicherte Skalierungsfaktor ist 10⁴⁸.

**Einschliessung.** Für eine inverse Näherung M der Gleichungen G nach Spaltentausch und jede Komponente i prüft bogen245.py

    |(M G(P))i| + Σj sup |(I−M G′)ij| rj < ri.

Dabei werden die Polynome durch Summen der Absolutbeträge ihrer Koeffizienten beschränkt. Die Änderung der Ableitung abseits von P wird durch die Produktregel für jeden Term eingeschlossen. Für das normierte unbekannte Randgewicht mit Radius e liefert ein Monom c w y zusätzlich höchstens 16 |c| e für den Funktionswert und |c| e für die Zeilensumme der Ableitung. Alle betreffenden Uhrbeträge sind kleiner als 16, was aus der geprüften Koeffizientensumme unter 8, den Radien unter eins und der additiven Randzeit folgt. Die gewichtete Maximumsnorm ergibt eine strikte Kontraktion. Die Ausgangsbox liegt im Inneren. Alle Ordnungs-, Positivitäts- und Gerätebedingungen gelten über die ganze reelle Kurve. An beiden Enden ist α strikt negativ. Eine stetige stationäre Fortsetzung mit α≥0 vom Ausgangspunkt kann daher weder am seitlichen Rand noch über die Parameterenden entweichen. Andere, getrennte Lösungskomponenten bleiben möglich.

**Umkehrstelle.** Die Koeffizientenabschätzung gilt auch für komplexes t mit |t|≤1 und komplexe Korrekturen in der entsprechenden Polyscheibe, für jedes feste reelle Randtupel. Die Iteration startet mit P, ist holomorph und konvergiert gleichmässig. Damit ist die Lösung im Inneren holomorph. Sei q das Polynom für α und rα sein unskalierter Fehlerradius. Für |t|≤0,99 liefert die Cauchy-Abschätzung auf dem Kreis mit Radius 0,009

    α″(t) ≤ 2 q₂ + Σ_{i≥3} i(i−1)|qᵢ| + 2 rα / 0,009² < 0.

Die Randstreifen |t|≥0,99 haben negatives α, geprüft mit dem Randwert und der Ableitungsschranke von q. Im Inneren liegt ein positiver Wert. Es gibt daher auf jedem Bogen genau ein positives Maximum und für jede positive Höhe darunter genau zwei Schnittpunkte im geprüften Bereich. Der Höchstwert wird mit dem grössten der 257 Gitterwerte von q, ±rα und dem oberen linearen Interpolationsfehler sup|q″|/(8·128²) eingeschlossen.

Für 186 Bögen ist das Maximum kleiner als 0,000224509 und damit kleiner als 2⁻¹². Das erklärt die offenen Aufträge lokal. Die sechs übrigen Bögen gehören zu N26_light_20. Ihr Maximum ist grösser als 0,000274558. Beide Schnitte bei 2⁻¹² existieren. Die schon gefundene Wurzel liegt jeweils auf der linken Seite, geprüft durch eine erweiterte Eindeutigkeitsbox. Für 2⁻¹⁵ existieren alle 384 Schnitte. Die Schnittintervalle entstehen aus zwei strikten Vorzeichen mit Fehlerradius. Die Feldboxen folgen aus den Ableitungsschranken aller Koordinaten.

**Durchgehende Ausschlussschranke.** Nach der Auswertung dieser Schnitte haben wir den Bereich zusätzlich geprüft. Auf jedem Teilintervall mit Mittelpunkt m und Halblänge w gilt für ein Polynom p der Fehler w Σ i |pᵢ|. bereich.py teilt, bis entweder q samt Fehler und Radius unter 2⁻¹⁵ liegt oder

    32 P21 − 15 y3 − 17 (y7,alt + q) − Intervallfehler − 32 r21 − 17 rα > 32 · 0,0003.

Die Unterteilung endet auf allen 192 Bögen. Damit liegt y21 für jede erreichbare Erhöhung α≥2⁻¹⁵ auf diesen Bögen strikt über B. Das Urteil ist dort unabhängig davon, welche der zwei Lösungen unterhalb des Maximums gewählt wird. Für kleinere α, andere Randrichtungen, andere Konfigurationen oder getrennte Zweige ist keine solche Folgerung belegt. Die Zahl 0,0003 ist eine nachträglich gewählte sichere Untergrenze.

## 6. Aussagegrenze

Es wurden weder unabhängige materielle Uhren noch eine physische Übertragungsdynamik oder eine Auswahlregel für stationäre Zweige hergeleitet. Die 1 894 Messreihen sind abhängige Modelltests. Die 384 zusätzlichen Lösungen und die zwölf Nachprüfungen werden separat gezählt. Das Ergebnis betrifft das Zeitfenster. Es fehlen weiterhin unabhängige Masse, gleiche transportierte Materie und deren physische Fläche auf derselben Historie. P3 bleibt auf HOLD.

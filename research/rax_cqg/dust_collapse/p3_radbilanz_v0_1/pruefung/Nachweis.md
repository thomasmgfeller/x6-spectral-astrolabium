# X6 · Radbilanz und Zeigergrenze

## 1 · Was der Versuch entscheidet

Ein Abgriff belastet das Gerät und liefert zugleich Information. Die Studie trennt drei Fragen. Sind die vorhandenen Abgriffe auswertbar? Bleibt die einmal geeichte Anzeige innerhalb von ±2 % der Feldspanne? Kann der nächste Abgriff überhaupt noch ausgeführt werden? Ein Stopp vor dem Abgriff hat keinen gemessenen Zeitfehler. Ein Intervall, das die Toleranz nur schneidet, zählt als offen.

Das Ziel aus Plan.json war ein durchgehend bestandener Vergleich von 10 bis X₁₄ bei K = 1/128 und η = 1/32768. Die Verlängerung über X₁₇ hinaus und der zeigerbasierte Sperrtest entstanden erst nach Sichtung der kürzeren Reihen. Die 15 Grundfälle und die 12 Transferfälle aus #563 waren bekannt. Vor dem Test stand auch fest, dass eine schwächere Radkopplung in P und Z günstig wirkt. Die zwölf zusätzlichen Fälle wurden vor ihrer Rechnung festgelegt. W = 2051 wird mit κ ∈ {98, 114}, H/κ ∈ {61/16, 67/16} und U₇ ∈ {−1/40, 0, 1/80} kombiniert. Die Werte W und 1/80 erweitern den letzten Bereich. Das ist eine gezielte Modellstichprobe. Die internen Prüfsummen sind keine externe Präregistrierung.

Die freie Kontaktkette hat nach 10 je einen neuen direkten Nachfolger. Pro Kontakt liegt die Last unabhängig in [−10⁻⁶,10⁻⁶]. Der Endantrieb und die Zusatzträgheit bleiben null. Die anfängliche Energie beträgt 64, die Geschwindigkeitsprobe bei 8 hat β = 1/16. Winkel und Rad werden wie zuvor auf δ = 10⁻¹¹ gerundet. Jeder Leserwert trägt zusätzlich ±δ. Das Gerät wirkt auf seinen eigenen Zustand zurück. Der Feldlöser bekommt keine Ablesungen.

## 2 · Was sich aus sieben Radimpulsen bestimmen lässt

Die Nummern 0 bis 6 bezeichnen Abgriffe innerhalb eines Kontakts. Sei qⱼ = xⱼ/η die Radgeschwindigkeit nach Abgriff, xⱼ der gemessene Impuls, Zⱼ = qⱼ²/2 und λ = (1+η)². Die Energie unmittelbar vor dem Stoss ist λZⱼ. Dessen Verlust (λ−1)Zⱼ enthält Wärme und Anzeigeenergie. Für die drei Hübe bleiben zwischen Abgriffen die vom Kontakt vorgegebenen Energieunterschiede erhalten.

    Z₀ − λZ₁ = C/4               Z₁ − λZ₂ = 3C/4
    λZ₅ − Z₄ = 45C/64            λZ₆ − Z₅ = 15C/64
    M = 4[(1+λ)Z₃ − Z₂ − λZ₄]

C ist die Federenergie, M die quadrierte Norm des übertragenen Impulsvektors j einschliesslich der Gegenrotoren. Die drei Krümmungen des quadrierten Geschwindigkeitsprofils in der Konvention von #563 sind 2C, M und 15C/8. Die mittlere Gleichung folgt aus der Differenz der Energieänderungen beim Aufbau der Bank von P über P+j/2 bis P+j. Das unbekannte Skalarprodukt verschwindet dabei.

Der frühere Leser bildete drei separate zweite Differenzen. Hier muss dieselbe Federenergie alle vier äusseren Halbhübe erklären. Aus den vier Gleichungen ergeben sich vier Intervalle für C. Hinzu kommen zwei längere Differenzen, bei denen der jeweils mittlere Messfehler entfällt.

    C₀₂ = 4 (Z₀ − λ²Z₂)/(1+3λ)
    C₄₆ = 64 (λ²Z₆ − Z₄)/(45+15λ)

Für festes C müssen Z₀, λZ₁+C/4 und λ²Z₂+(1+3λ)C/4 einen gemeinsamen Punkt haben. Entsprechendes gilt für Z₄, λZ₅−45C/64 und λ²Z₆−(45+15λ)C/64. Bei Intervallen ist paarweiser Schnitt dafür notwendig und hinreichend. Folglich beschreibt der Schnitt aller sechs C-Intervalle exakt die Projektion der beiden äusseren Bilanzen, abgesehen von Rundung nach aussen. Der mittlere Hub und der übrige Modellzustand können die Menge weiter einschränken.

Bei 1/32768 liest der bisherige Algorithmus nur 3 der 60 archivierten Folgen ohne Abbruch. Seine 57 Ablehnungen betreffen die Radkrümmung. Der gemeinsame Schnitt bestätigt alle 765 vorhandenen Radfenster. 15 dieser 60 Folgen enden mechanisch vor X₈, 45 reichen bis X₁₂. Es werden keine fehlenden Abgriffe ergänzt. Die unveränderten Impulswerte erlauben damit eine bessere Kontrolle. Allein durch den Leser ändert sich keine mechanische Zeit.

## 3 · Sichere Hüllen für alle Lasten und Rundungen

Der Abstand eines beliebigen Wertes im Leserintervall vom erzeugenden Signal ist höchstens h = 3δ/2. Für die Radgeschwindigkeit ist der Fehler höchstens e = h/η. Wegen q ≤ √128 ist der Betrag des Energiefehlers durch μ = √128 e + e²/2 beschränkt. Für jeden einzelnen zulässigen Lastverlauf folgt aus den Endpunkten und dem mittleren Hub

    |ΔC| ≤ min{4(1+λ²)μ/(1+3λ), 64(1+λ²)μ/(45+15λ)}
    |ΔM| ≤ 8(1+λ)μ.

Die wahre Energie liegt in jedem der sechs Intervalle. Deshalb bleibt der Schnitt für modellkonforme Anzeigen nicht leer. Die Schranken werden um die Intervallwerte der wahren Grössen gelegt. Dadurch wird eine gemeinsame Laständerung beim Subtrahieren der Energien nicht doppelt gezählt. Die mechanischen Zustände dienen hier der Zertifizierung. Im Leser stehen nur die Anzeigen und die bekannten Gerätekonstanten.

Für die durchgehend zulässigen Kontakte bleibt bei 1/32768 die globale untere C-Schranke über 1,3928·10⁻⁵ und bei 1/65536 über 2,8069·10⁻⁶. Für den mittleren Hub gilt in beiden Reihen M > 0,0485. Der Mindestabstand zwischen den unteren Winkelzeiten und der oberen aktiven Zeit übersteigt 0,0499. Diese Zahlen enthalten Lastvariation und Ablesefehler. Für noch schwächere Abgriffe kann eine hinreichende Schranke offen bleiben.

Die innere Arithmetik verwendet auswärts gerundete Ganzzahlintervalle auf 10⁻⁷². Die C- und M-Fehlerradien erhalten zusätzlich 10⁻⁶⁰. Die gemessenen Geschwindigkeitsgrenzen sind bei den verwendeten Zweiernennern exakt darstellbar. Ihre Energiequadrate und Produkte mit λ² benötigen weniger als 72 Nachkommastellen. Bei den beiden Endpunktformeln bleiben für die auswärts gerundete Division, deren Zähler im Betrag unter 10⁴ liegen, weniger als 10⁻⁶⁷ zusätzlicher Fehler. Die Intervallpaare der Reihen und der Fortsetzung werden auf 10⁻²⁴ nach aussen gerundet. Anker.json im Datenordner sowie Hmax und Cmin_Anker in Bilanz.json verwenden 10⁻⁷². Lokale_Grenze.json enthält ganze Signalwerte und rationale Zeichenketten. Die kubische Feldisolation der frühen Kontakte behält ihre eigene Skala aus #563.

## 4 · Dauer, Eichung und Vergleich

Für einen halben Hub mit Anfangsgeschwindigkeit a = qⱼ, Endgeschwindigkeit b = (1+η)qⱼ₊₁ und Krümmung w gilt mit s ∈ [0,1] die quadratische Interpolation Q(s) = (1−s)a² + s b² + w s(1−s)/4. Das Integral von 1/(2√Q) ergibt

    r = w/[4(a+b)²]
    T½ = 1/(a+b) · ∫₀¹ dt/(1+r t²).

Für |r| < 1/4 bleibt Q positiv, denn Q = [(1−s)a−sb]² + s(1−s)[(a+b)²+w/4]. Die geometrische Reihe bis Grad 19 in r hat vor der Division durch a+b den Rest r²⁰ ∫₀¹ t⁴⁰/(1+r t²) dt im Intervall [0, 4·4⁻²⁰/(3·41)]. So bleibt die Zeitdiagnose auch dann definiert, wenn die Krümmungshülle null enthält. Für einen rein lokalen Erfolg werden weiterhin strikt positive Untergrenzen verlangt.

Die sechs Halbzeiten ergeben zusammen die aktive Dauer T. Die Gesamtspanne S enthält zusätzlich den Rücklauf π/√(8H). Die beiden Winkelpaare bestimmen S unabhängig von der Radrechnung über die Geschwindigkeitsprobe P bei 8 und die Impulse J. Bei konstantem K gilt je Paar

    Ωᵢ⁻ = 32P − 2 Σ₉≤ⱼ<ᵢ Jⱼ
    Sᵢ = (Jᵢ − Jᵢ₋₁)/(K Ωᵢ⁻).

Beide Spannen müssen sich schneiden und der Schnitt muss oberhalb von T liegen. Die Geschwindigkeitshülle enthält (32+2k)h bei k früheren Abgriffen ab 9, die Differenzhülle 2h. Paar A eicht den Gang ρ₉ = d₉/S₉ an 9. Ab 10 schätzt Paar B die Feldspanne als ρ₉ Sᵢ. Erst danach erfolgt der Vergleich mit dᵢ. Für Feldabstände werden ±2h eingeschlossen. Das ist eine Schätzung nach dem Kontakt. Die Sperrwarnung in Abschnitt 6 ist eine gesonderte Vorhersage.

## 5 · Übertragung und Zeitpunkt des Eingriffs

Bei η = 1/16384 bleiben die bekannten 27 Fälle gemeinsam bis X₁₂ im Band. Von den zwölf zusätzlichen Fällen überschreitet der Verlauf mit κ = 114, H/κ = 61/16 und U₇ = 1/80 bereits dort die Toleranz. Bis X₁₇ sind von allen 39 genau 19 sicher im Band, 19 sicher ausserhalb und einer offen. Das offene Intervall liegt bei etwa [1,99706 %, 2,00248 %]. Die frühere Feststellung für 27 Fälle bleibt gültig.

Bei 1/32768 bestehen die 27 bisherigen und die 12 zusätzlichen Fälle das vorab gewählte Ziel X₁₄ sowie die Verlängerung bis X₁₈. Die grösste obere Fehlergrenze über die zugelassenen Ablesungen bleibt unter 1,9114 %. Bei 1/65536 bleibt sie unter 1,7378 %. Wird stattdessen der zugehörige Gang aus der Referenz mit 1/16384 am selben Feldverlauf übernommen, bleiben die Grenzen unter 1,9022 % beziehungsweise 1,7240 %. Es wird pro Verlauf einmal geeicht. Ein einziger für alle Materialien geltender Gang wurde nicht gezeigt.

Zur Kontrolle der Vorgeschichte wird η in den zwei bekannten Ausfällen ab einem von 15 vorgegebenen Kontakten halbiert und anschliessend beibehalten. Bis zum Wechsel wird das ganze alte Gerät fortgeschrieben. Der Gang bleibt ab 9 eingefroren. Bei einem Wechsel an 9 wird der ursprüngliche Gang zusätzlich separat ausgewertet.

Für κ = 112 und U₇ = 1/100 darf der Wechsel bei H/κ = 31/8 spätestens an X₁₁ beginnen. An X₁₂ als Start überschreitet bereits die Untergrenze am Prüfpunkt X₁₃ die Marke von 2,00035 %. Bei H/κ = 33/8 reicht X₁₂ als Start. Erst bei X₁₃ zu wechseln scheitert in beiden Fällen. Damit ist für diese Eingriffe die Wirkung der früheren Abgriffe nachgewiesen. Die beobachtete Reihenfolge gilt für die 15 berechneten Wechselzeiten.

## 6 · Eine Warnung vor dem nächsten Kontakt

Nach 8 erhält keines der zwei Zeigerpaare eine zusätzliche Differenzlast. Nach einem erlaubten Abgriff ist Ωᵢ⁺ positiv. Für die nächste positive Spanne S gilt daher bei konstantem K

    Jᵢ₊₁ = Jᵢ + K Ωᵢ⁺ S
    Ωᵢ₊₁⁺ = Ωᵢ⁺ − 2Jᵢ − 2K Ωᵢ⁺ S < Ωᵢ⁺ − 2Jᵢ
    Bᵢ = 32P − 2 Σ₉≤ⱼ≤ᵢ Jⱼ − 2Jᵢ.

Wenn schon die obere Intervallgrenze von Bᵢ negativ ist, würde der nächste volle Abgriff das Paar zwangsläufig umkehren. Diese hinreichende Warnung benötigt weder die nächste Kontaktzeit noch die Radkopplung des nächsten Kontakts. Ein positives Bᵢ allein garantiert keinen Erfolg. Für n Abgriffe ab 9 einschliesslich i wird der ganze Rundungsfehler (32+2n+2)h eingeschlossen.

Bei beiden Radkopplungen 1/32768 und 1/65536 zeigen 38 von 39 Fällen diese Warnung für beide Paare nach X₁₈. Eine Ausnahme ist der Grundfall W = 2050, κ = 116, H/κ = 17/4, U₇ = −1/32. Er erreicht X₁₉ und warnt dann vor X₂₀. Die hypothetischen Impulse bestätigen in allen 78 Folgen die Umkehr beider Paare. Im Hauptlauf wird kein verbotener Stoss ausgeführt. Die Radreserve am Sperrversuch liegt in allen Fällen über 59.

Das Kriterium wurde nach einer ersten Sichtung der Sperre entwickelt. Seine Formel benutzt nur vergangene Anzeigen. Der Test wurde intern an denselben Modellfällen überprüft. Die Grenze betrifft den unveränderten Winkelabgriff. Eine Änderung des Winkellesers wäre ein neuer Versuch.

## 7 · Wann die Radwerte allein zu wenig sagen

Bei 1/131072 bleibt der Winkelzeitfehler bis X₁₇ in allen 39 Fällen unter 1,6406 %. Die einfache einheitliche Garantie für strikt positive Federenergie bleibt offen. An den einzelnen Nulllastanzeigen haben 665 von 741 Fenstern und 17 von 39 vollständigen Folgen eine positive lokale Untergrenze. Das ist kein Nachweis über alle Lasten.

Im Grundfall 116 mit H/κ = 17/4 bei X₁ enthält der exakte lokale Schnitt für C auch null. Die sieben Anzeigewerte sind 8375463, 8375399, 8375334, 8381638, 8387077, 8387014 und 8386951. Das Programm zeuge.py konstruiert für jedes 0 < C ≤ 10⁻⁷ denselben zulässigen Satz von Leserintervallen mit einer lokalen Energiebilanz. Es verwendet rationale Zahlen und prüft die Endpunkte einer affinen Familie mitsamt positiver Bankreserve. Die Aussage betrifft das Leserintervall ±δ. Für die engere Rundungszelle ist sie damit nicht bewiesen. Die freie Wahl des Bankimpulses ist eine Lockerung. Diese Familie ist keine zweite vollständige X6-Geschichte.

Für das volle freie Kontaktgesetz ist mehr bekannt. Schreibe a für den Zeitanteil am direkten Vorgänger, p für die zweite Teilkraft dort, D für die Summe der Quadrate aller übrigen Zeitanteile ohne Gegenrotor und u für den Materialimpuls. Mit Last L gelten bei verschwindenden Restkräften

    4HC = D + a² + p² + u²
    M = D + (a+p)² + 2u² + L² ≤ 8HC + L².

Eine bekannte Materialgrenze H ≤ 500 gibt C ≥ (M−10⁻¹²)/4000. In allen 741 Fenstern ist die untere Schranke grösser als 1,2086·10⁻⁵. Diese Rechnung braucht eine zusätzliche Materialannahme.

Eine zweite Lösung speichert nur die Radablesung von 9 und setzt die freie Kraftstruktur sowie konstantes H voraus. Bei 9 ist a = −(1+gM₀) w₉ (t₉−t₈) mit 0 < gM₀ < 1. Hier steht w₉ für das Feldgewicht. Der Zeitanteil von 7 ist 9w₉(t₉−t₇). Weil t₇ < t₈ < t₉, gilt a² ≤ 4D/81. Damit folgt aus p² ≤ 2(a+p)²+2a² die Abschätzung 4HC₉ ≤ 2M₉. Aus den oberen und unteren Intervallgrenzen der Radablesung erhält der Leser

    H ≤ H* = M₉⁺/(2C₉⁻)
    Cᵢ ≥ (Mᵢ⁻ − 10⁻¹²)/(8H*).

Für alle 39 Verläufe gilt H* < 1860. Mit der jeweiligen Hülle ergibt sich Cᵢ > 3,2992·10⁻⁶ in jedem der 741 Fenster. Der Leser braucht keine Materialtabelle, Winkelablesung oder spätere Feldzeit. Er benutzt eine frühere Radmessung und ein zusätzliches Gesetz. Die verringerte lokale Kontrolle und diese erweiterte Prüfung sind getrennt auszuweisen.

## 8 · Reproduktion und Grenze der Aussage

Das Programm reihen.py rechnet Feld und Mechanik mit den aus #563 übernommenen Gleichungen nach. Bei Nulllast prüft ein zweiter Weg mit Simpson-Integration und Runge-Kutta vierter Ordnung auf 128 und 256 Schritten neun mechanische Werte je Kontakt mit einer absoluten Toleranz von 10⁻⁸. Dieser Weg verwendet dieselben Feldimpulse. Der Lastbereich wird durch die Intervallrechnung abgesichert.

Ein getrennter Prozess erhält nur die Leserprogramme, die Intervallarithmetik und die Anzeigen. Er reproduziert 2 888 Zeitschätzungen in 156 Reihen einschliesslich der Fortsetzungen und liest die 60 älteren Folgen erneut. Die vier Gerätevarianten verwenden dieselben 39 Präparationen. Die 78 Verlängerungen sind darin enthalten. Für den Radanker erhält ein weiterer Durchlauf ausschliesslich die sieben Radwerte je Kontakt. Zehn Negativtests prüfen unter anderem fehlende Impulse, eine fehlerhafte Vorgeschichte, einen unzulässigen Zieleingang und die fehlende Eichung.

Das Ergebnis beschreibt eine vorgegebene diskrete Kette mit gewählten Messgesetzen, Auflösungen und Lasten. Die Kontrolle am Rad und die Winkelablesung gehören zum selben mechanischen Modell. Eine physikalisch unabhängige Eigenzeit des kollabierenden Staubballs ist damit nicht nachgewiesen. P3 bleibt offen.

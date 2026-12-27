# N99–N100 und N104–N107 · Wie viel verraten zehn überlappende Messungen?

**Hauptergebnis.** Selbst bei bekannter konstanter Streudichte, vorgegebenen konformen Zeiten und zwei überall expandierenden Referenzen kann die gemeinsame Verteilung aller zehn Intervallzahlen aus fünf Marken übereinstimmen. In der Mitte ist die eine Expansion beschleunigt, die andere gebremst. Eine kürzere elfte Messung trennt dieses Paar im Erwartungswert. Der Unterschied lässt sich in beliebig kurze Intervalle verschieben.

## N99 und N100 · Was die Dichte festlegt

Wir übernehmen aus [N92 und N96](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4b9115af4a137a57ae143f28a32446009a4e6823/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/pruefung/geometrie/Herleitung.md) den **externen** Vergleich auf einem Zeitstreifen in drei flachen Raumdimensionen. Das ganze Messgebiet liege im betrachteten Raum. Die Zeitmarken sind gesetzte Testpunkte auf einer mitbewegten Achse und zählen selbst nicht mit. Wir setzen Lichtgeschwindigkeit eins, a positiv und zweimal stetig differenzierbar. Ein Strich bezeichnet die Ableitung nach konformer Zeit η und ein Punkt die nach mitbewegter Eigenzeit T.

    ds² = a²(−dη² + |dx|²),    dT = a dη,    F = a⁴,    f = n F.

Ein Poisson-Prozess mit Dichte n(η) je physischem Vierervolumen hat Intensität f je Koordinatenvolumen. Für jede glatte positive Funktion Ω bleiben unter a → Ωa, n → n/Ω⁴ sowohl f als auch alle Kausalvergleiche unverändert. Auch eine Berechnung ausschliesslich aus der Ordnung und denselben Marken kann die Alternativen nicht trennen. Selbst ein konstanter Wert von n ist aus solchen Daten gegenüber einer freien Funktion nicht identifizierbar. Das ist ein Ausschluss für diese Eingaben und Modellklasse. Eine zusätzliche Feldgleichung mit eigener Dichteinformation bliebe zu prüfen.

**Welche Information fehlt?** Bei bekanntem f gilt (log a)′ = [(log f)′ − (log n)′]/4. Wer a bis auf einen konstanten Faktor bestimmen kann, kennt damit auch n bis auf einen konstanten Faktor und umgekehrt. Für die ganze Verlaufskurve muss in diesem Sinne genau eine funktionale Freiheit beseitigt werden. Bei vorgegebener Konstanz von n genügt ein unbekannter Gesamtmassstab für die Form. Zur absoluten Kalibrierung braucht man zusätzlich eine Normierung. Das ist kein allgemeiner Minimalitätssatz für Uhren und Signale.

## N104 und N105 · Zählungen in einem kausalen Diamanten

Der Diamant zwischen c−s und c+s umfasst die Ereignisse nach der ersten und vor der zweiten Marke. Im Schnitt bei η ist sein Koordinatenradius s−|η−c|. Für die Zahl N im Innern gilt durch Integration des Kugelvolumens

    D_s(c) = E N / (2πs⁴/3)
           = 2 ∫ von −1 bis 1 (1−|u|)³ f(c+su) du.

Das ist eine symmetrische räumlich integrierte Mittelung in η. Der Kern hat Masse eins und zweites Moment 1/15. Bei a = 1 und n konstant ergibt sich exakt E N = nπ(2s)⁴/24. Dieses Wachstum mit der vierten Potenz der Dauer tritt bereits im statischen Minkowski-Raum auf. Damit ist die Normierung am statischen Beispiel geprüft. Eine Konvergenz der X6-Dynamik gegen Minkowski folgt daraus nicht.

Für stetiges f erhält man f(c) als Grenzwert der D_s(c) für s → 0. Bei zweimal stetig differenzierbarem f gilt

    D_s(c) = f(c) + s² f″(c)/30 + o(s²).

Man braucht hier keine Ableseregel einer X6-Uhr, wohl aber die extern zugeordneten konformen Marken, die Raumdimension, die Homogenität und die unbeschnittene Kugelgeometrie. Die unmarkierte Ordnung stellt diese Koordinaten nicht bereit. Die Inversion verwendet Erwartungswerte. Für eine einzelne Poisson-Zählung ist die relative Standardabweichung 1/√(E N). Sie wächst bei festem f(c)>0 wie s⁻².

## N106 · Eine bedingte Rekonstruktion

Bei konstanter Dichte n folgt aus dem Verlauf der Intensität

    H = ȧ/a = F′/(4 F^(5/4)),
    q = −a ä/ȧ² = 4(1 − F F″/F′²) = 4(1 − f f″/f′²)   für f′ ≠ 0.

Denn ȧ = a′/a und ä = (a″a−a′²)/a³. Das Vorzeichen von H und der Wert von q brauchen keine absolute Dichte. Bei konstantem a ist q undefiniert. Eine höhere Zählung kann nur unter den genannten Annahmen als Änderung von a ausgewertet werden. Die Poisson-Streuung liefert hier keine Bewegungsgleichung für a.

Sei speziell f(η) = A + Bη + Cη²/2. Drei Mittelwerte U,V,W der gleichen Halbbreite s an −s, 0 und s bestimmen die Koeffizienten exakt.

    C = (U + W − 2V)/s²,    B = (W − U)/(2s),    A = V − Cs²/30.

Die Formel folgt durch Einsetzen der beiden Kernmomente. Das Programm integriert die Schnittvolumina direkt für 81 Kombinationen aus A = 1,2,3, B und C jeweils −1,0,1 sowie s = 1/4,1/8,1/16 und gewinnt die Ausgangsparameter exakt zurück. Alle Polynome sind auf ihren Messgebieten positiv.

## N107 · Zwei expandierende Geometrien mit identischen Zählgesetzen

Nehme n = 1, h = 1/8, e = 1/16. Wir betrachten den Streifen [−4h,4h] mit den fünf Marken −4h,−2h,0,2h,4h und setzen

    R(z) = z⁶(1−z)⁷,
    P(z) = R⁽⁴⁾(z)/360   für 0 ≤ z ≤ 1,    P(z) = 0 für z > 1,
    F±(η) = 1 + η + η²/2 ± e h² P(|η|/h),    a± = F±^(1/4).

**Regelmässigkeit.** P und seine ersten beiden Ableitungen verschwinden bei 1. Bei 0 beginnt P mit z². Die gerade Fortsetzung ist C². Auf [0,1] sind die Beträge von P, P′, P″ höchstens 1/6, 5/2, 40. Zur Kontrolle drückt der Code jedes Polynom in der Bernstein-Basis seines Grades d aus. Für Potenzkoeffizienten pₖ ist der Koeffizient an Stelle i gleich der Summe der pₖ binom(i,k)/binom(d,k) für k ≤ i. Die Basisfunktionen sind nichtnegativ und summieren sich zu eins. Damit gelten

    F± ≥ 1 − 4h − e h²/6 > 0,    F±′ ≥ 1 − 4h − 5e h/2 > 0.

Beide Skalenfaktoren und H stimmen an allen fünf Marken paarweise überein. Im Zentrum sind F = F′ = 1, F″ = 1 ± 2e. Damit ist q₊(0) = −1/2 und q₋(0) = +1/2.

**Warum alle zehn Messungen übereinstimmen.** Viermalige partielle Integration zeigt für k = 0,1,2,3

    ∫ von 0 bis 1 zᵏ P(z) dz = 0.

Dabei verschwinden alle Randterme wegen der Nullstellenordnung von R. Alle Spitzen und Mittelschnitte der zehn Diamanten liegen auf Vielfachen von h. Auf jeder offenen Hälfte der Störung, (−h,0) und (0,h), ist daher das Schnittvolumen ein Polynom vom Grad höchstens drei, eventuell null. Die Momente löschen die Störung auf jeder Hälfte getrennt aus. Das gilt auch bei beliebiger endlicher Markenwahl um 0 auf derselben Achse, wenn h kleiner als der kleinste positive Abstand der Spitzen und Mittelschnitte von 0 gewählt wird. Für diese Erweiterung genügt der feste Streifen [−1/2,1/2] mit h ≤ 1/8.

Jeder Schnitt mehrerer Diamanten hat entweder Volumen null oder wieder die Form eines erfassten Diamanten. Seine Spitzen sind der späteste Anfang und das früheste Ende. Durch Einschluss und Ausschluss stimmen somit die Intensitätsmasse aller disjunkten Zellen der überlappenden Diamanten überein. Die Zellzahlen sind unabhängige Poisson-Variablen. Die Summen über diese Zellen haben in beiden Modellen exakt dasselbe gemeinsame Gesetz. Das Programm kontrolliert alle 1023 nichtleeren Auswahlen aus den zehn Messgebieten. Dieses Ergebnis umfasst weder die Lage der einzelnen Ereignisse noch sämtliche Ordnungsrelationen im Innern.

**Auflösende Zusatzprobe.** Für 0 < x ≤ 1 liefert viermalige Integration auf dem kürzeren zentralen Diamanten

    D_(xh),+(0) − D_(xh),−(0) = 2 e h² x²(1−x)⁷ / 15.

Denn das Integral von (x−z)³ R⁽⁴⁾(z) von 0 bis x ist 6R(x). Bei x = 1/2 ist die Differenz 1/3 932 160. Sie betrifft die normierten Mittelwerte. Eine sichere Unterscheidung durch eine einzige Zählung ist damit nicht gegeben.

**Zusätzliche Druckkontrolle.** Die grosse Störung ist ein kinematischer Vergleich. Mit h = 1/256 und e = 1/1024 gilt auf [−4h,4h] sogar |F−1| und |F′−1| unter 1/50 sowie |F″−1| ≤ 40/1024. Einsetzen ergibt −1/2 < q < 1/2 überall, mit q(0) = ∓1/128. In der externen flachen Einstein-Referenz von N96 in Einheiten 8πG = 1 sind somit Staubdichte 2(1+q)H² und Vakuumdichte (1−2q)H² beide positiv. Ihre Summe ist 3H² und erfüllt mit Druck gleich der negativen Vakuumdichte die Gesamtbilanz wegen Ḣ = −(1+q)H². Der nötige Austausch wird dabei zugelassen, abschnittsweise mit einseitigen Ableitungen an den Übergängen. Das definiert keine mikroskopische X6-Wechselwirkung.

## Selbst vollständige Punktdaten haben eine endliche Auflösungsgrenze

Auf [−1/2,1/2] × [−1,1]³ mit gleichem konstantem n und e = 1/16 lassen sich die beiden Prozesse aus einem gemeinsamen Prozess der jeweils kleineren lokalen Intensität und zwei unabhängigen Restprozessen aufbauen. Die Wahrscheinlichkeit verschiedener Punktmengen ist höchstens die erwartete Gesamtzahl der Restpunkte. Wegen |P| ≤ 1/6 beträgt sie höchstens

    ∫ n |F₊−F₋| dη d³x ≤ n · 8 · 2h · 2 e h² / 6 = n h³/3.

Auf identischen Punktdaten liefert jede Entscheidungsregel bei gleicher Hilfszufälligkeit dieselbe Antwort. Bei gleich wahrscheinlichen Alternativen und erzwungener Vorzeichenwahl ist der mittlere Fehler daher mindestens max(0,1−n h³/3)/2. Für n = 100 und h = 1/8 sind das 359/768. Bei jedem endlichen n kann h beliebig klein werden und die Schranke nähert sich 1/2, obwohl q(0) fest bei ±1/2 bleibt. Es fehlt also eine gleichmässige Zuverlässigkeit über diese C²-Klasse. Für ein festes Paar sind die vollständigen Punktgesetze verschieden. Eine vorgegebene kleinste Variationsskala oder zusätzliche Dynamik könnte die Klasse entscheidend einschränken.

## Nachrechnung und Einordnung

[Code](test.py) · [Protokoll](Lauf.txt). Exakte Bruchrechnung, keine simulierten Einzelzählungen. Die neuen Vergleichsrechnungen sind explorativ. Zur Einordnung dienen [N84–N85](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4b9115af4a137a57ae143f28a32446009a4e6823/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n84_85/Herleitung.md), [Surya über Kausalmengen](https://arxiv.org/abs/1903.11544) und [Last und Penrose, Kapitel 3 über Poisson-Prozesse](https://stoch.math.kit.edu/297.php). Die beiden expliziten Störungen und ihre Schranken werden hier direkt hergeleitet.

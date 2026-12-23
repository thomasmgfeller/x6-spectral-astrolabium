# X6-QGC-03 · Richtungswechsel bei X90

**Getrennte Wegdiagnose · Rechenstudie · NOT_READY · Hardware NOT_RUN · CST-DUST P3 HOLD**

Eine ungeteilte Polarisationsoptik kann die ganze offene Z-Kurve nachbilden. Das ideale X90-Signal von MTP-P0 mit Plus-Eingang ergibt dagegen pro präpariertem Eingang (½, 0) bei offenem H-Weg und (0, ½) bei offenem V-Weg. Geprüft wird, ob beide Ports auf den Maskenwechsel in entgegengesetzter Richtung reagieren. Ein einzelner Score wie O0 minus O1 kann schon bei einem ungeteilten, skalar abgeschwächten Strahl mit ungleichen Effizienzen variieren.

## Festgelegter Vergleich

- Vor dem ersten Fenster **entweder 100 oder 200 Paare** festlegen. Je Paar unabhängig fair zwischen H/V und V/H losen und Reihenfolge vorab binden. Zwei gleich lange 90-ms-Fenster nach vollständigem Einschwingen. 18 bzw. 36 s reine Signalzeit. Keine Zwischenentscheidung nach 100 und keine Verlängerung bei schwachen Daten. Diagnose mit beiden offenen und geschlossenen Wegen, räumliche Profile, Umschaltung, Referenzen und Freigabeprüfungen kommen zeitlich hinzu.
- B− nach unveränderten, nur vom Partnerpfad abhängigen Regeln zulassen. Alle gültigen Fenster behalten, auch ohne Partner. Für jede Maske die vollständige Bilanz leer, nur 0, nur 1, doppelt und ihren Nenner N aus **allen** geeigneten B− berichten. Für die Portanteile Cⱼ/N ist Cⱼ = nur j + doppelt. Bei N = 0 bleibt der Anteil undefiniert. B+, abgelehnte Fenster und Rohzeitmarken getrennt behalten. Keine Auswahl nur detektierter Signale. Ungeprüfte Vollständigkeit, Driftveto oder fehlende Abschirmung stoppen die Serie ohne positives Urteil.
- Ergänzend pro Paar die **Anzahlen in gleicher Zeit** vergleichen. Ein Gewinn an O0 bedeutet C₀(H) > C₀(V), an O1 umgekehrt C₁(V) > C₁(H). Gleichstände bleiben im Archiv und fallen nur aus der jeweiligen Vorzeichenrechnung. Unterschiedliche Partnerzahlen werden weder angeglichen noch zum Anlass für Nachmessungen genommen. Die Zählprobe setzt voraus, dass die Maskenzuteilung den Partnerpfad nicht beeinflusst.

## Nullhypothese und Fehlerkontrolle

Die Vereinigungsnull lautet, dass mindestens einer der beiden erwarteten Zuwächse in **jedem potenziellen Zeitfenster** ausbleibt. Für O0 heisst das C₀(H) ≤ C₀(V) bei sonst gleichen Bedingungen, für O1 C₁(V) ≤ C₁(H). Es genügt eine gemeinsame stochastische Konstruktion mit dieser Ordnung und unabhängig davon zugeloster Reihenfolge. Ein ungeteilter Strahl mit skalarer Transmission und über den Versuch gleicher Rangfolge der Masken erfüllt diese Null. Das gilt auch bei ungleichen, zeitlich veränderlichen Portwirkungsgraden und additivem Hintergrund, sofern dieselben latenten Signal- und Störprozesse für beide Maskenzuweisungen gelten und zusätzliche Photonen keine Klicks verdrängen. Eine blosse Ungleichung der Mittelwerte genügt nicht.

Für einen Port unter seiner Null seien A und B die beiden möglichen zeitlichen Zuordnungen eines Paars. Die orientierten Zähldifferenzen erfüllen D(A)+D(B) ≤ 0. Ein positives Resultat verlangt daher ein negatives Gegenresultat. Nach Fixierung der potenziellen Daten und der Paare ohne Gleichstand beträgt die Gewinnchance je solchem Paar höchstens ½. Unabhängige Zuteilungen ohne Nachwirkung liefern die einseitige exakte Schranke

`p(m,w) = 2^(−m) Σ[k=w…m] binom(m,k)`

für m verbleibende Paare und w Gewinne. Beide Porttests müssen jeweils p ≤ 0,002 erfüllen. Unter der Vereinigungsnull muss dann auch ein wahrer Portnulltest verwerfen. Die gemeinsame Fehlerrate beträgt höchstens 0,002 auch bei abhängigen Ports. Separate Einzelbehauptungen oder weitere Diagnosen erfordern ein eigenes gemeinsames Budget.

**Reserve gegen einzelne verfälschte Paare.** Für höchstens c beliebig geänderte Vorzeichen je Port, einschliesslich Wechseln zu oder von einem Gleichstand, verwende p(m,w−c). Bei einem Schritt ist der grösste mögliche p-Wert des unverfälschten Ergebnisses höchstens p(m,w−1). Ein zusätzlicher Nichtgleichstand kann den Wert nur auf p(m+1,w) = [p(m,w)+p(m,w−1)]/2 erhöhen. Die übrigen Wechsel sind schwächer. Iteration beweist die Schranke. Mit c = 2 und ohne Gleichstände braucht es 67 von 100 bzw. 123 von 200 Gewinnen je Port. Das ist eine Sensitivitätsannahme. Übersteigt die Fehlerzahl c mit Wahrscheinlichkeit δ, steigt die Garantie auf höchstens 0,002 + δ. Ein unbeschränkt systematischer Effekt ist damit nicht abgesichert.

## Teststärke unter einem Planungsmodell

Je 90-ms-Fenster unabhängig Poisson-verteilte geeignete Partner mit Mittel 900, ohne Mindestzahl. Das X6-QGC-02-Szenario q = 121,119825 / (2 × 10 000) setzt eine hälftige Zuordnung und unveränderte Referenzverluste voraus. Zusätzliche Durchlässe T₀ und T₁ = T₀/2 bilden die Asymmetrie ab. Die Masken haben offene Intensität 1 und gesperrte Resttransmission ρ = 0,01. Mit h,v als diesen Anteilen und einer symmetrischen Fehlleitung ε = 0,03 sind die Signalwahrscheinlichkeiten

`s₀ = q T₀ [(1−ε)h + εv]/2` und `s₁ = q T₁ [(1−ε)v + εh]/2`.

Unabhängige Hintergrundklicks mit bⱼ = 1−exp(−rⱼ × 2 ns), r₀ = 10 kcps und r₁ = 20 kcps ergeben die Portmarginalen bⱼ + (1−bⱼ)sⱼ. Die erwarteten Unterschiede pro Partner sind (1−bⱼ) q Tⱼ (1−ρ)(1−2ε)/2. Alle Werte sind freie Szenarien. Die Fehlleitung ist ein inkohärentes Modell. Kohärentes Streulicht braucht eine eigene Feldrechnung.

Je Port folgen die Anzahlen beider Fenster aus Poisson-Ausdünnung. Summieren beider Verteilungen ergibt Gewinn- und Gleichstandschance. Der Rest je Verteilung oberhalb von 95 ist bei Mittelwert ≤ 8 kleiner als 10⁻⁵⁸. Anschliessend über die Binomialzahl der Nichtgleichstände und bedingt darüber die Gewinne summieren. Die gemeinsame Untergrenze ist max(0, Leistung₀ + Leistung₁ − 1). Für tatsächlich bis zu c gegnerische Veränderungen reicht als hinreichendes Ereignis schon vor der Verfälschung p(m,w−2c) ≤ 0,002. Das folgt aus derselben Ein-Schritt-Schranke.

| T₀ = 20 %, T₁ = 10 % | 100 Paare | 200 Paare |
|---|---:|---:|
| Ohne Reserve, saubere Daten | 90,96 % | 99,96 % |
| Regel mit c = 2, saubere Daten | 64,91 % | 99,69 % |
| Regel mit c = 2, bis zu zwei verfälschte Paare je Port | 27,35 % | 98,15 % |

Gerundete gemeinsame Untergrenzen des Szenarios, keine gemessenen Erfolgsquoten. Für die robuste Variante spricht dieses Modell für 200 vorher festgelegte Paare. Die Kontrollfenster sind in diesen Leistungen nicht enthalten.

## Grenzen der Aussage

Eine polarisationsselektive Blende im ungeteilten Strahl kann die vier idealen Maskenergebnisse vollständig vortäuschen. Dasselbe Risiko besteht bei maskenabhängiger Streuung, wechselnder Rangfolge der Transmission, Totzeit, Verdeckung des Nachbarwegs oder gedrehten Analyseachsen. Räumliche Profile vor und nach jeder Sperre, maskenunabhängige Referenzen, beide offenen und geschlossenen Wege sowie die Abschwächung beider Polarisationen separat prüfen. Die Einwegphase ist nicht beobachtbar. Kein Nachregeln auf Einwegdaten. Phasendrift und Restkohärenz mit unabhängigen Referenzfenstern begrenzen. Ein positiver Wechsel widerlegt nur die angegebene Ordnungshypothese und belegt weder zwei physische Wege für sich allein noch nichtklassisches Licht.

## Reproduktion

`python3 -IBS masken.py` unter Python 3.12 liefert [Lauf.txt](Lauf.txt). Das optionale Argument ist der Ordner [pruefung bei 343258d](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/343258decaf75b0b01c490deafa396aa85b424ba/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung). Es prüft zusätzlich die SHA-256-Werte des Prüfplans und der zwei ursprünglichen Szenariodateien. Der Test verwendet keine realen Daten. Die Funktion `decision` setzt extern geprüfte Paarzuordnungen und vollständige Zählbilanzen voraus.

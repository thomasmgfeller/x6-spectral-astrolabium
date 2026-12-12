# Bindet eine frühe Einstellung die Randzeiten?

X6 Spectral Astrolabium · CST-DUST · Etappe 2.7 · 12. Dezember 2026

## Ergebnis und Reichweite

Eine zusätzliche quadratische Kopplung an eine frühe Einstellung genügt im untersuchten Modell, um bei κ = 2²¹ die Abweichungsgrenzen an 3 und 7 auf allen 538 nachgewiesenen Endlösungen einzuhalten. Diese 538 Punkte bestehen aus 346 Lösungen des ursprünglichen Rasters und 192 Lösungen der nachträglich gewählten Gegenprobe. 70 weitere Ziele blieben offen. Die Aussagen beziehen sich auf die eingeschlossenen Zweige. Eine beliebige Lösung des stationären Problems ist damit nicht festgelegt.

Auch eine gute Randbindung ersetzt keine verlässliche Herkunft des gemeldeten Worts. Auf demselben Hintergrund N25_heavy_27 gibt es drei Paare mit gleich gerundeter Anzeige an 21 und entgegengesetztem W. Wird in beiden Zuständen dasselbe Wort auf beide Wege gegeben, sind die vollständigen Eingaben des betrachteten Lesers identisch. Ein sicherer Leser muss dann ohne zusätzliche Information mindestens auf dieser Eingabe auf eine Entscheidung verzichten.

## Frühe Daten und Versuch

Die Zeitkoordinate ist tᵢ = yᵢ − y₀ mit t₁ = 1. Vor der Aussendung bei 1 stehen die Marke von 0, die lokale Marke 1 und ein externer Einstellakt bereit. Er legt die beiden Vorzeichen und eine Stufe m fest. Der Steller hat keinen Zugriff auf spätere Uhrzeiten, Massendaten, Fallnamen oder Zweigkennungen. Er kennt die beiden Modellkonstanten 19/6 und 7. Die Vorinformation über das bisher untersuchte Gebiet ist somit ausdrücklich enthalten. Die Wahl eines einzelnen Sollpaars wird nicht aus dem Staub abgeleitet.

    a = 19/6 + i m/8192                  A = 2048 + 2²¹(a − 19/6)
    b = 7 + j m/16384                   D = 32768 + 2²⁶(b − 7)

Der Hauptplan hat eine Mittelstellung m = 0 und drei Stufen m = 1, 2, 4 mit unabhängig gewählten Vorzeichen i,j ∈ {−1,+1}. Damit sind 13 Stellungen vollständig bestimmt. Erst nach der Hauptauswertung wurde der Zusatzplan mit j = 0 festgelegt. Die Reihenfolge ist durch getrennte Prüfsummenketten dokumentiert. Sie ist weder extern zeitgestempelt noch gegenüber früheren Ergebnissen verblindet.

Jeder Hintergrund stammt aus der Variante zero der 32 N25- und N26-Archivfälle. Alle bisherigen festgehaltenen Grössen ausser den beiden zu prüfenden Zeiten bleiben unverändert, insbesondere die übrigen Randuhren, das Endgewicht, die Gewichte an 7 bis 10 und der Koeffizient λ. Die Kennungen heavy und light bezeichnen Archivfamilien. Sie sind keine unabhängigen Massenmessungen. Die 32 neu eingeschlossenen Ausgangspunkte liegen in ihren alten Boxen. Hiervon zu unterscheiden sind die 32 historischen Gegenpaare mit gleicher lokaler Vergangenheit aus 2.5, die als separate Kontrolle nochmals geprüft wurden.

## Wirkung und Randreaktion

Für die archivierten Koeffizienten cᵢⱼ und Gewichte wⱼ lautet die verwendete Wirkung

    S₀ = ½ Σⱼ wⱼ [19 + Σᵢ cᵢⱼ (yⱼ − yᵢ)²].
    Rᵢ = −∂S₀/∂yᵢ
       = Σⱼ cᵢⱼ wⱼ (yⱼ − yᵢ) − Σₕ cₕᵢ wᵢ (yᵢ − yₕ).

Bei freien Uhren gilt Rᵢ = 0. Für freie Gewichte verschwindet die eckige Klammer. Beim starren Vergleich werden t₃ = a und t₇ = b eingesetzt. Die beiden Reaktionen schliessen an allen 346 starren Lösungen die Null aus. Einfaches Freigeben beider Uhren in S₀ würde diese Lösungen also nicht erhalten. Das schliesst andere freie Lösungen nicht aus.

Für die vier endlichen Kopplungen sind beide Uhren freie Variablen. Da y₀ feststeht, ergeben sich aus

    Sκ = S₀ + κ/2 · [(t₃ − a)² + (t₇ − b)²]
    R₃ = κ(t₃ − a),                   R₇ = κ(t₇ − b).

Die übrigen stationären Gleichungen bleiben erhalten. Zwei feste Rechenkoordinaten mit Gewicht ½ und Koeffizient 2κ realisieren genau die beiden Diagonalterme im Punktsolver. Sie sind keine zusätzlichen Ereignisse. Die Gegenrechnung wertet die Ableitung direkt über die ursprünglichen Kanten aus. Die Fortsetzungsrechnung bildet die Polynome ebenfalls ohne Hilfskoordinaten. Der Zusatzterm beschreibt eine angenommene Rückstellwirkung. Eine reale Vorrichtung, ein Energiebudget und eine dynamische Stabilität folgen daraus nicht. Die Register auf den Übertragungswegen bleiben passiv.

### Eine hinreichende Schranke unabhängig vom Newton-Start

Im hier geprüften Bereich |yᵢ| < 10 und 0 ≤ wᵢ < 1 gilt |Rᵢ| ≤ 20 Σ |c| über alle an i anliegenden Terme. Die maximalen Summen über die 32 Hintergründe sind 69 bei 3 und kleiner als 138 bei 7. Also genügen κ ≥ 2²⁹ für |t₃ − a| < 2⁻¹⁸ und |t₇ − b| < 2⁻¹³ an jeder stationären Lösung in diesem Bereich. Denn 1 380 < 2¹¹ und 2 760 < 2¹⁶. Diese konservative Schranke garantiert weder die Existenz einer Lösung noch die Realisierbarkeit des Geräts. Für κ = 2²¹ stützt sich der Befund auf die einzelnen Endboxen. Eine minimale Kopplung wurde nicht bestimmt.

## Einschluss und Zusammenhang der Zweige

Der direkte Lauf verwendet höchstens 30 Newton-Schritte mit 170 Dezimalstellen. Die Vorschläge werden auf ein Raster 10⁻⁶⁸ gerundet. Die Entscheidung fällt in exakter Ganzzahl- und Bruchrechnung. Mit der freien Gleichung F, dem Zentrum x, der angenäherten inversen Matrix M und r = 10⁻⁴⁹ wird in der Maximumsnorm geprüft

    δ = ‖M F(x)‖∞
    λ₀ = ‖I − M F′(x)‖∞
    L = λ₀ + ‖M‖∞ G r,              G = 100 Σ |c|
    δ + Lr < r.

Hier sind die Hilfsterme in G eingeschlossen. Pro Kante sind die quadratischen Ableitungsänderungen durch 8|c| mal die Änderung in Maximumsnorm beschränkt. Die obige Wahl ist konservativ. Damit bildet x ↦ x − M F(x) die abgeschlossene Box strikt in sich ab und ist kontrahierend. Aus λ₀ < 1 folgt die Invertierbarkeit von M. Der Fixpunkt löst daher F = 0 und ist in dieser Box eindeutig. Geprüft sind sämtliche Ordnungsrelationen, 0 < w < 1 ausser den vier exakten Nullgewichten 15, 17, 20, 22, die archivierten Gerätegrenzen, |y| < 10 und t₇ > t₃. Eine fehlgeschlagene Iteration belegt keine Nichtexistenz.

Für κ = 2²¹ prüft die Nachanalyse einen ganzen Weg mit Parameter s ∈ [0,1]. Mit den Archivzeiten a₀,b₀ werden a(s) = a₀ + s(a−a₀) und b(s) analog gewählt. Die beiden zusätzlichen Zeilen lauten

    a(s) − t₃ + s R₃/2²¹ = 0,       b(s) − t₇ + s R₇/2²¹ = 0.

Bei s = 0 ist der Rand starr, bei s = 1 ist die gewünschte Kopplung erreicht. Die Zwischenwerte dienen dem mathematischen Nachweis. Die frühe Steuerung verwendet diese Fortsetzung nicht. Für jedes Teilstück wird eine Polynomkurve zehnten Grades im normierten Parameter vorgeschlagen. Auf der gesamten Kurve begrenzen die Summen der Absolutwerte der Polynomkoeffizienten Rest und vorkonditionierte Ableitung. Die Änderungen der Ableitung innerhalb der umgebenden Box werden über alle abgeleiteten Monome mit Dreiecksungleichung hinzugenommen. Für den positiven Radiusvektor r muss komponentenweise δ + Lr < r gelten. Das ergibt eine gleichmässige Kontraktion in der gewichteten Maximumsnorm und eine stetige Lösungskurve im ganzen Teilstück. An jeder Naht liegt ein separat eingeschlossener Punkt in beiden Endboxen. Anfang und erreichter Zielpunkt werden durch Aufnahme ihrer geprüften Boxen verbunden. Alle strikten Zulässigkeitsbedingungen gelten entlang der Verbindung. Die Zeitfehler des Leservertrags und die Sendefristen werden an den tatsächlich getesteten Endpunkten bewertet.

Für 538 Ziele gelang die Verbindung über s ∈ [0,1]. In 70 Fällen brach die Intervallprüfung nach höchstens sechs Halbierungen am nächsten Teilstück ab. Die garantierten Anfangsabschnitte enden zwischen 13/64 und 29/32. Insgesamt sind 1 063 Teilstücke eingeschlossen. Das ist keine Lokalisierung eines physikalischen Abbruchs oder eines Faltpunkts.

## Hauptlauf

Der erste Vergleich enthält 416 Versuche je Modell. Jedes Modell erreicht dieselben 346 Stellungen mit denselben Hintergründen. Je Modell sind die Anzahlen 32/32 in der Mitte, 126/128 auf Stufe 1, 122/128 auf Stufe 2 und 66/128 auf Stufe 4. Alle 70 offenen Fälle je Modell betreffen eine Erhöhung von b. Die umgekehrte Aussage gilt nicht. Die Mehrfachläufe sind keine unabhängigen statistischen Stichproben.

| Rand | Eingeschlossen | Grenze bei 3 | Grenze bei 7 | Beide |
|---|---:|---:|---:|---:|
| starr | 346 | 346 | 346 | 346 per Vorgabe |
| 2¹⁹ | 346 | 0 | 346 | 0 |
| 2²⁰ | 346 | 176 | 346 | 176 |
| 2²¹ | 346 | 346 | 346 | 346 |
| 2²⁹ | 346 | 346 | 346 | 346 |

Bei 2²⁰ liegen alle 176 eingeschlossenen heavy-Fälle innerhalb und alle 170 light-Fälle ausserhalb der Grenze an 3. Bei 2²¹ ist der maximale absolute Zeitfehler im Hauptlauf kleiner als 1,922·10⁻⁶ an 3 und 2,647·10⁻⁸ an 7. Die Grenzen betragen rund 3,815·10⁻⁶ und 1,221·10⁻⁴. Ein richtig geratenes Urteil bei verletztem Vertrag wird nicht freigegeben.

## Frühe und späte Information

Das Wort wird bei 1 auf die Wege 1→2→15→16→19→21 und 1→22→21 gegeben. Die modellhaften Abzweigungen führen von 2 zu 3 und von 22 zu 7. Abzweigung bedeutet die passive Weitergabe einer Einstellung ohne eigenen Materialstrom. Für alle Kanten dieser Wege und alle unmittelbaren Vorgänger von 3, 7 und 21 wird die untere Zeitdifferenz gegen 2⁻¹⁰ geprüft. Die Pulsbreiten einschliesslich Kopierfehlern passen in diese Dauer. Kein eingeschlossener Endpunkt verletzt die Frist. Diese Prüfung zeigt zeitliche Verträglichkeit im stationären Zustand. Sie beweist keine kausale Erzeugung des gesamten Feldes.

    L = (17 t₃ + 15 t₇)/32,            B = (15 t₃ + 17 t₇)/32
    W = [L ≤ t₂₁ ≤ B],                 E = W ∧ [t₁₉ < L].

V verlangt zusätzlich, dass kein zu 21 unvergleichbares Ereignis im Fenster liegt und alle j mit 23 ≤ j < N−1 später als B sind. Der isolierte Leser aus 2.6 erhält nur zwei Pakete und z₂₁. Er kennt die Fallkennung, den Zweig und die Rate nicht. Er prüft ausschliesslich W. Auf den eingeschlossenen Endpunkten stimmen W, E und V jeweils überein. Die nachträglichen Endberichte verwenden zwei separat skalierte Modellzähler und die Marken 3 und 19. Sie treffen V auf den 1 730 plus 192 Lösungen. Sie gelangen nicht zum frühen Leser.

Bei 2²¹ trifft der frühe Leser im Hauptlauf 330 Entscheidungen richtig, 16 bleiben offen. Unter den 4 152 gerichteten Ersetzungen beider Nachrichten durch ein anderes der 13 Wörter gibt es 69 falsche Entscheidungen, 103 offene und 3 980 richtige. Die ursprüngliche Randrealisierung bleibt jeweils bestehen. Dies prüft eine gemeinsame Entkopplung ausserhalb der Zusage eines verlässlichen Ursprungs. Bei 62 Wechseln bleibt sogar die Zeitabweichung im Toleranzbereich des Ersatzworts. Ein anderes Wort ist nicht automatisch eine Verletzung der Zeitgrenzen. Die Zahlen beschreiben ein systematisches Durchprobieren, keine Fehlerwahrscheinlichkeit.

## Gegenprobe mit festem b

Im Hauptlauf bei 2²¹ liegt die grösste kompatible lokale Anzeige bei W+ bei 698 348 461, die kleinste bei W− bei 698 351 640. Die Lücke im Raster motivierte 192 neue Einstellungen, jeweils b = 7 und nur a variiert. Alle sind eingeschlossen und innerhalb der Grenzen. Der Leser entscheidet 144 richtig und lässt 48 offen. Die 96 Paare vergleichen jeweils dieselbe Stufe und denselben Hintergrund mit verschiedenen Vorzeichen von a.

Für die beobachteten Marken z₀ = 0, z₁ = G = 2²⁷, unbekannte positive affine Rate und Fehler eᵢ ∈ [−2,2] ergibt sich bei t = t₂₁ > 1

    z₂₁ = G t + e₂₁ − t e₁ + (t−1)e₀.

Alle reellen Zwischensummen sind erreichbar. Die zulässigen ganzzahligen Anzeigen liegen in [(G−4)t,(G+4)t]. Für jede verwendete Feldbox stimmen die nach innen und aussen gerundeten ganzzahligen Mengen überein. Hier darf die unbekannte Rate zwischen den Erklärungen variieren. Bei bekannter Rate G und festem Nullpunkt reduziert sich das Intervall auf Gt ± 2. Die Gleichheit der gewöhnlichen Rundung ist noch strenger.

| Vergleich bei umgekehrtem W | Paare |
|---|---:|
| Insgesamt verschiedenes W | 66 von 96 |
| Gemeinsame Anzeige bei unbekannter affiner Eichung | 43 von 66 |
| Gemeinsame Anzeige bei fester Rate und ±2 Schritten | 22 von 66 |
| Gleich gerundet ohne hinzugefügte Störung | 3 von 66 |

Die letzten drei Zeilen sind ineinander enthalten. Alle drei gleich gerundeten Gegenpaare betreffen N25_heavy_27. Für die grösste Stufe gilt a = 19/6 ± 1/2048. Bei beiden Zuständen ist z₂₁ = 698 352 774. Die oberen Reserven B − t₂₁ sind rund −0,000238377 und +0,000219380. Das Fensterurteil ist also sicher entgegengesetzt.

Werden die beiden Wege in beiden Zuständen mit dem Minuswort gespeist, erhält der Leser jeweils genau die Daten

    [[0,134217728,65548,2097140],[0,134217728,65530,2097158],698352774].

Der Leser meldet aussen. Das stimmt im Minuszustand und ist im Pluszustand falsch. Bei übereinstimmendem Pluswort dreht sich der Fehler um. Jeder deterministische Leser dieser identischen Eingabe hat dieselbe Antwort in beiden Erklärungen. Ohne eine weitere Annahme oder Beobachtung kann keine entscheidende Antwort in beiden Fällen korrekt sein. Das betrifft den genannten Eingaberaum. Insbesondere sind keine zusätzlichen Ankunftszeitmessungen, vollständigen lokalen Feldwerte oder Signale aus 19 vorausgesetzt.

Auch eine Störung nur am Ausgang 2→3 kann dieses Beispiel erzeugen, falls ein Verteiler unterschiedliche Wörter an 3 und 15 ausgeben darf und 7 nur b verwendet. Dann kann die Einstellung für 3 wechseln, während beide Empfangswege unberührt bleiben. Dieses zusätzliche Fehlermodell betrifft die Randsteuerung. Die Schutzbehauptung für die zwei reinen Übertragungswege bei fest gebundener, vertrauenswürdiger Vorgabe bleibt bestehen. Wird ein gemeinsamer Einstellakt vor sämtlichen Verzweigungen einschliesslich der Randbildung konsistent geändert, ist ausserdem zwischen beabsichtigtem und tatsächlich realisiertem Wert zu unterscheiden.

## Konsequenz

Eine endliche Bindung ist im erweiterten Modell möglich. Die ursprüngliche Wirkung liefert keine unabhängige Garantie für den Zusatzterm. Ein tatsächlich unabhängiger Vergleich des bei 3 wirksamen Werts mit der frühen Meldung bleibt offen. Für unabhängige positive Masse, Materialmarken, Materietransport und geometrische Fläche auf derselben Historie gibt es hier keinen neuen Nachweis. P3 bleibt auf HOLD. Keiner der acht Pilotradien und keiner der 60 Prüfpunkte wird freigegeben.

# X6 · Wie schnell läuft die Mechanik auf dem Materialweg?

## 1 · Zwei Uhren und ein gemeinsamer Zustand

Am Ende von #557 ist bekannt, wie lange zwei Schaltperioden mechanisch dauern. Ihre Ausführbarkeit hängt davon ab, wie weit die X6-Zeit währenddessen fortschreitet. Wir suchen zunächst ein konstantes positives Verhältnis ρ. Auf einem gemeinsam beobachteten Intervall der markierten Kette sei

    tⱼ − tᵢ = ρ (sⱼ − sᵢ).

s ist die mechanische Zeit aus #554 mit dφ/ds = q und V = q²/2 für die beiden Vorratsräder. t ist die X6-Feldanzeige am jeweiligen Ereignisabschluss. Ein additiver Nullpunkt verschwindet. Bei variablem Gang liefert der Quotient nur einen Mittelwert. Zwei gleiche Quotienten würden keine Konstanz im Inneren der Intervalle oder bei X beweisen.

**Eigenzeitvorbehalt.** Die frühere Wirkung legt mit der 19 in der Gewichtsgleichung und dem Einheitsabstand in der Materialfeder bereits eine Norm für t fest. Beliebiges Ersetzen von t durch ct bei sonst festen Daten ist keine Symmetrie dieser Gleichungen. Aus dieser Norm folgt weder das Verhältnis zu s noch eine unabhängige Identifikation mit der Eigenzeit des Staubs. Gilt längs des Materials zusätzlich τ = αt + β, dann ist der gesuchte Eigenzeitgang αρ. Ein veränderliches α wäre separat zu prüfen. Weder die Materialmarke noch das Auszählen der Kanten beweist α = 1.

**Zuordnung.** Die passiv markierte Materie läuft nach dem Zusammenfluss über 7 → 8 → 9 → 10. Diese drei Kanten sind direkte Trägerverbindungen in beiden Ordnungen. Die zugehörige Mechanik liegt am jeweils aktuellen Schnitt. Ihre Rotoradressen sind Bezeichner mitgeführter Freiheitsgrade. Der an 8 beladene Rotor mit der Adresse 16 dreht sich hier und jetzt. Er ändert am vergangenen Ereignis 16 nichts.

Eine Rechnung verbindet nur dieselbe Präparation, Feldregel und Lastfolge. Die acht Präparationen mit N25 oder N26 und den Einstellungen 2042, 2045, 2051 und 2054 werden je mit sieben Feldregeln untersucht. Pro Kombination variieren drei Lasten unabhängig in [−10⁻⁶, 10⁻⁶]. Das Dreipunktraster pro Last umfasst 1 512 vollständige Wege und 2 184 verschiedene Präfixe. Der Abgleich rekonstruiert die Präfixsiegel von #553, prüft die Endimpulse von #554 und den Anschluss an P, Q und V von #557. Varianten der späteren Elternmenge werden nie als zusätzliche frühere Ablesungen gezählt.

### Was die Vorgänger belegen

| Quelle im Paket, jeweils Nachweis.md | Aussage und Grenze |
|---|---|
| #550 §§ 4 und 7 | Passive Wegmarke und feste Vergangenheit. Keine Eichung der Uhr durch die Markierung. |
| #551 §§ 1 und 2, #552 | Norm und Präparation. Frühe stationäre Werte können bereits Information der alten Randwertaufgabe tragen. |
| #553, #554 §§ 1–4 | Normierte Kontaktwirkung, getrennte Register und Winkel, zeitabhängige mechanische Bewegung. |
| #555 § 1, #556 § 1 | Kausale Vorgänger, aktive Adressen und Seitenzeiten. |
| #557 §§ 2 und 7 | Bewegung am offenen Kontakt, Laufzeit bis zum Periodenende und bedingte Freigaben. |

Jeder Schritt in den Ordner vorstudie geht um eine Studie zurück, beginnend bei #557. Die früheren Laboruhren aus anderen Präparationen liefern keine synchronen Phasen auf dieser zurückwirkenden Kette. Auch eine festgesetzte Einheitsdauer der Kraftwirkung ist keine Ablesung einer zweiten Uhr.

## 2 · Die aktive Dauer ohne Anpassung an eine spätere Freigabe

Die Bank startet bei 64, alle Arbeitsrotoren haben Trägheit eins, die Hilfsfedern Steifigkeit 2H. Beim Entspannen wird 1/16 der jeweiligen Federenergie C zu Wärme. Vor einem Kontakt seien P der gespeicherte Impulsvektor, j der neue Zuwachs, D die alte Wärme und E(P) = Σ Pₐ²/2. An den vier Grenzen der drei Abschnitte gilt

    V₀ = 64 − D − E(P)
    V₁ = V₀ − C
    V₂ = 64 − D − E(P+j) − C
    V₃ = 64 − D − E(P+j) − C/16,     qₖ = √(2Vₖ).

Der nächste Kontakt beginnt mit P+j und D+C/16. Die seitlichen Reaktionsanteile und die beiden Gegenrotoren gehen in E ein. Der lokale Winkelweg u verläuft in jedem Abschnitt von 0 bis 1. Aus #554 folgt

    q(u)² = (1−u) qₗ² + u qᵣ² + ω² u(1−u)
    ω² = 2C,  2E(j),  2(15/16)C    in der Reihenfolge der Abschnitte.

Die Umlaufgeschwindigkeit bleibt positiv. Schreibe q² = R² − (a+ωu)². Für die beiden Winkel mit Sinus a/R und (a+ω)/R und jeweils positivem Kosinus gilt für den Tangens der halben Differenz der Quotient aus Sinusdifferenz und Kosinussumme. Integration von du/q ergibt somit

    Tₗᵣ = 2 atan(ω/(qₗ+qᵣ)) / ω.
    Tᵢ = T₀₁ + T₁₂ + T₂₃.

Gerechnet wird mit nach aussen gerundeten Ganzzahlintervallen in 10⁻⁷². Für z = ω²/(qₗ+qᵣ)² < 1/2 liegt atan(√z)/√z zwischen der alternierenden Summe der Terme 0 bis 39 und dieser Summe plus z⁴⁰/81. Alle Schranken werden geprüft. Eine zusätzliche Gleitkommarechnung setzt den Impulsvektor aus den Einzelbeiträgen zusammen, prüft die Drehungen aus #554 und vergleicht die Rasterdauern mit den Intervallen. Sie verwendet denselben Ausgangszustand.

## 3 · Lässt sich eine Uhr aus der Kontaktdauer gewinnen?

**Zusatzhypothese.** Der gesamte aktive Kontakt i liegt in genau dem Intervall vom Abschluss i−1 bis zum Abschluss i. Die erforderlichen Daten und die Kopplung seien rechtzeitig verfügbar. Das ist eine für den Versuch gesetzte zeitliche Zuordnung. Die Feldgleichungen legen weder die Ankunft des Pakets noch den Beginn der mechanischen Arbeit fest. Wenn die Werte erst beim Abschluss eintreffen, darf der Kontakt nicht rückdatiert werden.

Schreibe dᵢ = tᵢ−tᵢ₋₁. Bei lückenloser Belegung wäre dᵢ = ρTᵢ. Wir bestimmen ρ₈ = d₈/T₈ allein am ersten Kontakt. Alle folgenden Bereiche sind nach aussen gerundete Hüllen über die 56 Lastwürfel. Jede Differenz wird innerhalb desselben Würfels gebildet.

| Ereignis i | dᵢ | Tᵢ | Einzelfaktor dᵢ/Tᵢ | Abweichung dᵢ−ρ₈Tᵢ |
|---|---:|---:|---:|---:|
| 8 | 0,96684–0,98214 | 0,26614–0,33794 | 2,90625–3,63492 | zur Anpassung benutzt |
| 9 | 0,96185–0,99500 | 0,26833–0,39799 | 2,50006–3,58679 | −0,16209 bis −0,01290 |
| 10 | 0,98465–1,01341 | 0,35081–0,41196 | 2,45985–2,80681 | −0,29269 bis −0,17078 |

Im selben Würfel gilt stets ρ₈ > ρ₉ > ρ₁₀. Die über verschiedene Präparationen gebildeten Hüllen dürfen sich dabei überlappen. Bei N26, Einstellung 2042, fester Quelle liegen die drei Werte bei ungefähr 2,907, 2,502 und 2,473. Der erste Wert überschätzt beide späteren Abstände.

Auch ein freier konstanter Zusatz b in dᵢ = ρTᵢ+b scheitert. Drei solche Punkte müssten auf einer Geraden liegen. Die Determinante

    (d₉−d₈)(T₁₀−T₈) − (d₁₀−d₈)(T₉−T₈)

liegt in allen Würfeln zwischen −0,000995 und −0,000456. Damit entfällt auch eine für alle drei Schritte gleiche mechanische Pause, selbst wenn sie für jede Historie separat gewählt wird. Diese Widerlegung betrifft die Zuordnung der Kontakte zu ganzen Ereignisabständen. Sie widerlegt keinen konstanten Gang zwischen zwei tatsächlich gleichzeitig abgelesenen Uhren.

## 4 · Was freie Zwischenzeiten unbestimmt lassen

Bei unbekannter inaktiver Dauer Wᵢ ≥ 0 folgt unter derselben Zuordnung exakt

    Wᵢ = dᵢ/ρ − Tᵢ,       0 < ρ ≤ minᵢ dᵢ/Tᵢ.

Für jede zulässige Wahl kann die übrige Zeit bei gelöster Kopplung verstreichen. Die mechanischen Winkel ändern sich dann, P, q, Wärme und das eingetragene Feld bleiben gleich. Die Steuerung aus #554 benutzt für jeden Kontakt den örtlichen Winkelweg mit frei wählbarem Beginn. #557 setzt ebenfalls eine passende Startlage voraus. Eine vorgeschriebene, durchgehende Phasensynchronisation oder eine feste Ankunftsregel wäre zusätzliche Information.

In allen 56 Würfeln liegt die obere Grenze über 2,4598. Für ρ = 0,05, 0,10, 1 und 1,5 sind alle drei Pausen strikt positiv. Die Tabelle Wartezeit in Kontakte.json liefert für jede Wahl die zugehörigen Intervalle. Die beiden ersten Werte bestehen sogar alle gleichen späteren Zeitprüfungen. Damit gibt es mindestens zwei Erweiterungen der **identischen archivierten Beobachtungen** mit verschiedenem Gang. Die vollständigen, um unbeobachtete Winkel ergänzten Zustände unterscheiden sich. Ohne die angenommene Zuordnung der drei Kontakte zu diesen Zeitfenstern gilt auch die genannte Obergrenze nicht allgemein.

### Welche Auswirkungen hätte ein anderer Gang?

Bei X bezeichnet Δ den freien Endabstand zur spätesten direkten Vorgängerzeit, B den während der Bewegung variierenden Abstand und T die kumulierte mechanische Dauer einschliesslich des freien Winkelrests. Für sichere Freigabe genügt ρ⁺ T⁺ < B⁻. Bei ρ⁻ T⁻ > Δ⁺ ist selbst das Ende zu spät. Dazwischen bleibt der Fall mit diesen Schranken offen. Für die vier geprüften Werte gibt es keine Grenzfälle.

| Angenommenes ρ | H, eine Periode | H, zwei | 4H, eine | 4H, zwei |
|---|---:|---:|---:|---:|
| 0,05 | 276 | 276 | 276 | 276 |
| 0,10 | 276 | 276 | 276 | 276 |
| 1 | 252 | 252 | 252 | 224 |
| 1,50 | 252 | 0 | 252 | 0 |

Vier der 280 Bereiche scheiden bereits wegen ihrer Reihenfolge aus. Bei den anderen reichen die Zeitfenster für alle Programme sicher aus, falls 0 < ρ ≤ 0,10251 gilt. Über 1,26366 passt keine Doppelperiode. Um ρ = 1 bleiben sämtliche Ja- und Nein-Entscheidungen bei einer Abweichung bis 0,000912 erhalten. Am engsten ist N26, 2054, Eingangsregel, Vorgänger 10 und 23, 4H, zwei Perioden. Das sind konservative Zeitgrenzen. Eine ausreichende Laufzeit garantiert keinen positiven Energiegewinn. Diese Zahlen stammen aus berechneten Fenstern und gehen in keine Eichung ein.

Beim Materialtransport über 10 ist t_X−t₁₀ der Feldabstand auf dem Träger. Bei einem späteren Seitenereignis kann Δ kleiner sein. Die Übertragung eines frühen Gangs auf ein solches Fenster verlangt, dass der Gang fortbesteht, die Uhr beim Eintreffen des letzten Signals abgelesen wird und keine unbekannte Verzögerung hinzukommt. Eine gemessene Transportzeit wäre einzurechnen. Der Seitenzweig ist keine zweite Materialuhr.

## 5 · Lokaler Phasenvergleich auf demselben Weg

Die Adressen 16, 17, 11 und 20 haben am Kontakt 8 je drei Zwischenereignisse. Ihre Koeffizienten sind −8. Ab 9 verschwinden sie aus der aktiven Liste. Die Kontrolle über alle 280 Fortsetzungen findet sie auch bei X in keiner aktiven Schicht. Ihre gespeicherten Impulse sind bei Einheitsträgheit zugleich Winkelgeschwindigkeiten

    Pₐ = 8 w₈ (t₈−tₐ),        dθₐ/ds = Pₐ.

Hier ist w₈ das Feldgewicht. Die vier Winkel laufen unter der Annahme ungestörter Lager frei weiter. Die Ablesungen erfolgen nach Beladung am tatsächlichen Abschluss von 8, dann bei 9 und 10, einschliesslich aller Pausen. Die beiden Paare benutzen je eine Winkeldifferenz und benötigen keine äussere Winkelnullrichtung.

| Ablesung | Gemessene Differenz der Impulse | Aufsummierte Änderung der Winkeldifferenz |
|---|---|---|
| A von 8 bis 9 | Ωₐ = P₁₆−P₁₇, zwischen 0,02665 und 0,02712 | Yₐ = Δ(θ₁₆−θ₁₇) |
| B von 9 bis 10 | Ωᵦ = P₁₁−P₂₀, zwischen 0,00430 und 0,00438 | Yᵦ = Δ(θ₁₁−θ₂₀) |

Unter diesen Voraussetzungen genügen die erste Ablesung und die unabhängig bekannte mechanische Impulsskala für ρₐ = Ωₐ d₉/Yₐ. Die zweite Ablesung prüft ρᵦ = Ωᵦ d₁₀/Yᵦ. Der Leser fixiert das erste Intervall vor Öffnung des zweiten Pakets. Er prüft die Laufkennung und das gemeinsame Zustandssiegel an 9. Diese Kennungen kontrollieren die Zuordnung. Die physische Gleichzeitigkeit der Anzeigen können sie nicht beweisen. Ein fehlendes Y ergibt keinen Eichwert. Ein Winkelrest allein lässt mehrere Möglichkeiten Y+2πk zu. Die vollständigen Umdrehungen sind mitzuzählen.

**Geteilte Skala.** Beide Impulse enthalten denselben Faktor 8w₈. Bei identischer Trägheit und Übersetzung gilt

    ρₐ/ρᵦ = [(t₁₇−t₁₆)/(t₂₀−t₁₁)] · (d₉/d₁₀) · (Yᵦ/Yₐ).

Dieser Gangvergleich kürzt den gemeinsamen Faktor heraus. Für den absoluten Wert kann ein gemeinsamer Fehler beider Impulsanzeigen unbemerkt bleiben. Daher muss die mechanische Norm separat gesichert werden. Die reale Ablesung soll die bewegten Winkel und den mechanischen Impuls messen. Aus der X6-Zeit erzeugte Winkel hätten keinen unabhängigen Beweiswert.

### Rechnerische Prüfung des Lesers

Auf jeder der 1 512 Rasterfolgen erzeugt ein separater Test die fehlenden Winkel zu drei vorgegebenen Gängen. Jeder gemeldete Unterschied von Zeit, Impuls und Phase hat eine erlaubte absolute Abweichung von 10⁻⁸ in der jeweiligen Modelleinheit. Die Phase wird in Radiant gezählt. Die Abweichung gilt für die gesamte Differenz. Bei zwei einzeln gerundeten Anzeigen ist das Fehlerbudget aufzuteilen. Mit positiven Intervallen ergeben die jeweils unteren Faktoren und der obere Nenner die Untergrenze, die umgekehrte Wahl die Obergrenze.

Alle 4 536 simulierten Paare enthalten den vorgegebenen Gang in beiden Intervallen. Eine Änderung um +1 % nur im zweiten Abschnitt wird 4 536 Mal verworfen. Ein gemeinsamer Fehler von +1 % in beiden Impulsanzeigen bleibt in allen Fällen im Vergleich der Paare verborgen. Die Tests ohne Phasen liefern 1 512 Mal keinen Wert. Diese Zahlen sind deterministische Prüfungen mit wiederverwendeten Präfixen und keine unabhängigen statistischen Stichproben.

Eine konservative Fehlerschranke gilt auch zwischen den Rasterpunkten. Bei Schritt ε = 10⁻⁸ liegt jedes Ende des ausgegebenen Messintervalls höchstens 2ε vom wahren Eingangswert entfernt. Für die Minima von Ω und d sowie Y = Ωd/ρ setze eₓ = 2ε/x_min. Dann liegt der Quotient aus angezeigtem und wahrem Gang im Intervall

    [(1−eΩ)(1−ed)/(1+eY), (1+eΩ)(1+ed)/(1−eY)].

Bei ρ = 1 beträgt die relative Unsicherheit weniger als 1,56 · 10⁻⁶ für A und 9,39 · 10⁻⁶ für B. Bei allen drei simulierten Gängen bleiben mit diesen Schranken je 1 104 Fensterentscheidungen unverändert. Die Rechnung setzt eine gesicherte Skala, ungestörte Rotoren und synchrone Ablesungen voraus.

## 6 · Kontrolle mit dem Vorratsrad ohne vorgegebenen Gang

Als Reaktion auf den gemeinsamen Skalenfehler wurde ein zusätzlicher Versuch getrennt geplant. Der relative Winkel φ der Vorratsräder wird auch während des Freilaufs fortlaufend gezählt. Man misst den positiven Radimpuls q an den vier Abschnittsgrenzen und drei Winkelmitten des Kontakts. Für jeden Abschnitt folgt aus der quadratischen Form von q² in Abschnitt 2

    ω² = 4qₘ² − 2(qₗ²+qᵣ²).

Daraus berechnet der Radleser die aktive Dauer. Die freien Winkelwege F₋ und F₊ zwischen den Ereignisabschlüssen und dem Kontaktbeginn bzw. Kontaktende kommen mit ihren jeweiligen konstanten Geschwindigkeiten hinzu.

    Sᵢ = F₋/q₀ + Tᵢ + F₊/q₃,        ρ_rad = dᵢ/Sᵢ.

Das Verfahren erfordert einen vollständigen Dreiphasenkontakt im Fenster. Der Radleser benötigt keine Anzeige der vier Zeitrotoren, kein späteres X und keinen angenommenen Wert von ρ. Er verwendet die bekannte Trägheit der Vorratsräder und das Dreiphasengesetz. Die Messung von q muss eine eigene mechanische Norm haben. Die Bestimmung von q aus einer Ableitung nach t wäre zirkulär. Eine gemeinsame Fehlskalierung sämtlicher mechanischer Kanäle oder der Feldablesung bleibt auch hier eine Grenze.

**Mechanik zuerst.** Im Ergänzungstest sind nur die freien Winkelwege vor und nach dem Kontakt eingestellt. Die Paare sind (0,0), (1,2), (2,1), (0,7) und (7,0) in Radiant. Sie schliessen Wege über eine volle Umdrehung ein. Der Erzeuger berechnet die sieben q-Werte aus der Energie und die Phase des freien Zeitrotorpaars aus der mechanischen Gesamtdauer. Erst bei der Auswertung wird mit dem X6-Abstand verglichen. Jedes Fenster wird separat untersucht. Ein einziges gemeinsames ρ für mehrere solcher frei gewählten Winkelprogramme wird dabei nicht erzwungen.

Die 1 512 Wege liefern mit zwei Fenstern und fünf Einstellungen 15 120 Vergleiche. Beide Leser schliessen den jeweiligen Modellwert ein. Der grösste relative Fehler der Radintervallgrenzen liegt unter 2,56 · 10⁻⁸. Eine um 1 % zu grosse Impulsanzeige des Zeitrotorpaars trennt sich in jedem Fall vom richtig skalierten Radintervall.

**Beispiel.** N26, 2042, feste Quelle, verschwindenden Lasten, von 8 bis 9 und freie Winkel 1 und 2. Der Radleser liefert 1,24411919 bis 1,24411924, das Zeitrotorpaar 1,24411785 bis 1,24411995. Mit dem eingebauten Fehler ergibt das Paar 1,25655930 bis 1,25656142. Diese Werte gehören zum zusätzlich programmierten Versuch. Andere freie Winkel auf demselben archivierten Präfix ergeben andere Werte.

## 7 · Entscheidender nächster Versuch

Beim nächsten Vorwärtslauf die Kennung des Materialträgers und die Zeit- und Impulsanzeigen zusammen mit den fortlaufenden Winkeln sichern. A wird am Ende von 8 gestartet und am Ende von 9 ausgelesen. Die sieben Radproben und beide freien Winkelwege gehören zum selben Fenster. Erst nach Fixierung beider Ergebnisse wird B von 9 bis 10 geprüft. Bei verschiedenen Schätzungen sind die Norm der Impulse, die Reibung, der Zeitpunkt der Beladung und die Synchronisation getrennt zu kontrollieren. Die hier berechnete Ablesung ist ideal und rückwirkungsfrei. Ein physischer Leser müsste seine Energie und seinen Impuls im selben Zustand bilanzieren.

Der Befund betrifft die Uhr des erweiterten Modells. Eine eigenständige Identifikation der X6-Anzeige mit der Staubeigenzeit und die gemeinsame unabhängige Auswertung von Masse, Eigenzeit und Arealradius bleiben offen. Aus den Fensterzahlen folgt keine P3-Freigabe.

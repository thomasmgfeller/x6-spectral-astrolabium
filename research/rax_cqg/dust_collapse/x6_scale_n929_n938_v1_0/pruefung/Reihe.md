# N930–N932 · Unabhängiger Nachweis über die Energienorm

[Prüfplan](Pruefplan.md) · [Rechnung](reihe.py) · [Daten](reihe.json) · [Vorstufe](vorstufe.py) · [Erste Übertragung](vergleich.py)

Die Taylorrechnung mit Intervallableitungen für die belastete Vorstufe und der monotone Dissipationsvergleich für A und B aus [#696](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/696) liefern die Eingangshüllen dieses Wegs. Die beiden weiteren Federfolger müssen in den dort zugelassenen Lasten Platz finden. Die anschliessende elastische Bewegung wird durch ein Matrixpolynom mit rationalem Rest und eine Störungsschranke über die volle Parameterbox geprüft. Alle Ausgaben sind nach aussen gerundet. Quadratwurzeln in Obergrenzen werden durch ganzzahlige Wurzel und einen Zuschlag von einer Einheit der letzten Stelle eingeschlossen.

## Zeit ab dem wirklichen Ende an B

Seien ε = 10⁻⁶, η = 10⁻⁵, ℓ = 5·10⁻⁸, H = 0,010, r = 0,05. Bis zum ersten möglichen Austritt aus dem Budget für die Rotorlasten liegen die Drehgeschwindigkeiten zwischen w = 9,94 und W = 10,001. Bei einer Folgerbeschleunigung im Betrag bis ε bleiben Geschwindigkeit und Winkel unter den Schranken V = η+Hε und P = ε+HV. Für jeden neuen Folger gilt

    F ≤ 10⁻⁴(WH + 2ε + rP − 0,099340) ≤ 6,720551·10⁻⁸.

Folglich ist rF < ε. Die Summe der bisherigen Momente am ersten Rotor samt beiden neuen Beiträgen liegt im Betrag unter 1,124527·10⁻⁵, am zweiten unverändert unter 5,003·10⁻⁶. Die neuen Momente wirken bremsend. Die strikten Abschätzungen gegen 2·10⁻⁵ und 10⁻⁵ schliessen einen ersten Austritt aus. Die beiden zusätzlichen kinetischen und Federenergien bleiben zusammen unter V² plus dem Quadrat der Momentgrenze geteilt durch 10⁻⁴. Das feste Gehäuse nimmt die verbleibenden Anteile 1−r der Momente auf.

Die Federkompression ist streng wachsend, da w−rV positiv ist. An der Marke M liegt der Durchgangswinkel bei M+10⁻⁷ mit Fehler höchstens d = ε+rP+5·10⁻⁸. Für die absolute Untergrenze der Zeit wird der kleinste Winkelabstand vom gestörten Start durch W geteilt, für die Obergrenze der grösste Abstand durch w, danach kommt bis ℓ Nachlauf hinzu.

Für den Abstand zweier Marken auf demselben Rotor entfällt der gemeinsame Startwinkel. Von jeder der beiden früheren Ausschaltmarken bis zur neuen Einschaltmarke beträgt der Nennabstand D = 0,001328. Die nachstehende Abschätzung gilt also auch für die später schaltende der beiden. Für den Beginn des Speicherintervalls zählt zusätzlich der unabhängige Nachlauf ab dieser späteren Abschaltung.

    (D−2d)/W − 2ℓ ≤ t_ein−T ≤ (D+2d)/w + ℓ.

Die Kontaktzeit τ wird gleichartig mit D = 0,000045 eingeschlossen. Die untere Grenze enthält dabei nur einen Abzug ℓ. Die beiden absoluten Zeiten müssen nicht unabhängig variiert werden, weil dieselbe Rotorbahn beide Ereignisse erzeugt.

| Abschnitt | Einschluss in Modellzeit |
|---|---|
| Speicherung vor erstem Kontakt | 0,0001324657 bis 0,0001338740 |
| Kontakt | 0,00000422857 bis 0,00000479950 |
| Ablösung und Nachlauf an C | 0,0099373057 bis 0,0099988128 |

Zwischen T und dem Kontakt bleibt u₂ exakt erhalten. Die innere Lage von B darf driften. Die frühere UND-Freigabe an A und die idealen Schalter aus dem Plan werden vorausgesetzt. T dient nur der Abstandsprüfung und wird dem Schalter nicht übermittelt.

## Ein Polynom um eine einzige Referenzmatrix

Sei p die positive Wurzel aus 2k/m. Durch Quadrieren gilt 493 < p < 497. Für den Vektor X = (s u₂, u₃, p h) und den Anteil z der durchlaufenen Pulsdauer folgt unmittelbar

    dX/dz = G X,   G X = (−A X₃, B X₃, A X₁−B X₂),
    A = τap,   B = τbp,   0 ≤ z ≤ 1.

Die Buchstaben A und B in dieser Gleichung sind Matrixparameter. Wegen Gᵀ = −G ist exp(zG) orthogonal. Die quadrierte Norm von X multipliziert mit m/4 ist die Summe beider Relativenergien und der Federenergie. Die Operatornorm von G ist die Wurzel aus A²+B², denn das Quadrat der Norm von GX ist (A²+B²) mal dem Quadrat der Norm von X abzüglich (B X₁+A X₂)².

Die Referenz G₀ verwendet A = B = 2,2275, berechnet aus 4,5·10⁻⁶ · 1000 · 495. Für die erste Spalte werden 28 Matrixprodukte mit jeweils anschliessender Division durch den laufenden Index aufsummiert, beginnend mit e₁. Der Fehler in der Norm ist höchstens ‖G₀‖²⁹/29! nach dem Integralrest, weil exp(zG₀) eine Isometrie ist. Er bleibt unter 3,2·10⁻¹⁷. Die Distanz von exp(G₀)e₁ zu e₂ liegt einschliesslich dieses Rests unter 0,006059.

Die Ableitung von exp((1−z)G) exp(zG₀) ist exp((1−z)G)(G₀−G)exp(zG₀). Integration und Normerhaltung ergeben

    ‖exp(G)−exp(G₀)‖ ≤ ‖G−G₀‖ ≤ √2 max(|τ_min·995·493−2,2275|, |τ_max·1005·497−2,2275|).

Für R = exp(G) ist damit ‖R e₁−e₂‖ ≤ ρ < 0,246160. Weil beide Vektoren Norm eins haben, gilt **R₂₁ ≥ 1−ρ²/2**. Wegen der Norm eins der zweiten Zeile ist die gemeinsame Norm von R₂₂ und R₂₃ höchstens ρ. So folgt ohne Berechnung der genauen Schwingungsphase

    u₃(nachher) = R₂₁ s u₂(vorher) + Fehler
    0,9697026 ≤ R₂₁ ≤ 1
    |Fehler| ≤ ρ √((2η)²+(497ε)²) < 0,000122441.

Der Fehler umfasst die beliebige Anfangsrichtung der beiden C-Geschwindigkeiten und den unabhängigen Resthub der festgehaltenen Feder. Das Ausschalten bewahrt den Endhub und die Energie. Auch während des gesamten Nachlaufs bleiben die Geschwindigkeiten erhalten.

## Vollständiger Weg und Grenzen

Die Normschranke N aus maximalem B-Tempo in Relativkoordinaten, 2η und 497ε beträgt höchstens 0,010122229. Sie gilt auch bei unterbrochenem Zweig. Damit sind auf dem ganzen Puls |h| ≤ N/493 < 0,000020532 und die Kraft je Körper höchstens 1005 k_max N/493 < 2,541·10⁻⁷. Die Relativenergien samt Feder bleiben zusammen unter 2,562·10⁻¹⁵. Nach dem Puls laufen B und C frei. Die vier Einzelgeschwindigkeiten ändern sich je Paar entgegengesetzt. Beide Mittengeschwindigkeiten bleiben also unverändert, auch beim Kreuzen. In der N923-Vorstufe ist der Betrag an B nach dem ersten Übertragungsweg durch (4,02+η+Restschlupf)/2 beschränkt. Während der viskosen Annäherung liegt die jeweilige B-Geschwindigkeit zwischen Anfangs- und Endwert. Auch nach Addition von N/2 zur Mittenschranke bleibt der Betrag unter 4. Dies reicht für den Einzelweg ε+4H < 0,041, unabhängig von der gemeinsamen Drift.

Ab T bis H ist |q₂| durch die B-Eingangshülle plus N(H−T_min) beschränkt, insgesamt unter 4,888·10⁻⁶. Für C gilt bis einschliesslich Übergabe und Nachlauf

    |q₃| ≤ 2(ε+Hη) + N(τ_max+ℓ) < 2,249088·10⁻⁶.

Diese Lageschranke gilt gleichzeitig mit den nachfolgenden Geschwindigkeitsgrenzen. Die Berechnung benutzt den vorausgesetzten stufenlosen, masselosen Differenzabgriff auf getrennten Führungen mit frei wählbarer Eingriffsposition. Hub und Körperlagen bleiben erhalten. Die Grenzen setzen keine Synchronisation zweier unabhängig verzögerter Einzelkupplungen voraus. Das Modell enthält nur eine Kupplung für den Zweig.

## Einzelfälle, Kontrollen und Reserven

Die Tabelle cases.routes enthält alle 55 Matrizen und je 84 Tripel der neun Kantenpositionen in lexikographischer Reihenfolge. Ein Strich bedeutet ausgeschlossen. Die Ziffer bezeichnet das Profil als Zahl gemeinsamer Ecken. Die Zuordnung aus den Häufigkeiten wird neu erzeugt und gegen die Routen der Vergleichsrechnung geprüft. Für jede anwendbare Auswahl liefert die belastete Y-Hülle die Richtung für C frei bzw. für die vier Vorgaben. Die neutralen und aktiven Bereiche bestimmen die Senderklasse, bevor das Ergebnis mit dem erwarteten Ziel verglichen wird. Die Tabelle mechanics.branches indexiert nach Quellrichtung, erster und zweiter Verdrahtung. Verdrahtung 1 bedeutet direkt, 0 unterbrochen und −1 gekreuzt.

Bei 296 × 5 × 3 × 3 = 13320 Kombinationen sind 8584 neutral und je 2368 positiv bzw. negativ. Die freien direkten Antworten teilen sich in 232 Nein und 64 Ja. Im aktiven Fall ergibt die zweite Rechnung gerichtet 0,009467919 bis 0,010122229. Für Null gilt |u₃| ≤ 0,000332441. Die kleinste Geschwindigkeitsreserve übersteigt 0,0001679. Ein am ersten Anschluss unterbrochenes Signal bleibt neutral. Bei Unterbruch des zweiten Wegs bleibt C im freien Bereich |u₃| ≤ 0,00002. Jede einzelne Kreuzung kehrt die aktive Orientierung um, zwei Kreuzungen heben sich auf. Die Parameter, Federstarts und Schalter können in allen Kontrollen gleich bleiben, weil die Hüllen jede einzelne feste Wahl einschliessen. Bei identischer Vorgeschichte hinter Z und gleichen lokalen Zuständen bestimmt die eindeutige Bewegung dieselbe Ausgabe. Die Zuordnung der Fälle gehört nur zum Prüfer.

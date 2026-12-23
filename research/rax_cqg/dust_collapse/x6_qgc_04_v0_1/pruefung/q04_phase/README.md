# X6-QGC-04 · Externe Prüfung der Phasenrichtung und des Übertrags

**Stand 23.12.2026 · Rechenstudie · Hardware NOT_RUN · Integration NOT_READY · CST-DUST P3 HOLD**

Die 5 mrad aus X6-QGC-03 sind ein Entwurfsziel. Im Beispiel bleiben nach 3,760756 mrad für die Phasenbestimmung **1,239244 mrad für den Modenübertrag bei 810 nm**. Die Zahlen beruhen auf zusätzlichen, unbestätigten Anforderungen. Die Referenz könnte scheitern, obwohl der Pilot seine Sollwerte anzeigt.

## Unabhängige Bezugsfläche

Das Vorzeichen ist durch die Konvention D(φ) = diag(1, exp(iφ)) und den Tausch zwischen BD1 und BD2 festgelegt. Vor Wmix gilt im idealen Zentrum (H,V) = (s exp(iφ),1)/√2 für den einzeln bekannten Zweig s = ±1. Der interne Pilot an der Abzweigung erhält x = s cos φ und y = −s sin φ. Seine Anzeige atan2(−s y,s x) bleibt unverändert, wenn sich das Vorzeichen der tatsächlichen Phase und zugleich der Y-Kanal umkehren.

Eine separate Kalibrierung nutzt zeitlich getrenntes, kohärentes Referenzlicht mit gleicher Eingangsprojektion. Die folgende Diagnose bezieht sich auf den durchgehenden Weg hinter der Abzweigung unmittelbar vor Wmix. Im Kalibrierzustand projiziert ein eigener Referenzanalysator nach einer bekannten relativen Verzögerung des **H-Anteils** auf die beiden linearen Diagonalen. Die positive Richtung nach dem Tausch entspricht einer positiven Verzögerung des V-Wegs vor dem Tausch. Die Referenz darf weder dieselbe Phasenplatte als Normal noch dieselbe Quadraturauswertung, Nullpunktdatei oder Kanalzuordnung wie der Eigenpilot benutzen. Sie braucht einen unabhängig rückgeführten positiven optischen Weg, den dokumentierten Nullpunkt, die tatsächliche Frequenz und eine unabhängige Zuordnung beider linearen Ports. Ein gemeinsamer, falsch beschrifteter Phasensinn bleibt prinzipiell unsichtbar.

Für H′ = exp(iδ) H liefern die beiden gleichzeitigen Intensitäten |H′±V|²/2 nach separater Korrektur von Hintergrund, Verstärkung und Nichtlinearität

    dδ = (I+ − I−)/(I+ + I−) = s R cos(φ+δ) + b ,
    z = s [(d₀ − dπ) + i(d₃π/₂ − dπ/₂)]/2 ,
    φext = arg z .

R ist der reale Kontrast. Ein konstanter additiver Offset b der normierten Anzeige fällt heraus. Eine wechselnde Null, ungleiche Moden oder unstabile Normierung müssen im Fehlerbudget stehen. Die vier Schritte in radiometrisch gleichwertigen Fenstern umfassen 0, π/2, π, 3π/2. Das Signal muss über alle Schritte hinreichend stabil bleiben. Bei |z| unter 0,90, undefiniertem Nenner, Sättigung, ungesicherter Bezugsfläche oder einzeln gesperrtem Weg gibt es keine freigegebene Phasenaussage. Die physische Referenz erfordert eigene, qualifizierte lineare Empfänger. Sie benutzt keine Bestätigungsklicks an O0 oder O1.

**Blindkontrolle.** Zusätzlich einen unabhängig signierten positiven Schritt am V-Weg vor dem Tausch im Kalibrierplan vorsehen. Der geschätzte Winkel muss im entfalteten lokalen Intervall mitsteigen. Bei +π/2 verbirgt die gemeinsame Konjugation von Stellglied und Eigenpilot π rad Fehler gegenüber der externen Analyse. Wird die externe Schrittfolge ebenfalls konjugiert, stimmen die Anzeigen wieder überein. Auch der Fehler 0,010 sin(2φ) rad ist bei allen vier Kardinalpunkten null und bei 45° bereits 10 mrad gross. Daher sind Zwischenstellungen, vertauschte Zuordnungen, beide Eingangsvorzeichen und Annäherungen aus beiden Richtungen notwendig. Ein endliches Raster allein belegt keine Glattheit.

## Kalibrieren und danach verriegeln

1. Vor jeder Bestätigung mit eigener Referenz Polarisation, Vorzeichen, Kanalzuordnung, Stellraster, Richtung, Temperaturbereich und Gültigkeitszeit festlegen. Die Einstellung des internen Monitors aus einem **separaten** Kalibrierdatensatz bestimmen. Die unabhängige Kontrollserie darf die Kalibrierung nur akzeptieren oder sperren.
2. Am nominellen 810-nm-Punkt eine Pilotmessung auf die Bezugszeit jeder externen Vergleichsgruppe legen. Den Betrag der kreisförmigen Differenz zwischen angezeigtem Pilot und externer Phase messen. Ein Zielwert von höchstens 0,250 mrad wird nur dort gefordert, wo beide dieselbe Phase desselben Modus an derselben Bezugszeit vergleichen. Zusätzliche Abweichungen des Ausgangsmodus separat ausweisen. Einen möglichen Drift- oder Einstellungswechsel der Beziehung zwischen Pilot und durchgehendem Weg bis zur Bestätigung eigenständig begrenzen. Beispielsweise ergeben die Summe aus Winkelabstand zum nächsten Prüfpunkt mal unabhängig belegter Steigung, zeitlicher Änderung bis zum nächsten Bezug und Wiederkehrfehler zusammen höchstens die dafür vorgesehenen 0,200 mrad.
3. Beiden Rändern jedes offenen Signalblocks denselben vorab festgelegten Zweig und dieselbe verriegelte Phase zuordnen. Regelung mit Pluspilot vor der Wahl des Mischzweigs. Im Beispiel muss die vorangehende Konvergenzschwelle des QGC-02-Entwurfs an die engere Randgrenze angepasst werden. Ein gemischter Mittelwert trägt keine steuerbare Phase. Geprüfte Dunkeltrennung, Schaltzeiten und unabhängiger Schutz sind vor einem realen Versuch erforderlich. Nachpilot ausschliesslich zum Veto. Masken H und V besitzen bei idealer Sperrung keinen Phasenzeiger. Auch eine schwache Resttransmission rechtfertigt dort keine Nachregelung.
4. Referenzdaten, Winkel, Spektren, Herkunft der unabhängigen Normale, Abbruchbedingungen und Zeitgrenzen vorab binden. Bei fehlender Qualifikation NOT_READY. Bei Bruch der Bedingungen im Lauf Serie als ungültig protokollieren, Rohdaten vollständig behalten und keine stillen Wiederholungen oder nachträgliche Korrektur mit den Bestätigungsdaten zulassen.

## Rechenbeispiel für die Mittenphase

Seien die Koordinatenmittel idealisierte Mittel unabhängiger ±1-Beiträge innerhalb eines vorab definierten Fensters. Das bedingt auf den bisherigen Verlauf zulässige Modell braucht gültige Zählstatistik bzw. äquivalente, unabhängig nachgewiesene Rauschgrenzen. Die Zahl der ADC-Abtastungen allein belegt dies nicht. Ein Konfidenzradius folgt aus Hoeffding und Vereinigung über M Fenster mit jeweils k Koordinaten.

    ε = √(2 ln(2kM/α) / n)

Bei einer gemessenen Zeigerlänge ≥ 0,90 und komponentenweisem Gesamtfehler a ist die Phasendifferenz höchstens asin(√2 a / 0,90). Die Referenz verwendet zwei Differenzen geteilt durch zwei. Jede erbt höchstens denselben maximalen Fehler wie ein Einzelwert.

| Messung | M | k | n mindestens je Koordinate | α | statistischer Komponentenfehler ε |
|---|---:|---:|---:|---:|---:|
| Eigenpilot | 100 000 | 2 | 10⁹ | 0,0005 | 0,000202486 |
| Externe Vierergruppe | 9 216 | 4 | 10¹⁰ | 0,00025 | 0,000062454 |

Die externe Messung berücksichtigt drei weitere Beiträge je Komponente. Die absolute Schrittunsicherheit einschliesslich der unabhängigen Null beträgt höchstens 0,100 mrad, die Phasenänderung gegenüber dem gemeinsamen Referenzzeitpunkt höchstens 0,050 mrad und die weiteren Fehler der normierten Differenz höchstens 0,000050. Die ersten beiden Beiträge gehen im Bogenmass ein, da |cos′| ≤ 1. Die Schrittgrenze entspricht bei 810 nm nur **12,89 pm optischer Wegunsicherheit**. Sie ist insbesondere durch die Nennretardanz einer λ/300-Platte allein nicht gedeckt. Bei 0,020 rad/s dürfte der grösste zeitliche Abstand zum gemeinsamen Referenzzeitpunkt 2,5 ms betragen, falls die Geschwindigkeitsgrenze auch für die Kalibrierung gilt. Andernfalls ist die Sequenz separat zu qualifizieren.

| Anteil | mrad |
|---|---:|
| Angezeigter Abstand der beiden Randpiloten vom Ziel, jeweils höchstens | 1,000000 |
| Pilotstatistik im Lauf | 0,318175 |
| Pilotstatistik beim externen Vergleich | 0,318175 |
| Beobachtete maximale Abweichung Pilot gegen externe Referenz | 0,250000 |
| Externe Fehler einschliesslich Null, Schritten, Drift der Vierergruppe, Detektoren und Statistik | 0,412406 |
| Veränderung der kalibrierten Beziehung durch Stellung, Zeit und Wiederkehr | 0,200000 |
| Schaltbedingte Phasenänderung Pilot zu Signal | 0,250000 |
| Bewegung bei 0,020 rad/s während 50,6 ms | 1,012000 |
| Summe aus ungerundeten Werten, aufgerundet | **3,760756** |
| Bei zusätzlich 1 mrad Modenübertrag | **4,760756** |

Die Pilotstatistik steht zweimal in der Summe, weil die reale Phase des Vergleichspiloten und jene des Laufpiloten jeweils von ihrer Ablesung abweichen dürfen. Beide Ablesungen sind durch dasselbe simultane α abgedeckt. Die Summe folgt aus der Dreiecksungleichung für kreisförmige Abstände. Achsenfehler der Referenz sind nur insoweit enthalten, als die äquivalenten normierten Anzeigefehler und Nullgrenzen nachgewiesen sind. Die Phasenwirkung der drei gemeinsamen Platten im Referenzmodus bei der Mittenfrequenz ist bereits in der gemessenen Phase enthalten. Ein zusätzlicher ungeschmälerter Ansatz ihrer gesamten Phasengrenze würde sie doppelt zählen. Restliche Amplitudenfehler, Analyseplatten nach Wmix, spektrale Umgewichtung und Detektoren bleiben eigene Prüfungen. Die hier berechnete Statistik kostet zusammen höchstens 0,00075 Fehlerwahrscheinlichkeit unter den genannten Annahmen. Sie deckt weder weitere Kalibrierfehler noch Bestätigungstests ab.

**Zeitgrenze.** Das Beispiel 1 ms Pilot, 4,5 ms Dunkelzeit, 90 ms Signal, 4,5 ms Dunkelzeit, 1 ms Pilot ergibt höchstens 50 ms bis zum näheren Pilotzentrum. Hinzu kommen 0,5 ms halbe Integration und 0,1 ms relative Zeitunsicherheit. Bei 1 mrad Modenübertrag genügt eine unabhängig belegte maximale Steigung von höchstens 0,024728 rad/s. Die frühere Annahme 0,1 rad/s liesse bei unverändertem statistischem Budget nur rund 13,82 ms Signalzeit übrig. Mehr Fenster erfordern eine neue simultane Statistik. Der Puls 0,010 sin²(πt/90 ms) rad im Signalintervall zeigt an beiden Rändern null und im Inneren 10 mrad. Die Endpunkte können die erforderliche Bewegungsschranke nicht belegen.

**Kapazität.** Als Stressfall werden die 1 500 früheren Blöcke achtfach und die acht offenen Zellen der gemeinsamen Gegenprobe mit je höchstens 153 Signalblöcken geplant. Bei sechs Pilotfenstern pro offenem Block sind das 79 344. Selbst mit einer weiteren Pilotablesung je externer Gruppe bleiben es höchstens 88 560. Zusätzliche offene Kontrollen müssen im Rest enthalten sein. Bei der gemeinsamen Diagnose bleiben die Sollzahlen 135 000 bzw. 108 000 geeignete B− je Zelle fest. Die ersten zugelassenen B− bis zum Soll zählen, weitere Rohdaten separat aufbewahren. Höchstens 153 offene bzw. 123 Einzelwegfenster sind eine mögliche vorgängige Zeitgrenze. Bei unabhängigen Poisson-Beiträgen von im Mittel 900 je Fenster liefert Σ exp(−μ+n+n ln(μ/n)) über die 24 Zellen eine Unterbelegungswahrscheinlichkeit unter 2,15·10⁻¹¹. Hier ist μ der Mittelwert aller zugelassenen Fenster einer Zelle, n deren Soll. Ein Defizit führt zum Abbruch. Es besteht kein realer Nachweis der Rate.

## Spektraler Vergleich

Für das Signal mit bestätigter Modenprojektion muss die **relative** Phase über der Frequenz bekannt sein. Sei T(f) = exp(i[θ(f)−θ(0)]) die Änderung der vollständigen Phase relativ zur eigenen Mittenphase. Die beobachtete spektrale Form muss zum realen Partnerfilter, zum ausgewählten Zustand und zur jeweiligen Ausgangsmode passen. Die komplexe Abweichung der gemessenen Differenz zweier Phasen von der wahren beträgt höchstens 2 sin(U_R) mit U_R = 0,4124059 mrad, weil beide Ablesungen beitragen. Zusätzlich erlauben wir in diesem Szenario 0,000100 im komplexen Betrag für Änderungen des relativen Übertrags zwischen Kalibrierung und Versuch. Diese Anforderung bezieht sich auf die Form über die Frequenz und kommt zur Mittenphase hinzu. Ein heller Flächenpilot belegt sie nicht.

Mit Schritt h, geschätzten Hutfunktionsgewichten A_j, summiertem absolutem Gewichtsfehler ≤ 0,00005, äusserer Masse ρ und unabhängig begrenztem M ≥ sup |T″| folgt die [Interpolationsschranke von X6-QGC-03](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bbb4f2bc46828e608df1803b5787520801c6fe03/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/q03_spektrum/README.md).

    |1−Γ| ≤ |Σ A_j (T̂_j−1)| + M h²/8 + 2 sin(U_R) + 0,000100 + 2·0,00005 + 2ρ .

Die idealen synthetischen Stützwerte von QGC-03, 3-nm-Filter, 0,05 ps und 0,005 ps² geben folgende obere Grenzen. Das reale Experiment müsste den ersten Term aus separat aufgenommenen Referenzspektren ersetzen. Diese Zahlen sind keine Garantie, dass jede verrauschte Realisierung dieselbe Schranke liefern wird.

| Punkte | Bereich in THz | Obere Grenze | Vergleich mit sin(0,003) |
|---:|---:|---:|---|
| 33 | ±1,0 | 0,003552803 | offen |
| 65 | ±1,5 | 0,003083577 | offen |
| 129 | ±1,5 | 0,002966517 | im Szenario erfüllt |

Die letzte Grenze entspricht maximal 0,14833 Prozentpunkten im idealen, gleich gewichteten Interferenzmodell. Die quadratische Modellphase hat hier M ≈ 0,421482 THz⁻² und ρ ≈ 0,000002428. Diese Werte sind für das reale Gerät zu belegen. Das Beispiel behandelt die Frequenzabhängigkeit reiner Phasen. Verminderte Kohärenz und frequenzabhängige Polarisation, Modenüberlagerung oder Amplituden erfordern einen komplexen Übertrag einschliesslich der Beträge oder weitere Fehlergrenzen. Raster und Kanalzahl müssen in das gemeinsame Kontingent passen.

## Belegung des Messrasters

Aus dem ursprünglichen Einstellprofil von X6-QGC-02 folgen elf eindeutige Kombinationen. Zu 0°, 45°, 90°, 135° und 180° gehören jeweils beide Vorzeichen, zur zusätzlichen Kontrolle bei 270° ausschliesslich der Pluszweig. Die beiden Einstellungen 12 und 14 teilen diese letzte Kombination. Die folgenden Anzahlen setzen voraus, dass der nachfolgende Wechsel der Analyse für festgehaltene rückprojizierte Moden keine weitere Unterscheidung erfordert.

| Zuordnung je Vierergruppe | Anzahl |
|---|---:|
| 11 Kombinationen × 2 Anfahrrichtungen × 3 Projektionen × 129 Frequenzen | 8 514 |
| 11 Kombinationen × 2 Anfahrrichtungen × (9 symmetrische Projektionen und 2 Ausgangsmoden) bei der Mittenfrequenz | 242 |
| Restkontingent für unabhängige Blind- und Nullkontrollen | 460 |
| Maximal zulässige Gruppen | 9 216 |

Die drei spektralen Projektionen sind die externe Bezugsmode und die zwei separat vor der Analyse rekonstruierten Ausgangsmoden. Die 242 zusätzlichen Kontrollen dienen der räumlichen Gegenprüfung. Jede Gruppe erhält höchstens eine zusätzliche Pilotablesung. Unterschiedliche rückprojizierte Moden je Analysestellung oder weitere Kalibriergruppen erfordern eine neue Zählung und Fehlerrechnung. Lern- und Kontrollserien sind zu trennen. Die Gültigkeit der unabhängigen Referenznormale wird nicht aus diesen 9 216 Gruppen selbst abgeleitet.

## Reproduktion und Einordnung

Mit Python 3.12 im Ordner `python3 -IBS referenz.py` ausführen. Die Ausgabe muss mit [Lauf.txt](Lauf.txt) übereinstimmen. Optional vergleicht `--repo PFAD` acht eingebettete Quelldateien zusätzlich bytegenau mit [X6-QGC-02](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bbb4f2bc46828e608df1803b5787520801c6fe03/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/q02_stabil) und [X6-QGC-03](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bbb4f2bc46828e608df1803b5787520801c6fe03/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung). Die eingebetteten früheren Programme sind unverändert. Die externe Vier-Schritt-Gleichung und die Budgets sind eigene bedingte Entwurfsrechnungen.

Methodischer Hintergrund zur [Kalibrierung der Phasenschritte](https://pubmed.ncbi.nlm.nih.gov/11059603/), zu [Quadraturfehlern](https://opg.optica.org/ao/abstract.cfm?uri=ao-20-19-3382) und zur [Vier-Schritt-Analyse](https://www.mdpi.com/2304-6732/12/7/722). Die Arbeiten belegen keine hier angesetzten Gerätegrenzen.

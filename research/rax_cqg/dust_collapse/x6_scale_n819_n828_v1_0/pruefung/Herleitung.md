# Zwei Kontakte und ein gemeinsamer Empfänger

30.12.2026 · X6-SCALE N819–N828 · Variante II, Λ = 0 vorgegeben · P3 HOLD

[Prüfplan](Pruefplan.md) · [Vorarbeiten und Archive](Referenzen.md) · [Fachprüfung](Fachpruefung.md) · [Unabhängige Nachrechnung](Kontrolle.md) · [Entscheidung](N823.md)

## N819 · Was muss derselbe Empfänger unterscheiden?

N813 untersuchte die Antwort der Kontakte selbst. In der dortigen Ordnung hat kein Ort zwei Kontakte in seiner Vergangenheit. Hier wird für jeden Test **ein** Z in deren gemeinsamer Zukunft angesetzt. Die Frage ist, ob die bestehenden stationären Gleichungen zwei unterschiedliche lokale Wertepaare (tZ,wZ) für unterschiedliche Überlappungen bei derselben Anschlussvorschrift erlauben. Die Eingabe ist eine mathematische Erweiterung. Es wird keine Entstehungsregel vorausgesetzt.

Zwei identische 99er-Stämme tragen je drei Zweigenden r. Die 3×3-Matrix mit Randsummen drei zählt neun maximale Kontakte X nach ihren Elternpaaren. Bei 55 Matrizen gibt es 55·binom(9,2) = 1980 Grundfälle. Auch zwei Exemplare mit denselben Eltern sind verschiedene Orte. Wird AA zusammen mit BB gewählt, teilen sie keinen Elternort. AA und AB teilen einen, zwei verschiedene AA teilen beide. Wir schreiben s = 0,1,2 für diese drei Möglichkeiten. Die strikten Vergangenheiten haben je 64 Orte, davon 38+13s gemeinsame. Die Sieben übrigen X bleiben im Modell. Keines liegt unter Z.

**Anschlüsse.** Im Hauptfall sind nur die beiden X direkte Eltern. In der Kontrolle ist eine feste Liste von sechs Einträgen aus 0, q und r vorgegeben, je ein Eintrag pro Zweig. Eine Vorgabe an einem bereits durch eines der zwei X erreichten Zweig ist unzulässig. Der betreffende Vorgänger wäre kein direktes Elternteil. Ein direktes q oder r eines der übrigen Zweige ist mit beiden X und den anderen Zusätzen unvergleichbar. Damit sind die gewählten Eltern eine Antikette. Der Vergleich verwendet identische Listen, einschliesslich mittransportierter Zweigzuordnung. Zulässigkeit der Liste ist keine lokale Ausgabe.

Die ausgewählten X verwenden 4−s Zweige, also bleiben 2+s freie Positionen der Liste. i bezeichnet die Anzahl zusätzlicher q und j die Anzahl zusätzlicher r. Zu festem s gibt es binom(2+s,i)·binom(2+s−i,j) Listen mit diesen Anzahlen. Ohne Ortsnamen folgen 6+10+15 = 31 verschiedene **Koeffizientenprofile**. Die Reduktion betrifft die Gleichungen und Lasten, keine Behauptung über 31 Isomorphieklassen ganzer 208er-Ordnungen. Die Verteilung der Zusatzanschlüsse auf die Seiten kann variieren. Alle sechs Zweige haben jedoch dieselben Uhrprofile und jeder trägt ursprünglich drei gleiche Kontaktbeiträge. Ungelesene X beeinflussen die Stammreaktionen, aber keine Spalte des Z.

## N820 · Welche Schichten gehen in die Gleichung ein?

Bezeichne mit Nₖ die Zahl strikter Paare mit genau k Orten dazwischen und mit Cₖ die Folge (1,−9,16,−8), danach null. Die 4D-Klammer ist N−Σ CₖNₖ. Die Schichten in [Benincasa und Dowker, Gl. (14)](https://arxiv.org/pdf/1001.2725#page=4) beginnen bei eins. Die hier benutzte X6-Spalte gewichtet zusätzlich Uhrdifferenzen, wie in [N631–638 und N649–658](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md).

Auf einem erreichten Zweig liegen zwischen r und Z genau n gelesene X. Einmal kommt der Ort r mit Index n vor, einmal q mit n+1, zweimal ℓ mit n+2 und zweimal k mit Zeit v und n+3. Es zählen verschiedene Zwischenorte unabhängig von der Zahl der Wege. Beim direkten r gilt n=0. Beim direkten q fällt r weg und die übrigen Indizes beginnen bei null. Alle weiter zurückliegenden Stammorte haben mindestens vier Zwischenorte. Setze

    Hₙ(t) = Cₙ(t−r)² + Cₙ₊₁(t−q)² + 2Cₙ₊₂(t−ℓ)² + 2Cₙ₊₃(t−v)²
    Q(t)  = (t−q)² − 18(t−ℓ)² + 32(t−v)²
    P(t)  = (4−2s)H₁(t) + sH₂(t) + iQ(t) + jH₀(t).

Die beiden X tragen je eine direkte Relation bei. Die Zuwächse der unteren vier Intervallzahlen sind

    (2+i+j, 4−2s+2i+j, 4−s+2i+2j, 8−3s+2j).

Kein altes Intervall ändert sich. Aus der anfänglichen Klammer −377 folgt durch Addition von 1−Σ CₖΔNₖ die folgende **formale** Geometrie im Hauptfall, unabhängig davon, ob die Uhrgleichungen diese Ordnung zulassen.

| s | Gemeinsame Vorfahren | Strikte Vorfahren Z | ΔN₀ bis ΔN₃ | Klammer bei 208 |
|---|---:|---:|---|---:|
| 0 | 38 | 92 | 2, 4, 4, 8 | −342 |
| 1 | 51 | 79 | 2, 2, 3, 5 | −368 |
| 2 | 64 | 66 | 2, 0, 2, 2 | −394 |

**Wirkung und Reaktionen.** Im [unveränderten Kern](kern.py) sind A = 137/2, L = 280576/531, r = 1,8, q = 1,7. T = (r−9q+32ℓ−16v)/8 ist die ursprüngliche Kontaktzeit und M = A+2H₀(T). Die Intervalle für ℓ und v stehen im Kern. Für Spaltenkoeffizient m und Gewicht w gilt

    S = 1024(w−1/8)² − w[19+(1062/137)(m−A)]/2
    w = m/L ,    S_red = 16−1024 w² .

Setze tXₗ = T+hₗ und tZ = T+y. Jede gelesene X-Spalte erhält mXₗ = M+16hₗ². Die Z-Spalte besitzt

    mZ = A + P(T+y) + (y−h₁)² + (y−h₂)²
       = c + 2by + ay² − 2y(h₁+h₂) + h₁² + h₂²
    c = A+P(T),    b = P′(T)/2,    a = −34+26s+15i+8j.

Eine aktive Relation vom früheren Ort u zum späteren Ort v liefert am früheren Ort +mᵥ Cₖ(tᵥ−tᵤ), am späteren den Gegenbeitrag. Für festes Gewicht ist der Reaktionskoeffizient Lw. Damit folgen

    RZ  = −mZ [b + ay − h₁ − h₂]
    RXₗ = −16(M+16hₗ²)hₗ + mZ(y−hₗ).

## N821 · Existenz, Eindeutigkeit und Last

**Ausschluss vor jeder Wurzelsuche.** Bei strikter Ordnung ist y > max(h₁,h₂). Für innere Gewichte und freie X muss deshalb hₗ > 0 sein. Für gegebene gemeinsame mZ und y bestimmt

    (16M+mZ)hₗ + 256hₗ³ = mZ y

beide Verschiebungen eindeutig, da die linke Seite strikt wächst. Also h₁=h₂=h. Bei gehaltenen X gilt h=0 und RXₗ=mZ y > 0, die Haltekraft ist unverzichtbar. Mit g = y−h > 0 verlangt ein freies Z in beiden Fällen

    b + (a−2)h + ag = 0.

Bei a ≤ 0 und b < 0 ist die linke Seite strikt negativ. Bei a ≥ 2 und b > 0 ist sie strikt positiv. Der Sonderfall a=0 bei s=1, i=0, j=1 fällt unter den ersten Ausschluss. Die nach aussen gerundeten Werte von b sind über die 31 Profile vom Nullpunkt getrennt. Im Hauptfall sind (a,b) gerundet (−34,−34,246), (−8,−10,957) und (18,12,331). Von allen 31 Profilen bleiben genau drei.

**Der entscheidende Test.** Schon diese drei Kandidaten haben paarweise verschiedene Kombinationen (i,j). Jede feste Liste bestimmt (i,j) eindeutig. Damit kann selbst ohne Rückgriff auf die Lastgrenze keine feste Liste zwei unterschiedliche s mit freiem Z liefern.

**Kontrolle der verbleibenden Wurzeln.** Für a ≠ 0 entlang RZ = 0 gilt

    y(h) = (2h−b)/a,   g(h)=y(h)−h
    mZ(h) = c+2h²−(b−2h)²/a
    F(h) = 16(M+16h²)h − mZ(h)g(h).

Bei allen drei Kandidaten fällt g strikt und mZ′ = −4g < 0, solange g positiv bleibt. Dort fällt bei positivem mZ auch mZ g. Der erlaubte Bereich aus g > 0, 0 < mZ < L und 0 < M+16h² < L ist zusammenhängend. F steigt darauf strikt. Der Intervalltest schliesst null bei h=0 auf der negativen und bei der rechten Grenze auf der positiven Seite aus. Die rechte Grenze ist 3/2 beim Typ 020 und 1/10 bei 102 und 103. Die Endwerte halten die Gewichts- und Ordnungsbedingungen ein. Intervallhalbierung liefert je genau eine gemeinsame Wurzel pro eingeschlossener Stammlösung. Die [zweite Methode](Kontrolle.md) prüft das kubische Polynom direkt.

Die drei Ziffern bezeichnen s, i, j. Zahlen sind gerundet. Die Last ist der grösste Betrag aller 208 Reaktionen.

| Typ | Fälle | h frei | tZ frei | wZ frei | Last bei gehaltenen X | Last bei freien X |
|---|---:|---:|---:|---:|---:|---:|
| 020 | 1206 | 1,443716 | 9,375681 | 0,635954 | 52 550,60 | 43 413,10 |
| 102 | 1674 | 0,031303 | 4,048199 | 0,030420 | 22 324,01 | 22 324,01 |
| 103 | 558 | 0,010812 | 3,356891 | 0,020936 | 22 324,01 | 22 324,01 |

Bei gehaltenen X beträgt die Zusatzreaktion je Quelle rund 2767,750, 22,249 bzw. 7,596. Bei freien X kompensiert die Verschiebung die Leserlast am Endpunkt. Die sieben nicht gelesenen X behalten ihre stationären Werte. Gegenüber der 207er-Ordnung ändern sich bei freier Neulösung 34, 30 bzw. 36 Stammreaktionen nachweislich. Die 118 frühen Reaktionen, 36 Zielreaktionen und beide p sind abgeschirmt. Die 36 Ziele bleiben bei null, die p behalten ihre bisherige Last. Alle Gewichte sind innen und die direkte Zeitordnung stimmt. Beim Typ 020 überschreitet ein k die Grenze 25 000. Bei den beiden anderen Profilen liegt der Spitzenbetrag am Stammort A6. Die alten Stammzeiten sind weiterhin gehalten. Frei sind hier die Kontakte und Z. Das ist keine freie Gesamtentwicklung.

## N822 · Vollständigkeitsprüfung

| s | Hauptfälle | Zusatzfälle | Zusammen | Gemeinsame Lösung innerhalb der Lastgrenze |
|---|---:|---:|---:|---:|
| 0 | 1206 | 9648 | 10 854 | 0 |
| 1 | 558 | 14 508 | 15 066 | 2232 |
| 2 | 216 | 17 280 | 17 496 | 0 |
| Gesamt | 1980 | 41 436 | 43 416 | 2232 |

* [Hauptrechnung](leser.py) kombiniert zulässige Matrixzeilen, zählt alle Paare und alle anwendbaren Listen. Es gibt 1377 verschiedene lokale Elternkonfigurationen vor Gewichtung mit den Vielfachheiten der Zellenpaare. Die Spalte Z wird aus strikten Vorgängermengen aufgebaut. Die übrigen X liegen nie darin. Nach einem ersten Durchlauf ohne Zwischenspeicher verwendet das Prüfpaket diese lokale Gleichheit zum Wiederverwenden der Geometriedaten. Für alle 3438 Wurzelkandidaten werden die Reaktionen, geschützten Orte und Lasten mit dem Originalkern je zweimal geprüft. Die sieben unveränderten X werden dabei zuerst gespeichert. Ihre Umnummerierung ist keine Geburtsannahme.
* [Unabhängige Rechnung](kontrolle.py) erzeugt die 55 Matrizen aus allen Dreierfolgen von Paarungen ohne Mehrfachgewichtung. Sie filtert je Paar alle 729 Listen und löst jede der 31 Profilgleichungen aus einem eigenen Elterngraphen mit rationaler Intervallrechnung. [Abgleich](abgleich.py) prüft alle Multiplizitäten und die gerundeten Wurzeln, Gewichte und Lasten gegen die Hauptrechnung.
* [Transport](transport.py) hebt alle 72 äusseren Umbenennungen auf beide Stämme und transportiert die Paare einschliesslich der Sechserlisten. Bei Tausch gleich angeschlossener Kopien bleibt der Elternsatz derselbe, die beiden gelesenen X können vertauscht werden. 99 144 lokale Abbildungen entsprechen mit den geprüften Vielfachheiten 3 125 952 Fällen. Die unabhängige Prüfung kontrolliert zusätzlich die Erzeuger auf den Fasern je Matrix. Diese Zahlen sind keine Wahrscheinlichkeiten.
* [Kontrollzählung](Referenzen.md) ergibt 361 anwendbare Listen, darunter 217 mit mindestens zwei möglichen Eingangstypen s. Nur 33 erlauben wenigstens eine zulässige freie Lösung. Keine erlaubt zwei s. Eine fehlende Lösung kann nicht als zweiter lokaler Messwert verbucht werden.

## N823 · STOP

[Gesonderter Beschluss](N823.md) nach den drei Gegenprüfungen. Sowohl der Hauptfall als auch die ganze vereinbarte Kontrollfamilie verfehlen das vorab definierte Kriterium. Die unterschiedlichen tZ der Typen 102 und 103 vergleichen verschiedene Eingänge bei derselben Überlappung.

## N824 · NOT_RUN

Lokale Rekonstruktion gesperrt.

## N825 · NOT_RUN

Autonome Auswahl gesperrt.

## N826 · NOT_RUN

Dynamische Erreichbarkeit gesperrt.

## N827 · NOT_RUN

Arbeits- und Energiebilanz des Übergangs gesperrt.

## N828 · Abschlussurteil

Die Erweiterung kann unter Zusatzanschlüssen einzelne statische Lösungen tragen. Der vorgeschlagene Leser liefert unter identischen Anschlussbedingungen keine zwei zulässigen Antworten für verschiedene Überlappungen. Die Schranke gilt für genau diese Elternfamilie, positiven inneren Gewichtsbereich und diese Stammpräparation. Sie entscheidet weder über andere Empfängergeometrien noch über allgemeine kausale Informationsübertragung. Eine Auswahl, Bahn und physische Messung sind hier unbelegt. Keine Aussage über Staubfluss oder experimentelle Evidenz. [CST-DUST-MC-001 §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5d84f3d4e78586d73f55d7e0b99ae9ec0eae989f/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md#L27-L49) bleibt offen. Keine neue Phase oder Variante III, keine Freigabe von N616 als unbedingte CSG-Regel oder PST-FB-01. P3 HOLD.
